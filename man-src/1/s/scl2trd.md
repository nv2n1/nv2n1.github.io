---

title: "scl2trd(1)"
name: "scl2trd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scl2trd/"
description: "scl2trd – Convert .scl disk images to .trd."
---

<p>scl2trd – Convert .scl disk images to .trd.</p> <h2>SYNOPSIS</h2>
<pre><code>scl2trd [OPTION] sclfile trdfile</code></pre><h2>DESCRIPTION</h2>
<p>scl2trd converts a .scl disk file to a 80 track, double sided (640 KB) .trd disk file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-h</i>, <i>--help</i></dt> 
<dd>give brief usage help, listing available options.</dd> 
<dt><i>-V</i>, <i>--version</i></dt> 
<dd>output version information.</dd> 
<dt><i>sclfile</i></dt> 
<dd>specifies a .scl file whose contents are to be converted.</dd> 
<dt><i>trdfile</i></dt> 
<dd>specifies a .trd file to create.</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1)</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Philip Kendall (philip-fuse@shadowmagic.org.uk).</p>
<p>Dmitry Sanarin's conversion routines from his Glukalka emulator are used.</p>
