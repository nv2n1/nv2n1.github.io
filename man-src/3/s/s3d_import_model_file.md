---
title: "s3d_import_model_file(3)"
name: "s3d_import_model_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_import_model_file/"
description: "s3d_import_model_file – read model from file"
---

<p>s3d_import_model_file – read model from file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_import_model_file(const char *fname);</code></pre><h2>DESCRIPTION</h2>
<p>Imports an 3d object file and returns the object number. Quite a number of formats are supported, like 3D Studio (.3ds, .prj), Lightwave (.lw, .lwb, .lwo), Quake Models (.md3), or simply everything libg3d supports. :)</p>

<p><br/>
<b>Warning</b>
</p><p>Of course, you won't forget to toggle it visible, won't you?</p>
 <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
