---
title: "tk_deleteimage(3)"
name: "tk_deleteimage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_deleteimage/"
description: "Tk_DeleteImage – Destroy an image."
---

<p>Tk_DeleteImage – Destroy an image.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_DeleteImage(interp, name)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter for which the image was created.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>Name of the image.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_DeleteImage</b> deletes the image given by <i>interp</i> and <i>name</i>, if there is one. All instances of that image will redisplay as empty regions. If the given image does not exist then the procedure has no effect.</p> <h2>KEYWORDS</h2>
<p>delete image, image manager</p>
