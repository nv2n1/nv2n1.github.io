---
title: "al_attach_shader_source(3)"
name: "al_attach_shader_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_attach_shader_source/"
description: "al_attach_shader_source – Allegro 5 API"
---

<p>al_attach_shader_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_attach_shader_source(ALLEGRO_SHADER *shader, ALLEGRO_SHADER_TYPE type,
    const char *source)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Attaches the shader’s source code to the shader object and compiles it. Passing NULL deletes the underlying (OpenGL or DirectX) shader. See also al_attach_shader_source_file(3alleg5) if you prefer to obtain your shader source from an external file.</p>
<p>If you do not use ALLEGRO_PROGRAMMABLE_PIPELINE Allegro’s graphics functions will not use any shader specific functions themselves. In case of a system with no fixed function pipeline (like OpenGL ES 2 or OpenGL 3 or 4) this means Allegro’s drawing functions cannot be used.</p>
<p>TODO: Is ALLEGRO_PROGRAMMABLE_PIPELINE set automatically in this case?</p>
<p>When ALLEGRO_PROGRAMMABLE_PIPELINE is used the following shader uniforms are provided by Allegro and can be accessed in your shaders:</p>
<dl> 
<dt>al_projview_matrix</dt> 
<dd>matrix for Allegro’s orthographic projection multiplied by the al_use_transform(3alleg5) matrix. The type is mat4 in GLSL, and float4x4 in HLSL.</dd> 
<dt>al_use_tex</dt> 
<dd>whether or not to use the bound texture. The type is bool in both GLSL and HLSL.</dd> 
<dt>al_tex</dt> 
<dd>the texture if one is bound. The type is sampler2D in GLSL and texture in HLSL.</dd> 
<dt>al_use_tex_matrix</dt> 
<dd>whether or not to use a texture matrix (used by the primitives addon). The type is bool in both GLSL and HLSL.</dd> 
<dt>al_tex_matrix</dt> 
<dd>the texture matrix (used by the primitives addon). Your shader should multiply the texture coordinates by this matrix. The type is mat4 in GLSL, and float4x4 in HLSL.</dd>
</dl>
<p>With GLSL alpha testing is done in the shader and uses these additional uniforms:</p>
<dl> 
<dt>al_alpha_test</dt> 
<dd>Whether to do any alpha testing. If false, the shader should render the pixel, otherwise it should interpret the values of al_alpha_func and al_alpha_test_val.</dd> 
<dt>al_alpha_func</dt> 
<dd>The alpha testing function used. One of the ALLEGRO_RENDER_FUNCTION(3alleg5) values. The default is ALLEGRO_RENDER_ALWAYS which means all pixels (even completely transparent ones) are rendered. The type is int. See ALLEGRO_RENDER_STATE(3alleg5).</dd> 
<dt>al_alpha_test_val</dt> 
<dd>If alpha testing is not ALLEGRO_RENDER_NEVER or ALLEGRO_RENDER_ALWAYS the alpha value to compare to for alpha testing. The type is float.</dd>
</dl>
<p>For GLSL shaders the vertex attributes are passed using the following variables:</p>
<dl> 
<dt>al_pos</dt> 
<dd>vertex position attribute. Type is vec4.</dd> 
<dt>al_texcoord</dt> 
<dd>vertex texture coordinate attribute. Type is vec2.</dd> 
<dt>al_color</dt> 
<dd>vertex color attribute. Type is vec4.</dd> 
<dt>al_user_attr_0</dt> 
<dd>The vertex attribute declared as ALLEGRO_PRIM_USER_ATTR</dd> 
<dt>al_user_attr_1, ..., al_user_attr_9</dt> 
<dd>The vertex attribute declared as ALLEGRO_PRIM_USER_ATTR + X where X is an integer from 1 to 9</dd>
</dl>
<p>For HLSL shaders the vertex attributes are passed using the following semantics:</p>
<dl> 
<dt>POSITION0</dt> 
<dd>vertex position attribute. Type is float4.</dd> 
<dt>TEXCOORD0</dt> 
<dd>vertex texture coordinate attribute. Type is float2.</dd> 
<dt>TEXCOORD1</dt> 
<dd>vertex color attribute. Type is float4.</dd>
</dl>
<p>Also, each shader variable has a corresponding macro name that can be used when defining the shaders using string literals. Don’t use these macros with the other shader functions as that will lead to undefined behavior.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_VAR_PROJVIEW_MATRIX for “al_projview_matrix”</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_VAR_POS for “al_pos”</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_VAR_COLOR for “al_color”</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_VAR_TEXCOORD for “al_texcoord”</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_VAR_USE_TEX for “al_use_tex”</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_VAR_TEX for “al_tex”</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_VAR_USE_TEX_MATRIX for “al_use_tex_matrix”</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_VAR_TEX_MATRIX for “al_tex_matrix”</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_VAR_ALPHA_FUNCTION for “al_alpha_func”</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_VAR_ALPHA_TEST_VALUE for “al_alpha_test_val”</dd>
</dl>
<p>Examine the output of al_get_default_shader_source(3alleg5) for an example of how to use the above uniforms and attributes.</p>
<p>Returns true on success and false on error, in which case the error log is updated. The error log can be retrieved with al_get_shader_log(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_attach_shader_source_file(3alleg5), al_build_shader(3alleg5), al_get_default_shader_source(3alleg5), al_get_shader_log(3alleg5), ALLEGRO_PRIM_ATTR(3alleg5)</p>
