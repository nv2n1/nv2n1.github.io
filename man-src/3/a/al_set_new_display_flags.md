---
title: "al_set_new_display_flags(3)"
name: "al_set_new_display_flags"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_display_flags/"
description: "al_set_new_display_flags – Allegro 5 API"
---

<p>al_set_new_display_flags – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_display_flags(int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets various flags to be used when creating new displays on the calling thread. flags is a bitfield containing any reasonable combination of the following:</p>
<dl> 
<dt>ALLEGRO_WINDOWED</dt> 
<dd>Prefer a windowed mode.</dd>
</dl> <p>Under multi-head X (not XRandR/TwinView), the use of more than one adapter is impossible due to bugs in X and GLX. al_create_display(3alleg5) will fail if more than one adapter is attempted to be used.</p> <dl> 
<dt>ALLEGRO_FULLSCREEN_WINDOW</dt> 
<dd>Make the window span the entire screen. Unlike ALLEGRO_FULLSCREEN this will never attempt to modify the screen resolution. Instead the pixel dimensions of the created display will be the same as the desktop.</dd>
</dl> <p>The passed width and height are only used if the window is switched out of fullscreen mode later but will be ignored initially.</p>
<p>Under Windows and X11 a fullscreen display created with this flag will behave differently from one created with the ALLEGRO_FULLSCREEN flag - even if the ALLEGRO_FULLSCREEN display is passed the desktop dimensions. The exact difference is platform dependent, but some things which may be different is how alt-tab works, how fast you can toggle between fullscreen/windowed mode or how additional monitors behave while your display is in fullscreen mode.</p>
<p>Additionally under X, the use of more than one adapter in multi-head mode or with true Xinerama enabled is impossible due to bugs in X/GLX, creation will fail if more than one adapter is attempted to be used.</p> <dl> 
<dt>ALLEGRO_FULLSCREEN</dt> 
<dd>Prefer a fullscreen mode.</dd>
</dl> <p>Under X the use of more than one FULLSCREEN display when using multi-head X, or true Xinerama is not possible due to bugs in X and GLX, display creation will fail if more than one adapter is attempted to be used.</p> <p><i>Note:</i> Prefer using ALLEGRO_FULLSCREEN_WINDOW as it typically provides a better user experience as the monitor doesn’t change resolution and switching away from your game via Alt-Tab works smoothly. ALLEGRO_FULLSCREEN is typically less well supported compared to ALLEGRO_FULLSCREEN_WINDOW.</p> <dl> 
<dt>ALLEGRO_RESIZABLE</dt> 
<dd>The display is resizable (only applicable if combined with ALLEGRO_WINDOWED).</dd> 
<dt>ALLEGRO_MAXIMIZED</dt> 
<dd>The display window will be maximized (only applicable if combined with ALLEGRO_RESIZABLE). Since: 5.1.12</dd> 
<dt>ALLEGRO_OPENGL</dt> 
<dd>Require the driver to provide an initialized OpenGL context after returning successfully.</dd> 
<dt>ALLEGRO_OPENGL_3_0</dt> 
<dd>Require the driver to provide an initialized OpenGL context compatible with OpenGL version 3.0.</dd> 
<dt>ALLEGRO_OPENGL_FORWARD_COMPATIBLE</dt> 
<dd>If this flag is set, the OpenGL context created with ALLEGRO_OPENGL_3_0 will be forward compatible <i>only</i>, meaning that all of the OpenGL API declared deprecated in OpenGL 3.0 will not be supported. Currently, a display created with this flag will <i>not</i> be compatible with Allegro drawing routines; the display option ALLEGRO_COMPATIBLE_DISPLAY will be set to false.</dd> 
<dt>ALLEGRO_OPENGL_ES_PROFILE</dt> 
<dd>Used together with ALLEGRO_OPENGL, requests that the OpenGL context uses the OpenGL ES profile. A specific version can be requested with al_set_new_display_option(3alleg5). Note: Currently this is only supported by the X11/GLX driver. Since: 5.1.13</dd> 
<dt>ALLEGRO_OPENGL_CORE_PROFILE</dt> 
<dd>Used together with ALLEGRO_OPENGL, requests that the OpenGL context uses the OpenGL Core profile. A specific version can be requested with al_set_new_display_option(3alleg5). Note: Currently this is only supported by the X11/GLX driver. Since: 5.2.7</dd> 
<dt>ALLEGRO_DIRECT3D</dt> 
<dd>Require the driver to do rendering with Direct3D and provide a Direct3D device.</dd> 
<dt>ALLEGRO_PROGRAMMABLE_PIPELINE</dt> 
<dd>Require a programmable graphics pipeline. This flag is required to use ALLEGRO_SHADER(3alleg5) objects. Since: 5.1.6</dd> 
<dt>ALLEGRO_FRAMELESS</dt> 
<dd>Try to create a window without a frame (i.e. no border or titlebar). This usually does nothing for fullscreen modes, and even in windowed modes it depends on the underlying platform whether it is supported or not. Since: 5.0.7, 5.1.2</dd> 
<dt>ALLEGRO_NOFRAME</dt> 
<dd>Original name for ALLEGRO_FRAMELESS. This works with older versions of Allegro.</dd> 
<dt>ALLEGRO_GENERATE_EXPOSE_EVENTS</dt> 
<dd>Let the display generate expose events.</dd> 
<dt>ALLEGRO_GTK_TOPLEVEL</dt> 
<dd>Create a GTK toplevel window for the display, on X. This flag is conditionally defined by the native dialog addon. You must call al_init_native_dialog_addon(3alleg5) for it to succeed. ALLEGRO_GTK_TOPLEVEL is incompatible with ALLEGRO_FULLSCREEN. Since: 5.1.5</dd> 
<dt>ALLEGRO_DRAG_AND_DROP</dt> 
<dd>If a display is created with the ALLEGRO_DRAG_AND_DROP flag it will generate ALLEGRO_EVENT_DROP events when files or text are dropped over the display.</dd>
</dl> <p><i>[Unstable API]:</i> This is an experimental feature and currently only works for the X11 backend.</p> <p>Since: 5.2.9</p> <p>0 can be used for default values.</p> <h2>SEE ALSO</h2>
<p>al_set_new_display_option(3alleg5), al_get_display_option(3alleg5), al_set_display_option(3alleg5)</p>
