---

title: "memusagestat(1)"
name: "memusagestat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-memusagestat/"
description: "memusagestat – generate graphic from memory profiling data"
---

<p>memusagestat – generate graphic from memory profiling data</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>memusagestat</code></td> <td>[<i>option</i> ...] <i>datafile</i> [<i>outfile</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>memusagestat</b> creates a PNG file containing a graphical representation of the memory profiling data in the file <i>datafile</i>; that file is generated via the <i>-d</i> (or <i>--data</i>) option of <b><a href="/docs/linux/man/1-memusage/">memusage</a></b>(1).</p>
<p>The red line in the graph shows the heap usage (allocated memory) and the green line shows the stack usage. The x-scale is either the number of memory-handling function calls or (if the <i>-t</i> option is specified) time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o </b><i>file</i></dt> 
 
<dt><b>--output=</b><i>file</i></dt> 
<dd>Name of the output file.</dd> 
<dt><b>-s </b><i>string</i></dt> 
 
<dt><b>--string=</b><i>string</i></dt> 
<dd>Use <i>string</i> as the title inside the output graph.</dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--time</b></dt> 
<dd>Use time (rather than number of function calls) as the scale for the X axis.</dd> 
<dt><b>-T</b></dt> 
 
<dt><b>--total</b></dt> 
<dd>Also draw a graph of total memory consumption.</dd> 
<dt><b>-x </b><i>size</i></dt> 
 
<dt><b>--x-size=</b><i>size</i></dt> 
<dd>Make the output graph <i>size</i> pixels wide.</dd> 
<dt><b>-y </b><i>size</i></dt> 
 
<dt><b>--y-size=</b><i>size</i></dt> 
<dd>Make the output graph <i>size</i> pixels high.</dd> 
<dt><b>-?</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage message and exit.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>BUGS</h2>
<p>To report bugs, see <a href="http://www.gnu.org/software/libc/bugs.html">http://www.gnu.org/software/libc/bugs.html</a></p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/1-memusage/">memusage</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memusage/">memusage</a></b>(1), <b><a href="/docs/linux/man/1-mtrace/">mtrace</a></b>(1)</p>
