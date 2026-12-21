---

title: "free(1)"
name: "free"
section: "1"
letter: "f"
url: "/docs/linux/man/1-free/"
description: "free – Display amount of free and used memory in the system"
---

<p>free – Display amount of free and used memory in the system</p> <h2>SYNOPSIS</h2>
<pre><code>free [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>free</b> displays the total amount of free and used physical and swap memory in the system, as well as the buffers and caches used by the kernel. The information is gathered by parsing /proc/meminfo. The displayed columns are:</p>
<dl> 
<dt><b>total</b></dt> 
<dd>Total usable memory (MemTotal and SwapTotal in /proc/meminfo). This includes the physical and swap memory minus a few reserved bits and kernel binary code.</dd> 
<dt><b>used</b></dt> 
<dd>Used or unavailable memory (calculated as <b>total</b> - <b>available</b>)</dd> 
<dt><b>free</b></dt> 
<dd>Unused memory (MemFree and SwapFree in /proc/meminfo)</dd> 
<dt><b>shared</b></dt> 
<dd>Memory used (mostly) by tmpfs (Shmem in /proc/meminfo)</dd> 
<dt><b>buffers</b></dt> 
<dd>Memory used by kernel buffers (Buffers in /proc/meminfo)</dd> 
<dt><b>cache</b></dt> 
<dd>Memory used by the page cache and slabs (Cached and SReclaimable in /proc/meminfo)</dd> 
<dt><b>buff/cache</b></dt> 
<dd>Sum of <b>buffers</b> and <b>cache</b></dd> 
<dt><b>available</b></dt> 
<dd>Estimation of how much memory is available for starting new applications, without swapping. Unlike the data provided by the <b>cache</b> or <b>free</b> fields, this field takes into account page cache and also that not all reclaimable memory slabs will be reclaimed due to items being in use (MemAvailable in /proc/meminfo, available on kernels 3.14, emulated on kernels 2.6.27+, otherwise the same as <b>free</b>)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--bytes</b></dt> 
<dd>Display the amount of memory in bytes.</dd> 
<dt><b>-k</b>, <b>--kibi</b></dt> 
<dd>Display the amount of memory in kibibytes. This is the default.</dd> 
<dt><b>-m</b>, <b>--mebi</b></dt> 
<dd>Display the amount of memory in mebibytes.</dd> 
<dt><b>-g</b>, <b>--gibi</b></dt> 
<dd>Display the amount of memory in gibibytes.</dd> 
<dt><b>--tebi</b></dt> 
<dd>Display the amount of memory in tebibytes.</dd> 
<dt><b>--pebi</b></dt> 
<dd>Display the amount of memory in pebibytes.</dd> 
<dt><b>--kilo</b></dt> 
<dd>Display the amount of memory in kilobytes. Implies --si.</dd> 
<dt><b>--mega</b></dt> 
<dd>Display the amount of memory in megabytes. Implies --si.</dd> 
<dt><b>--giga</b></dt> 
<dd>Display the amount of memory in gigabytes. Implies --si.</dd> 
<dt><b>--tera</b></dt> 
<dd>Display the amount of memory in terabytes. Implies --si.</dd> 
<dt><b>--peta</b></dt> 
<dd>Display the amount of memory in petabytes. Implies --si.</dd> 
<dt><b>-h</b>, <b>--human</b></dt> 
<dd>Show all output fields automatically scaled to shortest three digit unit and display the units of print out. Following units are used.  <pre>  B = bytes
  Ki = kibibyte
  Mi = mebibyte
  Gi = gibibyte
  Ti = tebibyte
  Pi = pebibyte</pre> <p>If unit is missing, and you have exbibyte of RAM or swap, the number is in tebibytes and columns might not be aligned with header.</p> </dd> 
<dt><b>-w</b>, <b>--wide</b></dt> 
<dd>Switch to the wide mode. The wide mode produces lines longer than 80 characters. In this mode <b>buffers</b> and <b>cache</b> are reported in two separate columns.</dd> 
<dt><b>-c</b>, <b>--count</b> <i>count</i></dt> 
<dd>Display the result <i>count</i> times. Requires the <b>-s</b> option.</dd> 
<dt><b>-l</b>, <b>--lohi</b></dt> 
<dd>Show detailed low and high memory statistics.</dd> 
<dt><b>-L</b>, <b>--line</b></dt> 
<dd>Show output on a single line, often used with the <b>-s</b> option to show memory statistics repeatedly.</dd> 
<dt><b>-s</b>, <b>--seconds</b> <i>delay</i></dt> 
<dd>Continuously display the result <i>delay</i> seconds apart. You may actually specify any floating point number for <i>delay</i> using either . or , for decimal point. <b><a href="/docs/linux/man/3-usleep/">usleep</a></b>(3) is used for microsecond resolution delay times.</dd> 
<dt><b>--si</b></dt> 
<dd>Use kilo, mega, giga etc (power of 1000) instead of kibi, mebi, gibi (power of 1024).</dd> 
<dt><b>-t</b>, <b>--total</b></dt> 
<dd>Display a line showing the column totals.</dd> 
<dt><b>-v</b>, <b>--committed</b></dt> 
<dd>Display a line showing the memory commit limit and amount of committed/uncommitted memory. The <b>total</b> column on this line will display the memory commit limit. This line is relevant if memory overcommit is disabled. On systems with memory overcommit enabled, the <b>free</b> value can temporarily appear negative. This is not a bug, but an effect of overcommit, as the system has promised more memory than the total of its virtual address space. The negative value indicates the magnitude of the system's memory over-allocation.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/proc/meminfo</dt> 
<dd>memory information</dd>
</dl> <h2>BUGS</h2>
<p>The value for the <b>shared</b> column is not available from kernels before 2.6.32 and is displayed as zero.</p>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-slabtop/">slabtop</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/8-vmstat/">vmstat</a></b>(8).</p>
