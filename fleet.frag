#version 130
uniform float typeID,visibility;
uniform vec4 moment;
uniform vec3 observer;
in vec3 P,C;
in vec2 uv;
out vec4 fragColor;
void main(){
 vec3 N=normalize(cross(dFdx(P),dFdy(P)));
 vec3 V=normalize(observer-P);
 float fres=pow(1.-abs(dot(N,V)),3.);
 vec3 L=normalize(vec3(.4,.6,-.65));
 float shine=pow(max(0.,dot(reflect(-L,N),V)),24.);
 float edge=min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y));
 float pulse=.86+.14*sin(moment.x*1.7+length(P.xy-vec2(13.54,14.7))*1.4);
 vec3 col=C*vec3(.39,.55,.72)*(.32+.45*abs(dot(N,L))+.38*fres);
 col*=.56+.44*smoothstep(.0,.034,edge);
 col+=vec3(.32,.54,.73)*(shine*.45+fres*.21);
 float center=length(P.xy-vec2(13.54,14.7));
 col+=vec3(.08,.38,.59)*exp(-abs(center-3.)*.45)*(.53+moment.y);
 float detail=1.-smoothstep(.012,.06,fwidth(uv.y));
 float grooves=mix(.63,abs(sin(uv.y*28.)),detail);
 float seam=smoothstep(.04,.09,edge);
 col*=.83+.17*grooves;
 col+=vec3(.09,.18,.22)*smoothstep(.97,1.,grooves)*seam;
 if(typeID==1.)col=C*pulse*(.76+.54*smoothstep(0.,.39,edge));
 if(typeID==3.)col=C*moment.y;
 col=mix(vec3(.084,.145,.236),col,visibility);
 if(typeID==2.){
    float ray=.5+.5*sin(uv.x*6.28*3.+moment.x+P.z*.14);
    fragColor=vec4(C,moment.y*(.052+.09*ray+.23*fres)*smoothstep(3.,6.,P.z));
    return;
 }
 fragColor=vec4(col,1.);
}
