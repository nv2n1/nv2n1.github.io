---
title: "al_get_opengl_proc_address(3)"
name: "al_get_opengl_proc_address"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_opengl_proc_address/"
description: "al_get_opengl_proc_address – Allegro 5 API"
---

<p>al_get_opengl_proc_address – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_opengl.h&gt;
void *al_get_opengl_proc_address(const char *name)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Helper to get the address of an OpenGL symbol</p>
<p>Example:</p>
<p>How to get the function <i>glMultiTexCoord3fARB</i> that comes with ARB’s Multitexture extension:</p>
<dl> 
 
<dd> <pre>// define the type of the function
ALLEGRO_DEFINE_PROC_TYPE(void, MULTI_TEX_FUNC,
                         (GLenum, GLfloat, GLfloat, GLfloat));
// declare the function pointer
MULTI_TEX_FUNC glMultiTexCoord3fARB;
// get the address of the function
glMultiTexCoord3fARB = (MULTI_TEX_FUNC) al_get_opengl_proc_address(
                                                        &quot;glMultiTexCoord3fARB&quot;);
    </pre> </dd>
</dl>
<p>If <i>glMultiTexCoord3fARB</i> is not NULL then it can be used as if it has been defined in the OpenGL core library.</p> <p><i>Note:</i> Under Windows, OpenGL functions may need a special calling convention, so it’s best to always use the ALLEGRO_DEFINE_PROC_TYPE macro when declaring function pointer types for OpenGL functions.</p> <p>Parameters:</p>
<p>name - The name of the symbol you want to link to.</p> <h2>RETURN VALUE</h2>
<p>A pointer to the symbol if available or NULL otherwise.</p>
