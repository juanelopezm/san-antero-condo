/* Recorrido 3D: small dependency-free WebGL2 viewer. The light is already baked
   into the textures, so phones only draw a few textured meshes. */
(function () {
    'use strict';
    var root = document.getElementById('tour');
    if (!root) return;
    var base = root.dataset.assets, en = document.documentElement.lang === 'en';
    var V = '?v=5'; // bump with every new bake so models and tours never mix versions
    var T = en ? {
        play: 'Play', pause: 'Pause', steps: ['Getting to the house…', 'Opening the doors…', 'Going up to the terrace…'], stepsApt: ['Getting to the apartment…', 'Opening the door…', 'Turning on the lights…'], net: 'It did not load. Check your connection and tap again.', fail: 'Your phone or browser could not open the 3D tour. You can still see the photos and videos on the main page.',
        hintWalk: 'Drag to look around · Tap the floor to walk there', hintOrbit: 'Drag to turn the house · Pinch or scroll to get closer', end: 'That was the tour. Look around as long as you like.'
    } : {
        play: 'Reproducir', pause: 'Pausar', steps: ['Llegando a la casa…', 'Abriendo las puertas…', 'Subiendo a la terraza…'], stepsApt: ['Llegando al apartamento…', 'Abriendo la puerta…', 'Encendiendo las luces…'], net: 'No alcanzó a cargar. Revisa tu conexión y vuelve a tocar.', fail: 'Tu celular o navegador no pudo abrir el recorrido 3D. Igual puedes ver las fotos y los videos en la página principal.',
        hintWalk: 'Arrastra para mirar · Toca el piso para caminar hasta ahí', hintOrbit: 'Arrastra para girar la casa · Pellizca o usa la rueda para acercarte', end: 'Ese fue el recorrido. Mira todo el tiempo que quieras.'
    };
    // each stop: seconds to get there, camera position, point it looks at, captions (none = just a point on the way)
    var E = 8.0; // eye height, set again for each tour (terrace by default)
    var TOURS = {
        casa: { mode: 'orbit', stops: [
            [0, [23.5, -12, 8.5], [8.8, 5, 4.6], 'Esta es la casa', 'This is the house'],
            [7, [10.5, -14.5, 5], [8.6, 3, 4.6], 'Seis apartamentos, cada uno con su cocina', 'Six apartments, each with its own kitchen'],
            [6, [8.6, -8.5, 2.1], [8.6, 2, 3.1], 'La entrada y los apartamentos del primer piso', 'The entrance and the first-floor apartments'],
            [6, [9.5, -8.5, 5.2], [9.6, 2, 4.9], 'Los balcones del segundo piso', 'The second-floor balconies'],
            [8, [-7, -10.5, 11.5], [7, 5, 6.2], 'Arriba, la terraza privada con jacuzzi', 'On top, the private terrace with jacuzzi'],
            [7, [1.5, -5.5, 13.5], [8, 5, 6.6], 'Solo para los huéspedes de la casa', 'Only for guests of the house'],
            [8, [24, -13, 12.5], [8.5, 5, 5], 'La playa está a 90 metros', 'The beach is 90 metres away']] },
        terraza: { mode: 'walk', stops: [
            [0, [8.25, 7.5, E], [7.3, 1, 7.6], 'Bienvenido a la terraza', 'Welcome to the terrace'],
            [5, [8.95, 6.7, E], [6.6, 3.2, 7.2], 'Mesas largas bajo techo para comer juntos', 'Long tables under a roof to eat together'],
            [6, [8.95, 3.4, E], [3.4, 3.9, 7.0], 'Una sala al aire libre', 'An open-air living area'],
            [6, [5.35, 2.7, E], [2.9, 4.5, 7.0], 'El jacuzzi, privado para la casa', 'The jacuzzi, private to the house'],
            [6, [4.6, 6.9, E], [2.4, 4.8, 7.0], 'Con su fuente', 'With its fountain'],
            [6, [4.4, 7.9, E], [2.9, 11.2, 7.1], 'Fogón y zona para asar', 'Grill and barbecue area'],
            [8, [8.9, 6.2, E], [10.05, 8, 7.6], 'El mural de las guacamayas', 'The macaw mural'],
            [6, [13.0, 6.75, E], [11.2, 4.4, 7.1], 'Hamacas para descansar', 'Hammocks to rest in'],
            [7, [14.45, 6.0, E], [13.6, .4, 7.3], 'Brisa, matas y campo alrededor', 'Breeze, plants and open country around'],
            [6, [12.6, 1.0, E], [7.0, 2.5, 7.4], 'Aquí te esperamos', 'We are waiting for you here']] },
        '101': { mode: 'walk', scene: '101', eye: 1.5, floor: 0, stops: [
            [0, [0.6, 0.75, 1.5], [4.2, 2.9, 1.2], 'Bienvenido al apartamento 101', 'Welcome to apartment 101'],
            [5, [2.8, 0.85, 1.5], [0.6, 3.5, 1.0], 'La sala, con su cama y mucha luz', 'The living room, with its daybed and plenty of light'],
            [5, [2.2, 2.7, 1.5], [2.0, 6.4, 1.0], 'Sales directo a la terraza del frente', 'Step straight out to the front terrace'],
            [6, [2.4, 2.6, 1.5], [6.4, 3.15, 1.0], 'Cocina con nevera grande y mesa larga', 'Kitchen with a large fridge and a long table'],
            [5, [2.2, 0.8, 1.5], [4.3, 1.2, 1.2], 'Televisor, y al lado el baño', 'TV, with the bathroom next to it'],
            [4.5, [3.78, 0.74, 1.5], [5.8, 1.0, 0.95], 'El baño', 'The bathroom'],
            [6, [3.1, -0.1, 1.5], [0.8, -2.3, 0.8], 'La habitación del camarote, que se puede cerrar', 'The bunk room, which can be closed off'],
            [3.0, [3.5, -0.82, 1.5], [6, -1.1, 0.9]],
            [3.0, [4.48, -0.8, 1.5], [6.3, -1.3, 0.7], 'La habitación principal', 'The main bedroom'],
            [6, [4.48, -2.5, 1.5], [5.8, -0.4, 0.7], 'Cama doble con cama nido', 'Double bed with a trundle bed']] },
        '102': { mode: 'walk', scene: '102', eye: 1.5, floor: 0, stops: [
            [0, [0.6, 1.2, 1.5], [5, 2.4, 1.0], 'Bienvenido al apartamento 102', 'Welcome to apartment 102'],
            [5, [2.6, 0.7, 1.5], [1.4, 3.2, 0.7], 'Dos camas en el espacio principal', 'Two beds in the main space'],
            [6, [4.2, 1.2, 1.5], [7.6, 2.3, 0.9], 'Comedor para cuatro, junto a la puerta de vidrio', 'Table for four, by the glass door'],
            [6, [7.2, 0.9, 1.5], [6.0, -1.5, 1.0], 'La cocina, con nevera grande', 'The kitchen, with a large fridge'],
            [7, [4.6, 1.2, 1.5], [1.2, 0.4, 1.1], 'Mirando hacia la entrada', 'Looking back to the entrance'],
            [3.0, [2.0, 0.7, 1.5], [1.2, -1.2, 0.9]],
            [3.0, [1.9, -0.4, 1.5], [0.9, -2.3, 0.7], 'La habitación, con cama doble', 'The bedroom, with a double bed'],
            [3.5, [2.0, 0.6, 1.5], [3.4, 0.2, 1.2]],
            [3.5, [3.68, 0.5, 1.5], [4.2, -2.4, 1.0], 'El baño', 'The bathroom']] },
        '103': { mode: 'walk', scene: '103', eye: 1.5, floor: 0, stops: [
            [0, [0.95, 4.2, 1.5], [3.6, 3.0, 1.1], 'Bienvenido al apartamento 103', 'Welcome to apartment 103'],
            [5, [1.15, 2.3, 1.5], [2.7, 6, 0.8], 'Cama doble grande y aire acondicionado', 'Large double bed and air conditioning'],
            [5, [1.2, 1.75, 1.5], [4.4, 0.6, 1.0], 'El comedor', 'The dining area'],
            [5, [2.65, 0.95, 1.5], [4.8, 1.85, 1.1], 'Cocina con nevera grande', 'Kitchen with a large fridge'],
            [2.7, [2.3, 1.7, 1.5], [2.4, 4.5, 1.1]],
            [2.7, [2.3, 4.5, 1.5], [5.5, 4.7, 1.1]],
            [4, [4.0, 4.55, 1.5], [7.7, 5.1, 0.9], 'Al fondo, otra cama y un camarote', 'At the back, another bed and a bunk bed'],
            [5, [5.95, 5.3, 1.5], [6.9, 3.0, 1.0], 'Este rincón se puede cerrar', 'This corner can be closed off'],
            [4.5, [4.2, 6.0, 1.5], [3.5, 4.0, 1.25], 'El televisor, frente a la cama grande', 'The TV, facing the large bed'],
            [6, [4.97, 4.5, 1.5], [4.55, 2.5, 1.05], 'El baño', 'The bathroom']] },
        '104': { mode: 'walk', scene: '104', eye: 1.5, floor: 0, stops: [
            [0, [6.4, 3.4, 1.5], [2.6, 2.1, 1.1], 'Bienvenido al apartamento 104', 'Welcome to apartment 104'],
            [5, [3.9, 0.8, 1.5], [6.7, 2.3, 0.9], 'La sala, con cama y televisor', 'The living room, with a daybed and TV'],
            [5, [4.9, 2.0, 1.5], [5.0, 6, 1.0], 'La terraza del frente', 'The front terrace'],
            [6, [4.1, 2.9, 1.5], [0.8, 2.7, 1.0], 'Cocina y comedor', 'Kitchen and dining area'],
            [6, [3.9, 0.4, 1.5], [4.1, -3.0, 1.2], 'La habitación, detrás de su puerta corrediza', 'The bedroom, behind its sliding door'],
            [5, [3.9, -0.8, 1.5], [1.0, -2.5, 0.7], 'Cama doble', 'Double bed'],
            [5, [2.7, -1.2, 1.5], [6.7, -2.3, 1.0], 'Otra cama, con aire acondicionado', 'Another bed, with air conditioning'],
            [2.7, [3.9, -0.6, 1.5], [3.7, 1.5, 1.2]],
            [2.7, [3.95, 0.7, 1.5], [1.8, 1.0, 1.1]],
            [2.7, [3.5, 1.05, 1.5], [1.6, 0.75, 0.95], 'El baño', 'The bathroom']] },
        '201': { mode: 'walk', scene: '201', eye: 1.5, floor: 0, stops: [
            [0, [0.42, 2.0, 1.5], [5.2, 0.55, 1.1], 'Bienvenido al apartamento 201', 'Welcome to apartment 201'],
            [3.0, [0.45, 0.75, 1.5], [3.4, 1.5, 1.1]],
            [4.5, [4.3, 1.05, 1.5], [1.9, 2.7, 0.8], 'La sala, para todo el grupo', 'The living room, for the whole group'],
            [6, [6.0, 0.75, 1.5], [8.6, 2.1, 0.95], 'El comedor', 'The dining room'],
            [5, [10.1, 0.65, 1.5], [13, 1.4, 1.0], 'El balcón hacia la calle', 'The balcony facing the street'],
            [6, [8.9, 0.4, 1.5], [10.1, -2.5, 1.0], 'Cocina con nevera grande', 'Kitchen with a large fridge'],
            [4, [6.82, -0.6, 1.5], [6.7, -4, 1.0]],
            [5, [6.85, -2.1, 1.5], [4.4, -3.3, 0.6], 'Primera habitación, con dos camas', 'First bedroom, with two beds'],
            [2.7, [6.82, -0.6, 1.5], [4, 1.2, 1.3]],
            [3.0, [5.5, 0.8, 1.5], [3, 1.2, 1.3]],
            [3, [2.0, 0.7, 1.5], [1.2, -1.4, 1.2]],
            [4, [1.5, -0.2, 1.5], [0.4, -1.5, 1.1], 'Hacia las otras habitaciones', 'On to the other bedrooms'],
            [4, [0.45, -1.08, 1.5], [-1.6, -1.6, 0.95], 'Un baño', 'A bathroom'],
            [2.7, [0.42, -0.28, 1.5], [-2.4, 0.4, 1.0]],
            [5, [-0.6, -0.35, 1.5], [-2.4, 1.7, 1.0], 'Segunda habitación, con aire acondicionado', 'Second bedroom, with air conditioning'],
            [3, [1.1, -0.4, 1.5], [2.0, -3.2, 1.2]],
            [3, [1.87, -1.0, 1.5], [1.6, -4, 1.0]],
            [5, [1.85, -2.5, 1.5], [0.7, -5, 0.7], 'Tercera habitación, con dos camas', 'Third bedroom, with two beds'],
            [2.7, [1.45, -3.2, 1.5], [1.4, -7, 1.1]],
            [7, [1.42, -5.3, 1.5], [1.0, -13, 1.0], 'Y su propio balcón, con vista al campo', 'And its own balcony, looking over the countryside']] },
        '202': { mode: 'walk', scene: '202', eye: 1.5, floor: 0, stops: [
            [0, [6.6, -3.5, 1.5], [6.75, 1.2, 1.05], 'Bienvenido al apartamento 202', 'Welcome to apartment 202'],
            [4, [6.1, -3.3, 1.5], [7.5, -1.7, 0.75], 'El sofá, y al frente el televisor', 'The sofa, with the TV in front'],
            [4, [6.7, -1.3, 1.5], [7.1, 1.0, 1.1], 'Nevera grande, y al fondo un baño', 'Large fridge, and a bathroom at the end'],
            [4, [7.46, 0.05, 1.5], [7.15, 2.4, 0.8]],
            [4, [5.95, 0.2, 1.5], [6.5, 2.8, 1.05], 'La cocina', 'The kitchen'],
            [4, [5.8, 0.5, 1.5], [4.3, 2.6, 0.95], 'El comedor, con mucha luz', 'The dining room, with plenty of light'],
            [3, [5.75, 2.2, 1.5], [5.6, 6, 1.1]],
            [3, [5.75, 4.1, 1.5], [5.3, 9, 0.9], 'El balcón', 'The balcony'],
            [3, [5.7, 2.0, 1.5], [3.4, 1.9, 1.1]],
            [3, [5.6, 0.55, 1.5], [2.0, 2.2, 0.9], 'Al frente de la cocina, una habitación', 'Opposite the kitchen, a bedroom'],
            [3, [3.7, 0.75, 1.5], [3.75, 3.2, 1.2]],
            [2.5, [3.62, 2.1, 1.5], [0.5, 1.8, 0.9]],
            [4, [0.75, 1.8, 1.5], [3.0, 1.15, 0.6], 'Con cama doble y otra cama', 'With a double bed and another bed'],
            [5, [3.62, 2.0, 1.5], [4.6, 0.2, 1.1]],
            [3, [3.7, 0.7, 1.5], [4.2, -1.5, 1.0]],
            [3, [4.2, 0.4, 1.5], [3.6, -3.4, 1.0], 'Habitación de dos secciones, con dos camas dobles', 'A bedroom in two parts, with two double beds'],
            [3.0, [4.2, -0.5, 1.5], [3.6, -3, 1.0]],
            [3.0, [2.2, -1.0, 1.5], [4.4, -3.0, 0.7], 'Con aire acondicionado', 'With air conditioning'],
            [6, [1.7, -2.15, 1.5], [-1.4, -2.9, 0.8], 'La segunda sección, con su puerta', 'The second part, with its own door'],
            [5, [2.2, -0.75, 1.5], [0.2, -0.8, 1.0], 'Con el otro baño al lado', 'With the other bathroom beside it']] }
    };
    var $ = function (s) { return root.querySelector(s); };
    var cv = $('canvas'), gl = cv.getContext('webgl2', { antialias: true, alpha: false, powerPreference: 'high-performance' });
    var fail = function () { root.classList.add('is-failed'); $('.tour-status').textContent = T.fail; };
    if (!gl) { fail(); return; }

    // ---------- maths
    var add = function (a, b, k) { return [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k]; };
    var sub = function (a, b) { return add(a, b, -1); };
    var len = function (a) { return Math.hypot(a[0], a[1], a[2]); };
    var norm = function (a) { var l = len(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
    var cross = function (a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; };
    var dot = function (a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; };
    var clamp = function (x, a, b) { return Math.min(b, Math.max(a, x)); };
    var dirOf = function (y, p) { return [Math.cos(y) * Math.cos(p), Math.sin(y) * Math.cos(p), Math.sin(p)]; };

    // ---------- shaders
    function prog(v, f) {
        var p = gl.createProgram();
        [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(function (s) {
            var o = gl.createShader(s[0]); gl.shaderSource(o, '#version 300 es\nprecision highp float;\n' + s[1]); gl.compileShader(o);
            if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o));
            gl.attachShader(p, o);
        });
        gl.bindAttribLocation(p, 0, 'p'); gl.bindAttribLocation(p, 1, 'c'); gl.linkProgram(p);
        var u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
        for (var i = 0; i < n; i++) { var a = gl.getActiveUniform(p, i); u[a.name] = gl.getUniformLocation(p, a.name); }
        return { p: p, u: u };
    }
    var SKY = 'float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}' +
        'float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}' +
        'vec3 sky(vec3 d){float z=max(d.z,0.);vec3 c=mix(vec3(.80,.90,.96),vec3(.27,.53,.84),pow(z,.5));vec2 q=d.xy/(z+.12)*1.1;float n=0.,a=.5;for(int i=0;i<4;i++){n+=a*ns(q);q=q*2.1+3.7;a*=.5;}' +
        'float k=smoothstep(.50,.80,n)*smoothstep(.0,.12,d.z);return mix(c,vec3(.985,.985,.99),k*.85);}';
    var HAZE = 'const vec3 HZ=vec3(.80,.90,.96);';
    var P = {}, U = 'uniform mat4 M;uniform vec3 lo,sz,eye;';
    P.tex = prog(U + 'in vec4 p;in vec2 c;out vec2 t;out vec3 w;flat out float g;void main(){w=lo+p.xyz*sz;t=c;g=p.w;gl_Position=M*vec4(w,1.);}',
        SKY + HAZE + 'uniform sampler2D s;uniform vec3 eye;in vec2 t;in vec3 w;flat in float g;out vec4 o;void main(){vec3 c=texture(s,t).rgb;vec3 v=w-eye;float L=length(v);v/=L;' +
        'if(g>.5){vec3 n=normalize(cross(dFdx(w),dFdy(w)));if(dot(n,v)>0.)n=-n;vec3 r=reflect(v,n);float f=.10+.75*pow(1.-max(dot(-v,n),0.),4.);vec3 e=r.z>0.?sky(r):vec3(.45,.50,.40);c=mix(c,e,f);}' +
        'o=vec4(mix(c,HZ,smoothstep(45.,190.,L)*.75),1.);}');
    P.leaf = prog(U + 'in vec4 p;in vec3 c;out vec3 k;out float L;uniform float time;void main(){vec3 w=lo+p.xyz*sz;w.xy+=vec2(.013,.009)*sin(time*1.3+w.x*1.7+w.y*2.3+w.z*2.)*min(w.z,1.);k=c;L=length(w-eye);gl_Position=M*vec4(w,1.);}',
        HAZE + 'in vec3 k;in float L;out vec4 o;void main(){o=vec4(mix(k,HZ,smoothstep(45.,190.,L)*.75),1.);}');
    P.water = prog(U + 'in vec4 p;out vec3 w;void main(){w=lo+p.xyz*sz;gl_Position=M*vec4(w,1.);}',
        SKY + 'uniform vec3 eye;uniform float time;in vec3 w;out vec4 o;void main(){vec3 v=normalize(w-eye);float t=time;vec2 q=w.xy*9.;vec2 g=vec2(cos(q.x+t*1.7+sin(q.y*.8+t))+.6*cos(q.x*2.3-q.y*1.7+t*2.3),cos(q.y*1.2-t*1.4+sin(q.x*.9-t))+.6*sin(q.y*2.1+q.x*1.9-t*2.1))*.075;' +
        'vec3 n=normalize(vec3(g,1.));vec3 r=reflect(v,n);float f=.05+.8*pow(1.-max(dot(-v,n),0.),4.);float ca=pow(.5+.5*sin(q.x*1.3+sin(q.y*1.6+t*1.2)*1.5+t),6.);vec3 c=mix(vec3(.10,.27,.60),vec3(.30,.60,.85),.25+.35*ca);o=vec4(mix(c,sky(abs(r)),f),.86);}');
    P.pane = prog(U + 'in vec4 p;void main(){gl_Position=M*vec4(lo+p.xyz*sz,1.);}', 'out vec4 o;void main(){o=vec4(.80,.90,.93,.20);}');
    P.sky = prog('out vec2 q;void main(){q=vec2((gl_VertexID<<1)&2,gl_VertexID&2)*2.-1.;gl_Position=vec4(q,1.,1.);}',
        SKY + HAZE + 'uniform vec3 fw,rt,up,eye;in vec2 q;out vec4 o;void main(){vec3 d=normalize(fw+q.x*rt+q.y*up);vec3 c=sky(d);if(d.z<0.){vec2 g=eye.xy+d.xy*eye.z/max(-d.z,1e-4);float s=smoothstep(-85.,-100.,g.y);vec3 b=mix(vec3(.60,.65,.44),vec3(.13,.47,.62),s);c=mix(b,HZ,smoothstep(60.,900.,length(g-eye.xy))*.8);}o=vec4(c,1.);}');

    // ---------- data
    var meshes = {}, dirty = true, area = null;
    function load(name, report) {
        return fetch(base + '3d/' + name + V).then(function (r) {
            if (!r.ok) throw new Error(name);
            // the size only matches what arrives when the server does not compress it
            var size = r.headers.get('content-encoding') ? 0 : +r.headers.get('content-length');
            if (!size || !r.body) return r.arrayBuffer();
            var reader = r.body.getReader(), parts = [], got = 0;
            return reader.read().then(function next(chunk) {
                if (chunk.done) return new Blob(parts).arrayBuffer();
                parts.push(chunk.value); got += chunk.value.length; report(Math.min(1, got / size));
                return reader.read().then(next);
            });
        });
    }
    function build(buf) {
        var meshes = {};
        var hl = new DataView(buf).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, hl))), o = 4 + hl;
        o += (4 - o % 4) % 4;
        H.meshes.forEach(function (m) {
            var bufs = [], vao = gl.createVertexArray(); gl.bindVertexArray(vao);
            var pos = new Uint16Array(buf, o + m.pos, m.nv * 4);
            var at = function (loc, data, n, type, nrm) { var g = gl.createBuffer(); bufs.push(g); gl.bindBuffer(gl.ARRAY_BUFFER, g); gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, n, type, nrm, 0, 0); };
            at(0, pos, 4, gl.UNSIGNED_SHORT, true);
            if (m.uv !== undefined) at(1, new Uint16Array(buf, o + m.uv, m.nv * 2), 2, gl.UNSIGNED_SHORT, true);
            if (m.col !== undefined) at(1, new Uint8Array(buf, o + m.col, m.nv * 4), 4, gl.UNSIGNED_BYTE, true);
            // faces are stored as four corners, leaves of the palms as loose triangles
            var q = m.tri ? 0 : m.nv / 4, ix = new Uint32Array(q * 6);
            for (var i = 0; i < q; i++) ix.set([4 * i, 4 * i + 1, 4 * i + 2, 4 * i, 4 * i + 2, 4 * i + 3], i * 6);
            var ib = gl.createBuffer(); bufs.push(ib); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, ix, gl.STATIC_DRAW);
            meshes[m.name] = { vao: vao, buf: bufs, n: m.tri ? m.nv : ix.length, tri: m.tri, lo: m.lo, sz: m.sz };
        });
        gl.bindVertexArray(null);
        return { meshes: meshes, walk: H.walk || null };
    }
    function image(name, mesh) {
        return new Promise(function (ok, no) {
            var i = new Image(); i.decoding = 'async';
            i.onload = function () {
                var t = gl.createTexture(), an = gl.getExtension('EXT_texture_filter_anisotropic'); gl.bindTexture(gl.TEXTURE_2D, t);
                gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB8, gl.RGB, gl.UNSIGNED_BYTE, i); gl.generateMipmap(gl.TEXTURE_2D);
                gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
                gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
                if (an) gl.texParameteri(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, 8);
                mesh.tex = t; ok();
            };
            i.onerror = no; i.src = base + '3d/' + name + V;
        });
    }

    // ---------- camera
    var cam = { p: [23.5, -12, 8.5], y: 0, t: 0 }, tour = null, tourName = '', time = 0, playing = false, walkTo = null, blend = null, orbit = null, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    function lookAt(p, q) { var d = norm(sub(q, p)); return { p: p.slice(), y: Math.atan2(d[1], d[0]), t: Math.asin(d[2]) }; }
    function total() { return tour.stops.reduce(function (s, k) { return s + k[0]; }, 0) + 2.5; }
    function stopTime(i) { var s = 0; for (var k = 0; k <= i; k++) s += tour.stops[k][0]; return s; }
    function sample(t) {
        var S = tour.stops, i = 0, a = 0; while (i < S.length - 1 && t > a + S[i + 1][0]) { i++; a += S[i][0]; }
        if (i >= S.length - 1) return { cam: lookAt(S[i][1], S[i][2]), i: i };
        var u = clamp((t - a) / S[i + 1][0], 0, 1); u = u * u * (3 - 2 * u) * .55 + u * .45;
        var c = function (k) {
            var p0 = S[Math.max(0, i - 1)][k], p1 = S[i][k], p2 = S[i + 1][k], p3 = S[Math.min(S.length - 1, i + 2)][k];
            return [0, 1, 2].map(function (n) { var m1 = (p2[n] - p0[n]) * .32, m2 = (p3[n] - p1[n]) * .32, u2 = u * u, u3 = u2 * u; return (2 * u3 - 3 * u2 + 1) * p1[n] + (u3 - 2 * u2 + u) * m1 + (3 * u2 - 2 * u3) * p2[n] + (u3 - u2) * m2; });
        };
        var p = c(1), q = c(2);
        if (tour.mode === 'walk' && !calm) p[2] += Math.sin(t * 5.2) * .012; // a soft step
        return { cam: lookAt(p, q), i: u > .55 ? i + 1 : i };
    }
    function near(a, b) { return b + Math.round((a - b) / (2 * Math.PI)) * 2 * Math.PI; }

    // walking area on the terrace: [x0, x1, y0, y1]
    var AREA = [1.3, 14.6, .75, 11.0], BLOCK = [[4.95, 12.75, 7.65, 13], [12.05, 16, 6.8, 13], [6.35, 9.15, 3.95, 5.55], [9.2, 12.0, 3.95, 5.55], [5.7, 7.0, 2.45, 3.75], [6.8, 8.2, 2.25, 3.7], [2.0, 5.2, 9.9, 13], [0, 2.3, 9.3, 13], [0, 2.1, 5.9, 7.3], [1.2, 3.8, 7.3, 9.1], [11.4, 12.6, .6, 1.8], [13.75, 14.9, .95, 2.05]]
        .concat([5.57, 9.26, 12.96].reduce(function (a, x) { return a.concat([[x - .25, x + .69, 1.88, 2.82], [x - .25, x + .69, 5.57, 6.51]]); }, []));
    function inside(x, y) {
        return area.rooms.some(function (r) { return x >= r[0] && x <= r[1] && y >= r[2] && y <= r[3]; }) && !area.block.some(function (b) { return x > b[0] && x < b[1] && y > b[2] && y < b[3]; });
    }
    // indoors: go where the plan allows it, or slide along the furniture and walls
    function step(p) {
        var c = cam.p, x = c[0], y = c[1], n = Math.max(1, Math.ceil(Math.hypot(p[0] - x, p[1] - y) / .04)), dx = (p[0] - x) / n, dy = (p[1] - y) / n, from = inside(x, y);
        for (var i = 0; i < n; i++) {
            if (!from || inside(x + dx, y + dy)) { x += dx; y += dy; from = from || inside(x, y); }
            else if (inside(x + dx, y)) x += dx; else if (inside(x, y + dy)) y += dy; else break;
        }
        return [x, y, E];
    }
    function free(p) {
        if (area) return step(p);
        var x = clamp(p[0], AREA[0], AREA[1]), y = clamp(p[1], AREA[2], AREA[3]);
        for (var k = 0; k < 3; k++) {
            var dx = x - 2.95, dy = y - 4.3, r = Math.hypot(dx, dy) || .01; if (r < 2.3) { x = 2.95 + dx / r * 2.3; y = 4.3 + dy / r * 2.3; }
            BLOCK.forEach(function (b) {
                if (x > b[0] && x < b[1] && y > b[2] && y < b[3]) {
                    var e = [x - b[0], b[1] - x, y - b[2], b[3] - y], m = Math.min.apply(null, e), i = e.indexOf(m);
                    if (i === 0) x = b[0]; else if (i === 1) x = b[1]; else if (i === 2) y = b[2]; else y = b[3];
                }
            });
        }
        return [x, y, E];
    }
    var CENTER = [8.4, 5.2, 4.8];
    function orbitFromCam() {
        var d = sub(cam.p, CENTER), r = len(d); return { r: r, a: Math.atan2(d[1], d[0]), e: Math.asin(d[2] / r) };
    }
    function applyOrbit() {
        orbit.r = clamp(orbit.r, 11.5, 42); orbit.e = clamp(orbit.e, .04, 1.35);
        var p = add(CENTER, dirOf(orbit.a, orbit.e), orbit.r); p[2] = Math.max(1.2, p[2]);
        var c = lookAt(p, CENTER); cam.p = c.p; cam.y = c.y; cam.t = c.t; dirty = true;
    }

    // ---------- drawing
    function mvp(asp) {
        var f = dirOf(cam.y, cam.t), r = norm(cross(f, [0, 0, 1])), u = cross(r, f), inside = tour && tour.mode === 'walk';
        var hf = inside ? 1.18 : .92, k = asp < 1 ? Math.tan(hf / 2) * (inside ? 1.18 : 1.45) : Math.tan(hf / 2) * .86, kx = k * asp, n = .08, F = 420, e = cam.p;
        var a = -(F + n) / (F - n), b = -2 * F * n / (F - n);
        return { k: k, kx: kx, f: f, r: r, u: u, m: new Float32Array([r[0] / kx, u[0] / k, -a * f[0], f[0], r[1] / kx, u[1] / k, -a * f[1], f[1], r[2] / kx, u[2] / k, -a * f[2], f[2], -dot(r, e) / kx, -dot(u, e) / k, a * dot(f, e) + b, -dot(f, e)]) };
    }
    var view;
    function draw(now) {
        var d = Math.min(devicePixelRatio || 1, scale), w = Math.round(cv.clientWidth * d), h = Math.round(cv.clientHeight * d);
        if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
        view = mvp(w / h); gl.viewport(0, 0, w, h); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.disable(gl.BLEND); gl.clear(gl.DEPTH_BUFFER_BIT | gl.COLOR_BUFFER_BIT);
        var go = function (pr, name) {
            var m = meshes[name]; if (!m || !m.n) return; gl.useProgram(pr.p); gl.uniformMatrix4fv(pr.u.M, false, view.m); gl.uniform3fv(pr.u.lo, m.lo); gl.uniform3fv(pr.u.sz, m.sz);
            if (pr.u.eye) gl.uniform3fv(pr.u.eye, cam.p); if (pr.u.time) gl.uniform1f(pr.u.time, calm ? 0 : now / 1000);
            if (pr.u.s) { gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, m.tex); gl.uniform1i(pr.u.s, 0); }
            gl.bindVertexArray(m.vao); if (m.tri) gl.drawArrays(gl.TRIANGLES, 0, m.n); else gl.drawElements(gl.TRIANGLES, m.n, gl.UNSIGNED_INT, 0);
        };
        go(P.tex, 'arch'); go(P.leaf, 'leaf'); go(P.leaf, 'leaf3'); go(P.tex, 'ground'); go(P.tex, 'far');
        gl.useProgram(P.sky.p); var mul = function (v, s) { return [v[0] * s, v[1] * s, v[2] * s]; };
        gl.uniform3fv(P.sky.u.fw, view.f); gl.uniform3fv(P.sky.u.rt, mul(view.r, view.kx)); gl.uniform3fv(P.sky.u.up, mul(view.u, view.k)); gl.uniform3fv(P.sky.u.eye, cam.p);
        gl.bindVertexArray(empty); gl.drawArrays(gl.TRIANGLES, 0, 3);
        gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); go(P.water, 'water'); go(P.pane, 'pane');
    }
    var empty = gl.createVertexArray(), scale = 2, last = 0, slow = 0, ready = false, shown = -1;
    function caption(i) { while (i && !tour.stops[i][3]) i--; if (i === shown) return; shown = i; $('.tour-caption').textContent = tour.stops[i][en ? 4 : 3]; }
    function frame(now) {
        requestAnimationFrame(frame);
        var dt = Math.min(.1, (now - last) / 1000 || 0); last = now;
        if (!ready || !tour || document.hidden || !root.classList.contains('is-open')) return;
        if (playing) {
            time += dt; var s = sample(time), c = s.cam;
            if (blend) { blend.u = Math.min(1, blend.u + dt / 1.4); var k = blend.u * blend.u * (3 - 2 * blend.u), b = blend.c; c = { p: add(b.p, sub(c.p, b.p), k), y: b.y + (near(c.y, b.y) - b.y) * k, t: b.t + (c.t - b.t) * k }; if (blend.u >= 1) blend = null; }
            cam = c; caption(s.i); bar(); dirty = true;
            if (time >= total()) { setPlaying(false); time = total(); $('.tour-caption').textContent = T.end; }
        } else if (walkTo) {
            var d = sub(walkTo, cam.p), l = Math.hypot(d[0], d[1]), st = Math.min(l, dt * 2.6), n = free(add(cam.p, [d[0] / (l || 1), d[1] / (l || 1), 0], st));
            if (l < .05 || Math.hypot(n[0] - cam.p[0], n[1] - cam.p[1]) < st * .15) walkTo = null; else { n[2] = cam.p[2] + (E - cam.p[2]) * .1; cam.p = n; }
            dirty = true;
        }
        if (keys.size && !playing) stepKeys(dt);
        if (dirty || !calm) {
            draw(now); dirty = false;
            // keep it smooth on modest phones
            if (dt > .042) slow++; else slow = Math.max(0, slow - .5);
            if (slow > 25 && scale > 1) { scale = Math.max(1, scale - .35); slow = 0; }
        }
    }

    // ---------- interface
    var btn = $('.tour-play'), range = $('.tour-range');
    function bar() { range.value = Math.round(time / total() * 1000); }
    function setPlaying(v) {
        if (v && !playing) { if (time >= total()) time = 0; blend = { c: { p: cam.p.slice(), y: cam.y, t: cam.t }, u: 0 }; walkTo = null; shown = -1; }
        playing = v; root.classList.toggle('is-playing', v); btn.setAttribute('aria-label', v ? T.pause : T.play);
        if (!v && tour) { if (tour.mode === 'orbit') orbit = orbitFromCam(); $('.tour-hint').textContent = tour.mode === 'walk' ? T.hintWalk : T.hintOrbit; }
    }
    // the house and each apartment are separate downloads; only the last one opened stays in memory
    var scenes = {}, wanted = '';
    function open(key, report) {
        if (scenes[key]) return Promise.resolve(scenes[key]);
        var pre = key === 'casa' ? '' : key + '-', m = small ? '-m' : '';
        return load(key + '.bin', function (p) { report(p * .6); }).then(build).then(function (sc) {
            report(.6);
            var j = [image(pre + (pre ? 'luz' : 'casa-luz') + m + '.webp', sc.meshes.arch), image(pre + 'suelo.webp', sc.meshes.ground)];
            if (!pre) j.push(image('lejos.webp', sc.meshes.far));
            var ready = 0; j.forEach(function (one) { one.then(function () { report(.6 + .4 * ++ready / j.length); }, function () {}); });
            return Promise.all(j).then(function () { return sc; });
        });
    }
    function drop(sc) { Object.keys(sc.meshes).forEach(function (k) { var m = sc.meshes[k]; if (m.tex) gl.deleteTexture(m.tex); m.buf.forEach(function (b) { gl.deleteBuffer(b); }); gl.deleteVertexArray(m.vao); }); }
    function start(name) {
        var key = TOURS[name].scene || 'casa'; wanted = name; var box = $('.tour-status'), steps = key === 'casa' ? T.steps : T.stepsApt;
        function report(p) {
            if (wanted !== name) return;
            var text = steps[Math.min(steps.length - 1, Math.floor(p * steps.length))];
            box.style.setProperty('--done', p); if (box.textContent !== text) box.textContent = text;
        }
        if (scenes[key]) box.textContent = ''; else report(0);
        root.classList.toggle('is-loading', !scenes[key]);
        return open(key, report).then(function (sc) {
            if (wanted !== name) { if (!scenes[key]) drop(sc); return; }
            Object.keys(scenes).forEach(function (k) { if (k !== key) { drop(scenes[k]); delete scenes[k]; } });
            scenes[key] = sc; meshes = sc.meshes; area = sc.walk; root.classList.remove('is-loading'); $('.tour-status').textContent = ''; begin(name);
        }).catch(function () { root.classList.remove('is-loading'); if (wanted === name) { root.classList.remove('is-open'); $('.tour-status').textContent = T.net; } });
    }
    function begin(name) {
        tourName = name; tour = TOURS[name]; E = tour.eye || 8; time = 0; cam = sample(0).cam; blend = null; walkTo = null; shown = -1; playing = false; caption(0);
        var marks = $('.tour-stops'); marks.textContent = '';
        tour.stops.forEach(function (s, i) {
            if (!s[3]) return; // only a point the path goes through
            var b = document.createElement('button'); b.type = 'button'; b.style.left = stopTime(i) / total() * 100 + '%'; b.setAttribute('aria-label', s[en ? 4 : 3]); b.title = s[en ? 4 : 3];
            b.onclick = function () { jump(stopTime(i)); }; marks.appendChild(b);
        });
        root.classList.add('is-open'); root.dataset.tour = name; setPlaying(true); blend = null; btn.focus({ preventScroll: true });
        root.querySelectorAll('[data-start]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.start === name); });
    }
    function jump(t) { var was = playing; time = clamp(t, 0, total()); var s = sample(time); cam = s.cam; blend = null; walkTo = null; shown = -1; caption(s.i); bar(); dirty = true; if (!was && tour.mode === 'orbit') orbit = orbitFromCam(); }
    root.querySelectorAll('[data-start]').forEach(function (b) { b.onclick = function () { if (ready) start(b.dataset.start); }; });
    btn.onclick = function () { setPlaying(!playing); };
    range.oninput = function () { jump(range.value / 1000 * total()); };
    $('.tour-menu').onclick = function () { setPlaying(false); root.classList.remove('is-open'); $('[data-start="' + tourName + '"]').focus(); };

    var ptr = new Map(), moved = 0, pinch = 0;
    cv.onpointerdown = function (e) { cv.setPointerCapture(e.pointerId); ptr.set(e.pointerId, [e.clientX, e.clientY]); if (ptr.size === 1) moved = 0; pinch = 0; };
    cv.onpointermove = function (e) {
        var a = ptr.get(e.pointerId); if (!a || !tour) return; var dx = e.clientX - a[0], dy = e.clientY - a[1]; ptr.set(e.pointerId, [e.clientX, e.clientY]);
        moved += Math.abs(dx) + Math.abs(dy); if (moved < 7) return;
        if (playing) setPlaying(false); // touching the view takes the controls
        walkTo = null;
        if (ptr.size === 2) { var q = Array.from(ptr.values()), l = Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]); if (pinch) zoom(pinch / l, (l - pinch) * .012); pinch = l; return; }
        var k = 2.2 / cv.clientHeight * (tour.mode === 'walk' ? 1 : 1.3);
        if (tour.mode === 'orbit') { orbit.a -= dx * k; orbit.e += dy * k; applyOrbit(); }
        else { cam.y += dx * k; cam.t = clamp(cam.t + dy * k, -1.2, 1.2); dirty = true; }
    };
    cv.onpointerup = cv.onpointercancel = function (e) {
        var had = ptr.delete(e.pointerId); if (!had || !tour || moved >= 7 || e.type === 'pointercancel') return;
        if (playing) { setPlaying(false); return; }
        if (tour.mode !== 'walk') return;
        var r = cv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 2 - 1, y = 1 - (e.clientY - r.top) / r.height * 2;
        var d = add(add(view.f, view.r, x * view.kx), view.u, y * view.k), t = d[2] < -.02 ? ((tour.floor === undefined ? 6.4 : tour.floor) - cam.p[2]) / d[2] : 0;
        if (t > 0) { var q = add(cam.p, d, Math.min(t, 14)); walkTo = area ? [q[0], q[1], E] : free(q); }
    };
    function zoom(f, s) { if (tour.mode === 'orbit') { orbit.r *= f; applyOrbit(); } else { var d = dirOf(cam.y, 0); cam.p = free(add(cam.p, d, s)); dirty = true; } }
    cv.addEventListener('wheel', function (e) { if (!tour) return; e.preventDefault(); if (playing) setPlaying(false); zoom(Math.exp(e.deltaY * .001), -e.deltaY * .003); }, { passive: false });
    var keys = new Set(), MAP = { ArrowUp: 'f', w: 'f', ArrowDown: 'b', s: 'b', ArrowLeft: 'l', a: 'l', ArrowRight: 'r', d: 'r' };
    addEventListener('keydown', function (e) {
        if (!root.classList.contains('is-open') || e.ctrlKey || e.metaKey || e.altKey) return;
        if (e.key === 'Escape') { $('.tour-menu').click(); return; }
        if (e.target === range) return;
        if (e.key === ' ' && e.target.tagName !== 'BUTTON') { e.preventDefault(); setPlaying(!playing); return; }
        if (MAP[e.key]) { e.preventDefault(); if (playing) setPlaying(false); walkTo = null; keys.add(MAP[e.key]); }
    });
    addEventListener('keyup', function (e) { keys.delete(MAP[e.key]); }); addEventListener('blur', function () { keys.clear(); });
    function stepKeys(dt) {
        var f = (keys.has('f') ? 1 : 0) - (keys.has('b') ? 1 : 0), s = (keys.has('l') ? 1 : 0) - (keys.has('r') ? 1 : 0);
        if (tour.mode === 'orbit') { orbit.a -= s * dt * .9; orbit.r *= 1 - f * dt * .8; applyOrbit(); }
        else { cam.y += s * dt * 1.4; if (f) cam.p = free(add(cam.p, dirOf(cam.y, 0), f * dt * 2.4)); dirty = true; }
    }
    addEventListener('resize', function () { dirty = true; });
    cv.addEventListener('webglcontextlost', function (e) { e.preventDefault(); ready = false; fail(); });

    // ---------- go
    var small = Math.min(screen.width, screen.height) < 700 || (navigator.deviceMemory || 8) < 4 || gl.getParameter(gl.MAX_TEXTURE_SIZE) < 4096;
    ready = true; root.classList.add('is-ready');
    var want = location.hash.slice(1); if (Object.prototype.hasOwnProperty.call(TOURS, want)) start(want);
    requestAnimationFrame(frame);
    window.__tour = { start: start, jump: function (t) { jump(t); }, pause: function () { setPlaying(false); }, state: function () { return { playing: playing, time: time, p: cam.p, y: cam.y, t: cam.t, ready: ready, busy: root.classList.contains('is-loading'), tour: tourName, scale: scale }; } };
})();
