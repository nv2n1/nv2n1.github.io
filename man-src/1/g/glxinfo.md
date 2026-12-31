---

title: "glxinfo(1)"
name: "glxinfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glxinfo/"
description: "glxinfo – show information about the GLX implementation"
---

<p>glxinfo – show information about the GLX implementation</p> <h2>SYNOPSIS</h2>
<pre><code>glxinfo [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>glxinfo</i> program shows information about the OpenGL and GLX implementations running on a given X display.</p>
<p>The information includes details about the server- and client-side GLX implementation, the OpenGL and GLU implementations as well as a list of available GLX visuals.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print visuals info in verbose form.</dd> 
<dt><b>-t</b></dt> 
<dd>Print verbose table.</dd> 
<dt><b>-display <i>display</i></b></dt> 
<dd>Specify the X display to interrogate.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>-i</b></dt> 
<dd>Force an indirect rendering context.</dd> 
<dt><b>-b</b></dt> 
<dd>Find the &quot;best&quot; visual and print its number.</dd> 
<dt><b>-l</b></dt> 
<dd>Print interesting OpenGL limits.</dd>
</dl> <h2>AUTHOR</h2>
<p>glxinfo was written by Brian Paul &lt;brian.paul@tungstengraphics.com&gt;.</p>
<p>This manual page was written by Thierry Reding &lt;thierry@gilfi.de&gt;, for the Debian project (but may be used by others).</p>
