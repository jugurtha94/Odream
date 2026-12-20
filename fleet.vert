#version 130
uniform mat4 p3d_ModelViewProjectionMatrix,p3d_ModelMatrix;
uniform float typeID;
uniform vec4 moment;
in vec4 p3d_Vertex,p3d_Color;
in vec2 p3d_MultiTexCoord0;
out vec3 P,C;
out vec2 uv;
void main(){
 vec4 vertex=p3d_Vertex;
 if(typeID==3.)vertex.z=mod(vertex.z+moment.z*(1.9+.43*length(vertex.xy)),29.);
 P=(p3d_ModelMatrix*vertex).xyz;
 C=p3d_Color.rgb;uv=p3d_MultiTexCoord0;
 gl_Position=p3d_ModelViewProjectionMatrix*vertex;
}
