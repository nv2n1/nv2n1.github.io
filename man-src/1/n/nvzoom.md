---

title: "nvzoom(1)"
name: "nvzoom"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvzoom/"
description: "nvzoom – Scales the given image."
---

<p>nvzoom – Scales the given image.</p> <h2>SYNOPSIS</h2>
<pre><code>nvzoom [OPTION] INFILE [OUTFILE]</code></pre><h2>DESCRIPTION</h2>
<p>nvzoom is part of the NVIDIA texture toolset. The tool scales the image file with support for scaling and some filters.</p>
 <h2>INPUT OPTIONS</h2>
<dl> 
<dt><b>-color</b><i>	</i></dt> 
 
<dt><b>-s <i>value</i></b></dt> 
<dd>Scale factor. Default is 0.5</dd> 
<dt><b>-g <i>value</i></b></dt> 
<dd>Gamma correction. Default is 2.2</dd> 
<dt><b>-f <i>filter</i></b></dt> 
<dd>One of the following filters. Default is box:</dd>
</dl>
<p><b>box</b></p><p><b>triangle</b></p>
<p><b>quadratic</b></p>
<p><b>bspline</b></p>
<p><b>mitchell</b></p>
<p><b>lanczos</b></p>
<p><b>kaiser</b></p>
 <dl> 
<dt><b>-w <i>mode</i></b></dt> 
<dd>One of the following modes. Default is mirror:</dd>
</dl>
<p><b>mirror</b></p><p><b>repeat</b></p>
<p><b>clamp</b></p>
  <h2>AUTHOR</h2>
<p>nvzoom is part of the NVIDIA texture tools</p>
<p>This manual page was written by Lennart Weller &lt;lhw@ring0.de&gt;, for the Debian project (but may be used by others).</p>
