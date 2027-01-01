---
title: "mframe(3)"
name: "mframe"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mframe/"
description: "mframe –"
---

<p>mframe –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MFrame* mframe (MPlist * plist)</code></pre><h2>DESCRIPTION</h2>
<p>Create a new frame. The <b>mframe()</b> function creates a new frame with parameters listed in <b>plist</b> which may be NULL.</p>
<p>The recognized keys in <b>plist</b> are window system dependent.</p>
<p>The following key is always recognized.</p>

<dl> 
<dt>•</dt> 
<dd><b>Mdevice</b>, the value must be one of <b>Mx</b>, <b>Mgd</b>, and <b>Mnil</b>.</dd>
</dl>
<p>If the value is <b>Mx</b>, the frame is for X Window System. The argument <b>MDrawWindow</b> specified together with the frame must be of type Window. The frame is both readable and writable, thus all GUI functions can be used.</p>
<p>If the value is <b>Mgd</b>, the frame is for an image object of GD library. The argument <b>MDrawWindow</b> specified together with the frame must be of type gdImagePtr. The frame is writable only, thus functions minput_XXX can't be used for the frame.</p>
<p>If the value is <b>Mnil</b>, the frame is for a null device. The frame is not writable nor readable, thus functions mdraw_XXX that require the argument <b>MDrawWindow</b> and functions minput_XXX can't be used for the frame.</p>
<dl> 
<dt>•</dt> 
<dd><b>Mface</b>, the value must be a pointer to <b>MFace</b>.</dd>
</dl>
<p>The value is used as the default face of the frame.</p>
<p>In addition, if the value of the key <b>Mdevice</b> is <b>Mx</b>, the following keys are recognized. They are to specify the root window and the depth of drawables that can be used with the frame.</p>

<dl> 
<dt>•</dt> 
<dd><b>Mdrawable</b>, the value type must be Drawable.</dd>
</dl>
<p>A parameter of key <b>Mdisplay</b> must also be specified. The created frame can be used for drawables whose root window and depth are the same as those of the specified drawable on the specified display.</p>
<p>When this parameter is specified, the parameter of key <b>Mscreen</b> is ignored.</p>
<dl> 
<dt>•</dt> 
<dd><b>Mwidget</b>, the value type must be Widget.</dd>
</dl>
<p>The created frame can be used for drawables whose root window and depth are the same as those of the specified widget.</p>
<p>If a parameter of key <b>Mface</b> is not specified, the default face is created from the resources of the widget.</p>
<p>When this parameter is specified, the parameters of key <b>Mdisplay</b>, <b>Mscreen</b>, <b>Mdrawable</b>, <b>Mdepth</b> are ignored.</p>
<dl> 
<dt>•</dt> 
<dd><b>Mdepth</b>, the value type must be unsigned.</dd>
</dl>
<p>The created frame can be used for drawables of the specified depth.</p>
<dl> 
<dt>•</dt> 
<dd><b>Mscreen</b>, the value type must be (Screen *).</dd>
</dl>
<p>The created frame can be used for drawables whose root window is the same as the root window of the specified screen, and depth is the same at the default depth of the screen.</p>
<p>When this parameter is specified, parameter of key <b>Mdisplay</b> is ignored.</p>
<dl> 
<dt>•</dt> 
<dd><b>Mdisplay</b>, the value type must be (Display *).</dd>
</dl>
<p>The created frame can be used for drawables whose root window is the same as the root window for the default screen of the display, and depth is the same as the default depth of the screen.</p>
<dl> 
<dt>•</dt> 
<dd><b>Mcolormap</b>, the value type must be (Colormap).</dd>
</dl>
<p>The created frame uses the specified colormap.</p>
<dl> 
<dt>•</dt> 
<dd><b>Mfont</b>, the value must be <b>Mx</b>, <b>Mfreetype</b>, or <b>Mxft</b>.</dd>
</dl>
<p>The created frame uses the specified font backend. The value <b>Mx</b> instructs to use X core fonts, <b>Mfreetype</b> to use local fonts supported by FreeType fonts, and <b>Mxft</b> to use local fonts via Xft library. You can specify this parameter more than once with different values if you want to use multiple font backends. This is ignored if the specified font backend is not supported on the device.</p>
<p>When this parameter is not specified, all font backend supported on the device are used.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mframe()</b> returns a pointer to a newly created frame. Otherwise, it returns NULL.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
