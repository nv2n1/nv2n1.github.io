---

title: "snapconv(1)"
name: "snapconv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snapconv/"
description: "snapconv – Sinclair ZX Spectrum snapshot converter"
---

<p>snapconv – Sinclair ZX Spectrum snapshot converter</p> <h2>SYNOPSIS</h2>
<pre><code>snapconv [ -c ] [ -n ] [ -f ] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>snapconv converts between ZX Spectrum snapshot files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-c</i></dt> 
<dd>specifies that all data in the output snapshot should be compressed, even if that compression will result in a bigger file than if some data is left uncompressed. This helps compatibility with some buggy programs that can only read entirely compressed .z80 files.</dd> 
<dt><i>-n</i></dt> 
<dd>specifies that the output snapshot should be uncompressed.</dd> 
<dt><i>-f</i></dt> 
<dd>specifies that the A and F and A' and F' registers should be swapped. Version 0.5.0 and older of <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3) had a bug that resulted in these registers being swapped in SZX snapshots only. Version 0.5.1 and newer of <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3) automatically recognise these snapshots and correct the problem, but this flag is necessary to fix some snapshots created by <i>development versions only</i> of <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3) which had the bug fixed, but cannot be distinguished from snapshots containing the bug.</dd> 
<dt><i>-h</i>, <i>--help</i></dt> 
<dd>give brief usage help, listing available options.</dd> 
<dt><i>-V</i>, <i>--version</i></dt> 
<dd>output version information.</dd> 
<dt><i>infile</i></dt> 
<dd>specifies the snapshot to be converted. This file can be in any of the snapshot formats supported by <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3).</dd> 
<dt><i>outfile</i></dt> 
<dd>specifies the output snapshot. The format will be determined by the file extension and can be in any of the formats <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3) supports for output.</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3), <i><a href="/docs/linux/man/1-listbasic/">listbasic</a></i>(1), <i><a href="/docs/linux/man/1-snap2tzx/">snap2tzx</a></i>(1)</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Philip Kendall (philip-fuse@shadowmagic.org.uk).</p>
