#version 130
uniform sampler2D p3d_Texture0,shadeMap,contactMap;
uniform vec3 eye,aim;
uniform vec4 passage,arrival;
uniform float night,kind,torch;
in vec3 P,C;
in vec2 uv;
out vec4 fragColor;
float lamp(vec3 pos,vec3 N){
 vec3 l=pos-P;
 return (0.32+0.68*abs(dot(N,normalize(l))))/(.59+.42*dot(l,l));
}
void main(){
 vec4 tex=texture(p3d_Texture0,uv);
 if(tex.a<.43)discard;
 vec3 N=normalize(cross(dFdx(P),dFdy(P)));
 vec3 d=P-eye;
 float r=length(d);
 vec3 a=tex.rgb*C;
 if(kind==2. && night<.5)discard;
 vec3 moon=vec3(.31,.43,.61)*(.64+.36*abs(dot(N,normalize(vec3(.4,.1,1.)))));
 float lights=lamp(vec3(14.55,10.21,4.99),N)+lamp(vec3(11.76,11.56,5.1),N)+lamp(vec3(16,-.25,2.2),N)+.57*lamp(vec3(8.,-.94,4.79),N)+.78*lamp(vec3(18,16,6),N);
 vec3 lit=moon+vec3(1.14,.77,.44)*lights;
 lit+=torch*vec3(1.8,1.87,1.96)*smoothstep(.75,.99,dot(aim,normalize(d)))/(1.+.037*r*r);
 float shade=1.;
 if(P.z<3.22 && N.z>.64){
    if(P.y<0.)shade*=.53+.47*smoothstep(-.2,2.,-P.y+.7*max(P.x-14.,0.));
    if(P.y>11.)shade*=.49+.51*smoothstep(0.,2.2,min(19.9-P.y,min(20.-P.x,P.y-11.+max(0.,P.x-15.))));
    if(P.y>0. && P.y<11. && P.x>16.)shade*=.51+.49*smoothstep(0.,1.15,min(P.x-16.,19.71-P.x));
    if(P.x>12. && P.x<15.1 && P.y>5.7 && P.y<11.)shade*=.48+.52*smoothstep(0.,.61,min(11.-P.y,min(P.x-12.,15.-P.x)));
 }
 if(kind==0. && P.y<1.6 && P.z>3.18 && P.x<14.)shade*=.55+.45*smoothstep(0.,.72,abs(P.z-5.97));
 if(kind==4.){
   vec2 st=(P.xy+vec2(16.))/48.;
   shade*=mix(.45,1.,texture(shadeMap,st).r);
   a*=.83+.34*texture(p3d_Texture0,uv*.21).r;
 }
 if(kind==5.)a*=vec3(.78,.89,.73)*(.79+.29*uv.y);
 a*=shade;
 vec3 col=a*mix(vec3(1.),lit,night);
 if(kind==1.){
    float h=normalize(d).z;
    float seam=smoothstep(.35,.5,abs(uv.x-.5));
    vec3 sky=mix(vec3(.64,.7,.8),vec3(.56,.64,.78),smoothstep(.06,.78,h));
    if(r>100. && P.z<94.)a=mix(a,sky,max(smoothstep(.22,.58,h),seam*smoothstep(.05,.23,h)));
    else a=mix(sky,a,.62*smoothstep(.56,.84,h));
    col=mix(a,a*vec3(.135,.22,.355),night);
 }
 else if(kind==2.)col=C;
 else if(kind==3.)col=vec3(1.,.79,.45);
 else col=mix(col,mix(vec3(.71,.76,.82),vec3(.09,.14,.22),night),1.-exp(-.0038*r));
 float sweep=passage.w*exp(-.00058*dot(P.xy-passage.xy,P.xy-passage.xy));
 float beam=exp(-.048*dot(P.xy-vec2(13.54,14.7),P.xy-vec2(13.54,14.7)));
 vec3 ice=vec3(.35,.8,1.);
 if(kind==1.){
    float halo=pow(max(0.,dot(normalize(d),normalize(passage.xyz-eye))),6.);
    col+=ice*(passage.w*(.14+.43*halo)+.052*arrival.x);
 }else if(kind!=2.){
    col+=ice*(a+.06)*(.19*passage.w+.58*sweep+.12*arrival.x+beam*(arrival.y*.68+1.12*arrival.z));
 }
 if(kind==6.){
    float pool=.36*lamp(vec3(9.3,5.5,5.63),N)+.34*lamp(vec3(9.1,8.69,5.57),N)+.33*lamp(vec3(4.78,6.14,5.6),N)+.3*lamp(vec3(13.55,9.3,5.62),N);
    float base=.69+.16*N.z+.065*N.x+.22*(1.-night);
    vec3 surface=tex.rgb*C;
    col=surface*(vec3(1.,.96,.89)*(base+pool)+.22*lit);
    col*=mix(texture(contactMap,P.xy/vec2(16.,12.)).r,1.,smoothstep(3.21,3.54,P.z));
    col+=surface*ice*passage.w*.12;
    col*=.83+.17*smoothstep(3.2,3.44,P.z)+.12*max(0.,N.z);
 }
 fragColor=vec4(col,1.);
}
