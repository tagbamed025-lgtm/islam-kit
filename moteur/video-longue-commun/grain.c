// incrustation « overlay » du grain papier : gcc -O3 -march=native -shared -fPIC
#include <stdint.h>
static uint8_t L[256][256];
void init(float op){for(int g=0;g<256;g++)for(int b=0;b<256;b++){float x=b/255.f,s=g/255.f;float o=x<.5f?2*x*s:1-2*(1-x)*(1-s);float r=x+(o-x)*op;L[g][b]=(uint8_t)(r*255+.5f);}}
void apply(uint8_t*p,int w,int h,const uint8_t*g,int gw,int gh,int ox,int oy){
 for(int y=0;y<h;y++){const uint8_t*gr=g+((y-oy)%gh+gh)%gh*gw*3;int x0=((-ox)%gw+gw)%gw;uint8_t*q=p+y*w*3;for(int x=0;x<w;x++,q+=3){const uint8_t*s=gr+x0*3;q[0]=L[s[0]][q[0]];q[1]=L[s[1]][q[1]];q[2]=L[s[2]][q[2]];if(++x0==gw)x0=0;}}}
