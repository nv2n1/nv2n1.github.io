---

title: "rzxtool(1)"
name: "rzxtool"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rzxtool/"
description: "rzxtool – Modify Sinclair ZX Spectrum input recording files"
---

<p>rzxtool – Modify Sinclair ZX Spectrum input recording files</p> <h2>SYNOPSIS</h2>
<pre><code>rzxtool [-dblock number] [-eblock number,filename] [-iblock number,filename] [-f] [-u] rzxfile [outfile]</code></pre><h2>DESCRIPTION</h2>
<p>rzxtool allows some simple modifications to be made to Sinclair ZX Spectrum input recording files: blocks can be removed, snapshot data can be extracted or snapshots can be inserted into the file. The file can also be uncompressed.</p> <h2>OPTIONS</h2>
<p>-d<i>block number</i></p>
<p>The block number specified will be deleted from the file. Block numbers start at zero and ignore any “creator information” blocks in the file. The modified file will be written to <i>outfile</i>.</p>
<p>-e<i>block number</i>,<i>filename</i></p>
<p>The snapshot in the specified block number will be written to the specified filename. All snapshot formats supported by <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3) are available.</p>
<p>-i<i>block number</i>,<i>filename</i></p>
<p>The snapshot specified in <i>filename</i> will be added to the file at the position specified by <i>block number</i>.</p>
<p>-f</p>
<p>Finalise the RZX file. Any embedded snapshot (except the first one) will be deleted. Fuse can add interspersed snapshots to RZX files to allow rollbacking to a previous time. Action replays submitted to the RZX Archive should not have these snapshots.</p>
<p>-u</p>
<p>When outputting an RZX file, this option causes the input recording data to be output uncompressed; if this option is not given, the data will be compressed using <i><a href="/docs/linux/man/3-zlib/">zlib</a></i>(3).</p>
<p>-h, --help</p>
<p>Give brief usage help, listing available options.</p>
<p>-V, --version</p>
<p>Output version information.</p>
<p><i>rzxfile</i></p>
<p>specifies an input recording file whose contents are to be modified.</p>
<p><i>outfile</i></p>
<p>specifies where the modified input file should be written.</p> <h2>BUGS</h2>
<p>None known</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/1-rzxcheck/">rzxcheck</a></i>(1), <i><a href="/docs/linux/man/1-rzxdump/">rzxdump</a></i>(1), <i><a href="/docs/linux/man/3-zlib/">zlib</a></i>(3)</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Philip Kendall (philip-fuse@shadowmagic.org.uk).</p>
