---
title: "pixz(1)"
name: "pixz"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pixz/"
description: "pixz – parallel, indexed xz compressor"
---

<p>pixz – parallel, indexed xz compressor</p> <h2>SYNOPSIS</h2>
<pre><code>pixz [OPTIONS] [INPUT [OUTPUT]]</code></pre><h2>DESCRIPTION</h2>
<p>pixz compresses and decompresses files using multiple processors. If the input looks like a <a href="/docs/linux/man/1-tar/">tar</a>(1) archive, it also creates an index of all the files in the archive. This allows the extraction of only a small segment of the tarball, without needing to decompress the entire archive.</p> <h2>OPTIONS</h2>
<p>By default, pixz uses standard input and output, unless <i>INPUT</i> and <i>OUTPUT</i> arguments are provided. If pixz is provided with input but no output, it will delete the input once it’s done.</p>
<p><b>-d</b></p>
<p>Decompress, instead of compress.</p>
<p><b>-t</b></p>
<p>Force non-tarball mode. By default, pixz auto-detects tar data, and if found enters tarball mode. When compressing in non-tarball mode, no archive index will be created. When decompressing, fast extraction will not be available.</p>
<p><b>-l</b></p>
<p>List the archive contents. In tarball mode, lists the files in the tarball. In non-tarball mode, lists the blocks of compressed data.</p>
<p><b>-x</b> <i>PATH</i></p>
<p>Extract certain members from an archive, quickly. All members whose path begins with <i>PATH</i> will be extracted.</p>
<p><b>-i</b> <i>INPUT</i></p>
<p>Use <i>INPUT</i> as the input.</p>
<p><b>-o</b> <i>OUTPUT</i></p>
<p>Use OUTPUT as the output.</p>
<p><b>-#</b></p>
<p>Set compression level, from -0 (lowest compression, fastest) to -9 (highest compression, slowest).</p>
<p><b>-e</b></p>
<p>Use &quot;extreme&quot; compression, which is much slower and only yields a marginal decrease in size.</p>
<p><b>-p</b> <i>CPUS</i></p>
<p>Set the number of CPU cores to use. By default pixz will use the number of cores on the system.</p>
<p><b>-f</b> <i>FRACTION</i></p>
<p>Set the size of each compression block, relative to the LZMA dictionary size (default is 2.0). Higher values give better compression ratios, but use more memory and make random access less efficient. Values less than 1.0 aren’t very efficient.</p>
<p><b>-q</b> <i>SIZE</i></p>
<p>Set the number of blocks to allocate for the compression queue (default is 1.3 * cores + 2, rounded up). Higher values give better throughput, up to a point, but use more memory. Values less than the number of cores will make some cores sit idle.</p>
<p><b>-h</b></p>
<p>Show pixz’s online help.</p> <h2>EXAMPLES</h2>
<p>pixz &lt; myfile &gt; myfile.xz</p>
<p>Compress a file with pixz.</p>
<p>pixz myfile</p>
<p>Compress to myfile.pxz, removing the original.</p>
<p>tar -Ipixz -cf output.tpxz directory</p>
<p>Make tar use pixz for compression.</p>
<p>pixz -x path/to/file &lt; input.tpxz | tar x</p>
<p>Extract one file from an archive, quickly.</p> <h2>AUTHOR</h2>
<p>pixz is written by Dave Vasilevsky.</p> <h2>RESOURCES</h2>
<p>The pixz homepage: http://github.com/vasi/pixz/</p>
<p>Source downloads: https://github.com/vasi/pixz/releases/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2010 Dave Vasilevsky. Use of this software is granted under the FreeBSD License.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xz/">xz</a>(1), <a href="/docs/linux/man/1-tar/">tar</a>(1)</p>
