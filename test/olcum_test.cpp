#include "../alarm_devresi/olcum.h"
#include <assert.h>
#include <math.h>
#include <stdio.h>
int main(){
  Olcum f=hesapla(20,60); assert(fabs(f.usv-0.114)<0.002); assert(guncelle(NORMAL,f)==NORMAL);
  assert(guncelle(NORMAL,hesapla(0,60))==ARIZA);
  assert(guncelle(NORMAL,hesapla(200000,60))==ACIL);
  assert(hesapla(200000,60).olcek_asimi);
  assert(guncelle(NORMAL,hesapla(180,60))==GIDA_KISITI);
  Olcum a{0,0.9f,false,false},b{0,0.7f,false,false};
  assert(guncelle(GIDA_KISITI,a)==GIDA_KISITI); assert(guncelle(GIDA_KISITI,b)==DIKKAT);
  float t=100/USV_PER_CPM/60, m=t/(1+t*OLU_ZAMAN_S);
  assert(fabs(hesapla((uint32_t)(m*60),60).usv-100)<0.5);
  printf("olcum mantigi tamam; olcek ust siniri %.0f uSv/h\n",hesapla(200000,60).usv);
}
