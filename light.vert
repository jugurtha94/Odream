#version 130
uniform mat4 p3d_ModelViewProjectionMatrix,p3d_ModelMatrix;
in vec4 p3d_Vertex,p3d_Color;
in vec2 p3d_MultiTexCoord0;
out vec3 P,C;
out vec2 uv;
void main(){
 P=(p3d_ModelMatrix*p3d_Vertex).xyz;
 C=p3d_Color.rgb;uv=p3d_MultiTexCoord0;
 gl_Position=p3d_ModelViewProjectionMatrix*p3d_Vertex;
}
