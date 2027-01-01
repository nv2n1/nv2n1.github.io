---

title: "ccache-swig(1)"
name: "ccache-swig"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ccache-swig/"
description: "ccache-swig – a fast compiler cache"
---

<p>ccache-swig – a fast compiler cache</p> <h2>SYNOPSIS</h2>
<pre><code>ccache-swig [OPTION]
ccache-swig &lt;compiler&gt; [COMPILER OPTIONS]
&lt;compiler&gt; [COMPILER OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>ccache-swig is a compiler cache. It speeds up re-compilation of C/C++/SWIG code by caching previous compiles and detecting when the same compile is being done again. ccache-swig is ccache plus support for SWIG.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>show statistics summary</dd> 
<dt><b>-z</b></dt> 
<dd>zero statistics</dd> 
<dt><b>-c</b></dt> 
<dd>run a cache cleanup</dd> 
<dt><b>-C</b></dt> 
<dd>clear the cache completely</dd> 
<dt><b>-F</b> &lt;maxfiles&gt;</dt> 
<dd>set maximum files in cache</dd> 
<dt><b>-M</b> &lt;maxsize&gt;</dt> 
<dd>set maximum size of cache (use G, M or K)</dd> 
<dt><b>-h</b></dt> 
<dd>this help page</dd> 
<dt><b>-V</b></dt> 
<dd>print version number</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Rafael Laboissi??re &lt;rafael@debain.org&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright Andrew Tridgell 2002 Released under the GNU GPL v2 or later</p> <h2>SEE ALSO</h2>
<p>For more information, see file /usr/share/doc/swig/Manual/CCache.html from the swig-doc package.</p>
