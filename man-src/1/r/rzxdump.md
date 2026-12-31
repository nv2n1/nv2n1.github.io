---

title: "rzxdump(1)"
name: "rzxdump"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rzxdump/"
description: "rzxdump – List contents of Sinclair ZX Spectrum input recording files"
---

<p>rzxdump – List contents of Sinclair ZX Spectrum input recording files</p> <h2>SYNOPSIS</h2>
<pre><code>rzxdump [OPTION] rzxfile...</code></pre><h2>DESCRIPTION</h2>
<p>rzxdump outputs a description of the contents of RZX input recording files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s</i></dt> 
<dd>any snapshot found in the RZX file will be dumped to a file. The filename is the name of the RZX file, followed by the block number and the snapshot extension, e.g. `game_0.szx'. Unlike rzxtool, the snapshot is not processed by libspectrum and is extracted unaltered.</dd> 
<dt><i>-h</i>, <i>--help</i></dt> 
<dd>give brief usage help, listing available options.</dd> 
<dt><i>-V</i>, <i>--version</i></dt> 
<dd>output version information.</dd> 
<dt><i>rzxfile</i></dt> 
<dd>specifies an input recording file whose contents are to be listed.</dd>
</dl> <h2>BUGS</h2>
<p>The contents of compressed blocks are not displayed with in a useful fashion.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/1-rzxcheck/">rzxcheck</a></i>(1), <i><a href="/docs/linux/man/1-rzxtool/">rzxtool</a></i>(1)</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Philip Kendall (philip-fuse@shadowmagic.org.uk).</p>
