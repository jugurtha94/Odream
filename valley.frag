#version 130
uniform sampler2D p3d_Texture0;
uniform vec3 eye;
in vec3 P;
in vec2 uv;
out vec4 fragColor;
void main(){
 vec3 dir=normalize(P-eye);
 float h=dir.z;
 vec3 photo=texture(p3d_Texture0,vec2(.33+.30*abs(fract(uv.x)*2.-1.),clamp(uv.y+.17,.20,.95))).rgb;
 vec3 dusk=vec3(.023,.055,.12)+vec3(.22,.31,.43)*exp(-abs(h+.06)*4.6);
 vec3 col=mix(photo*vec3(.32,.43,.65),dusk,smoothstep(-.21,.03,h));
 col+=vec3(.44,.21,.08)*exp(-abs(h+.09)*12.)*pow(max(0.,dir.y),3.);
 float stars=fract(sin(dot(floor(dir.xy*620.),vec2(18.91,31.12)))*43856.);
 col+=step(.998,stars)*smoothstep(.04,.31,h)*.42;
 col+=vec3(.66,.8,1.)*pow(max(dot(dir,normalize(vec3(.54,1.,.33))),0.),440.);
 fragColor=vec4(col,1.);
}

