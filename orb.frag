#version 130
uniform float time;
in vec3 P,C;
in vec2 uv;
out vec4 fragColor;
void main(){
 vec3 n=normalize(cross(dFdx(P),dFdy(P)));
 float wave=sin(P.z*32.+sin(P.x*8.+time)*4.+cos(P.y*13.+time*2.)*3.+time*2.);
 vec3 col=mix(vec3(.01,.12,.58),vec3(.11,.86,1.),.5+.5*wave);
 col+=vec3(.45,.82,1.)*pow(1.-abs(n.y),3.);
 fragColor=vec4(C.r>.3?C:col,1.);
}
