---
title: "dizzy-render(8)"
name: "dizzy-render"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dizzy-render/"
description: "dizzy-render – seed a directory with cached texture files"
---

<p>dizzy-render – seed a directory with cached texture files</p> <h2>SYNOPSIS</h2>
<pre><code>dizzy-render -o output-dir -r resolution [names...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dizzy-render</b> can be used to preseed a directory with cached textures. Why an extra tool, if Dizzy can do this itself? Well, people might want to generate textures in the installation script of a distro package, where it's unlikely or at least unwanted that an X11 program spawns to render textures.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>output-dir</i></dt> 
 
<dt><b>--output-path</b> <i>output-dir</i></dt> 
<dd>Dump the textures to this directory. The directory will be created if it does not exist. The default value is <i>/var/cache/dizzy/textures</i>.</dd> 
<dt><b>-r</b> <i>resolution</i></dt> 
 
<dt><b>--resolution</b> <i>resolution</i></dt> 
<dd>Sets the resolution at which the textures will be rendered. The default value is 256, just like Dizzy's default resolution.</dd>
</dl>
<p>The options can be followed by a list of <i>names</i>. If there are any such <i>names</i> specified, only textures with these names will be rendered.</p> <h2>CAVEATS</h2>
<p>This tool cannot make use of GLSL shaders to speed up rendering. But on the other hand, the cache files are not portable, and there is no need to generate them on a GLSL supporting machine.</p>
<p>This is not even recommended, as performance tests have shown GLSL rendering to be much faster than loading the textures from disk for high resolutions.</p>
