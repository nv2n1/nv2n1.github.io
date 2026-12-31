---

title: "listbasic(1)"
name: "listbasic"
section: "1"
letter: "l"
url: "/docs/linux/man/1-listbasic/"
description: "listbasic – Extract the BASIC from a ZX Spectrum file"
---

<p>listbasic – Extract the BASIC from a ZX Spectrum file</p> <h2>SYNOPSIS</h2>
<pre><code>listbasic [OPTION] file</code></pre><h2>DESCRIPTION</h2>
<p>listbasic extracts the BASIC listing from a ZX Spectrum snapshot or tape file and prints it to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-b</i></dt> 
<dd>specifies that the program to list is a Beta BASIC program.</dd> 
<dt><i>-h</i>, <i>--help</i></dt> 
<dd>give brief usage help, listing available options.</dd> 
<dt><i>-V</i>, <i>--version</i></dt> 
<dd>output version information.</dd> 
<dt><i>file</i></dt> 
<dd>specifies a snapshot or tape image from which to extract the BASIC, which must be in a format supported by <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3).</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3)</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Philip Kendall (philip-fuse@shadowmagic.org.uk).</p>
<p>Chris Cowley wrote <i>SnapList</i>, (<i>http://freestuff.grok.co.uk/snaplist/index.html</i>), on which listbasic is very heavily based.</p>
