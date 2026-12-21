---

title: "mtrace(1)"
name: "mtrace"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtrace/"
description: "mtrace – interpret the malloc trace log"
---

<p>mtrace – interpret the malloc trace log</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mtrace</code></td> <td>[<i>option</i> ...] [<i>binary</i>] <i>mtracedata</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>mtrace</b> is a Perl script used to interpret and provide human readable output of the trace log contained in the file <i>mtracedata</i>, whose contents were produced by <b><a href="/docs/linux/man/3-mtrace/">mtrace</a></b>(3). If <i>binary</i> is provided, the output of <b>mtrace</b> also contains the source file name with line number information for problem locations (assuming that <i>binary</i> was compiled with debugging information).</p>
<p>For more information about the <b><a href="/docs/linux/man/3-mtrace/">mtrace</a></b>(3) function and <b>mtrace</b> script usage, see <b><a href="/docs/linux/man/3-mtrace/">mtrace</a></b>(3).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>BUGS</h2>
<p>For bug reporting instructions, please see: <a href="http://www.gnu.org/software/libc/bugs.html">http://www.gnu.org/software/libc/bugs.html</a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memusage/">memusage</a></b>(1), <b><a href="/docs/linux/man/3-mtrace/">mtrace</a></b>(3)</p>
