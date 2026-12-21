---

title: "slabtop(1)"
name: "slabtop"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slabtop/"
description: "slabtop – display kernel slab cache information in real time"
---

<p>slabtop – display kernel slab cache information in real time</p> <h2>SYNOPSIS</h2>
<pre><code>slabtop [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>slabtop</b> displays detailed kernel slab cache information in real time. It displays a listing of the top caches sorted by one of the listed sort criteria. It also displays a statistics header filled with slab layer information.</p> <h2>OPTIONS</h2>
<p>Normal invocation of <b>slabtop</b> does not require any options. The behavior, however, can be fine-tuned by specifying one or more of the following flags:</p>
<dl> 
<dt><b>-d</b>, <b>--delay</b>=<i>N</i></dt> 
<dd>Refresh the display every <i>n</i> in seconds. By default, <b>slabtop</b> refreshes the display every three seconds. To exit the program, hit <b>q</b>. This cannot be combined with the <b>-o</b> option.</dd> 
<dt><b>-s</b>, <b>--sort</b>=<i>S</i></dt> 
<dd>Sort by <i>S</i>, where <i>S</i> is one of the sort criteria.</dd> 
<dt><b>-o</b>, <b>--once</b></dt> 
<dd>Display the output once and then exit.</dd> 
<dt><b>--human</b></dt> 
<dd>Show slab sizes automatically scaled to shortest three digit unit and display the units of print out. Following units are used.  <pre>  B = bytes
  Ki = kibibyte
  Mi = mebibyte
  Gi = gibibyte
  Ti = tebibyte
  Pi = pebibyte</pre>  </dd> 
<dt>If this flag is not used, the slab sizes will be shown in KiB.</dt> 
 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd>
</dl> <h2>SORT CRITERIA</h2>
<p>The following are valid sort criteria used to sort the individual slab caches and thereby determine what are the &quot;top&quot; slab caches to display. The default sort criteria is to sort by the number of objects (&quot;o&quot;).</p>
<p>The sort criteria can also be changed while <b>slabtop</b> is running by pressing the associated character.</p>
<table> <tr> <td><b>character</b></td> <td>description</td> <td>header</td> </tr> <tr> <td>a</td> <td>number of active objects</td> <td>ACTIVE</td> </tr> <tr> <td>b</td> <td>objects per slab</td> <td>OBJ/SLAB</td> </tr> <tr> <td>c</td> <td>cache size</td> <td>CACHE SIZE</td> </tr> <tr> <td>l</td> <td>number of slabs</td> <td>SLABS</td> </tr> <tr> <td>v</td> <td>number of active slabs</td> <td>N/A</td> </tr> <tr> <td>n</td> <td>name</td> <td>NAME</td> </tr> <tr> <td>o</td> <td>number of objects</td> <td>OBJS</td> </tr> <tr> <td>p</td> <td>pages per slab</td> <td>N/A</td> </tr> <tr> <td>s</td> <td>object size</td> <td>OBJ SIZE</td> </tr> <tr> <td>u</td> <td>cache utilization</td> <td>USE</td> </tr>
</table> <h2>COMMANDS</h2>
<p><b>slabtop</b> accepts keyboard commands from the user during use. The following are supported. In the case of letters, both cases are accepted.</p>
<p>Each of the valid sort characters are also accepted, to change the sort routine. See the section <b>SORT CRITERIA</b>.</p>
<dl> 
<dt><b>&lt;SPACEBAR&gt;</b></dt> 
<dd>Refresh the screen.</dd> 
<dt><b>Q</b></dt> 
<dd>Quit the program.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/proc/slabinfo</i></dt> 
<dd>slab information</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-free/">free</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/8-vmstat/">vmstat</a></b>(8)</p> <h2>NOTES</h2>
<p>Currently, <b>slabtop</b> requires a 2.4 or later kernel (specifically, a version 1.1 or later <i>/proc/slabinfo</i>). Kernel 2.2 should be supported in the future.</p>
<p>The <b>slabtop</b> statistic header is tracking how many bytes of slabs are being used and is not a measure of physical memory. The 'Slab' field in the <i>/proc/meminfo</i> file is tracking information about used slab physical memory.</p>
<p>The <b>CACHE SIZE</b> column is not accurate, it's the upper limit of memory used by specific slab. When system using slub (most common case) is under high memory pressure, there are slab order fallbacks, which means &quot;pages per slab&quot; is not constant and may decrease.</p> <h2>AUTHORS</h2>
<p>Written by Chris Rivera and Robert Love.</p>
<p><b>slabtop</b> was inspired by Martin Bligh's perl script, <b>vmtop</b>.</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>
