import cv2,numpy as np
def w(src,q,out,W,H):
    im=cv2.imread(src);m=cv2.getPerspectiveTransform(np.float32(q),np.float32([(0,0),(W,0),(W,H),(0,H)]));cv2.imwrite('in/'+out+'.png',cv2.warpPerspective(im,m,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
z=lambda i,P:[((x-344*i-2)*1.388,(y-2)*1.388) for x,y in P];I='/home/user/san-antero-condo/assets/images/'
w('in/f101_3.png',[(2,14),(196,86),(205,261),(2,277)],'cuadro101',400,290)
w('in/a.png',z(0,[(241,209),(321,194),(311,283),(239,284)]),'girasol',300,240);w('in/b.png',z(1,[(347,188),(414,197),(412,250),(347,248)]),'flores',300,210)
w('in/c.png',z(2,[(697,139),(803,143),(803,173),(697,171)]),'mar1',400,130);w('in/c.png',z(2,[(836,166),(900,162),(900,190),(837,192)]),'mar2',360,150)
w('in/e.png',z(4,[(1434,142),(1533,140),(1533,165),(1436,165)]),'abstracto',400,110);w('in/f.png',z(5,[(1937,42),(2047,49),(2041,135),(1935,136)]),'barco',360,280);w('in/d.png',z(3,[(1091,122),(1115,127),(1122,238),(1104,238)]),'arbol',260,340)
k=1.1693;w('in/z2a.png',[(x*k-2,y*k-2) for x,y in((576,177),(794,149),(806,445),(586,436))],'otono',520,680);w('in/z2b.png',[(x*k-1006,y*k-2) for x,y in((1156,109),(1235,124),(1235,240),(1159,239))],'zen',360,400)
f=lambda P:[((x*k-2217)*604/750,(y*k-2)*604/750) for x,y in P]
w(I+'apto-202-2.jpg',f([(1985,281),(2071,284),(2072,321),(1987,315)]),'mar3',300,120);w(I+'apto-202-2.jpg',f([(2082,331),(2167,331),(2166,361),(2071,359)]),'mar4',300,120)
