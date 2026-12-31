---

title: "pcp-free(1)"
name: "pcp-free"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-free/"
description: "pcp-free – report on free and used memory in the system"
---

<p><b>pcp-free</b> - report on free and used memory in the system</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] free [-bkmgroltVw?] [-c count] [-s interval]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-free</b> gives a summary display of the total amount of free and used physical memory and swap in the system, as well as the caches used by the kernel.</p>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-a</b>/<b>--archive</b>, <b>-O</b>/<b>--origin</b>, <b>-s</b>/<b>--samples</b>, <b>-t</b>/<b>--interval</b>, <b>-Z</b>/<b>--timezone</b> and several other <b>pcp</b> <i>options</i> become indirectly available, see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for their descriptions.</p>
<p>The displayed columns are:</p>
<dl> 
<dt><b>total</b></dt> 
<dd>Total installed memory (MemTotal and SwapTotal in /proc/meminfo)</dd> 
<dt><b>used</b></dt> 
<dd>Used memory (calculated as <b>total</b> - <b>free</b> - <b>buffers</b> - <b>cache</b>)</dd> 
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
<dd>Estimation of how much memory is available for starting new applications, without swapping. Unlike the data provided by the <b>cache</b> or <b>free</b> fields, this field takes into account page cache and also that not all reclaimable memory slabs will be reclaimed due to items being in use (MemAvailable in /proc/meminfo).</dd>
</dl> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-b</b>, <b>--bytes</b></dt> 
<dd>Display the amount of memory in bytes.</dd> 
<dt><b>-c</b> <i>count</i>, <b>--samples</b>=<i>count</i>, <b>--count</b>=<i>count</i></dt> 
<dd>Terminate the display after <i>count</i> iterations. See also <b>-s</b>.</dd> 
<dt><b>-g</b>, <b>--gigabytes</b></dt> 
<dd>Display the amount of memory in gigabytes.</dd> 
<dt><b>-k</b>, <b>--kilobytes</b></dt> 
<dd>Display the amount of memory in kilobytes. This is the default.</dd> 
<dt><b>-l</b>, <b>--lohi</b></dt> 
<dd>Display detailed low and high memory statistics.</dd> 
<dt><b>-m</b>, <b>--megabytes</b></dt> 
<dd>Display the amount of memory in megabytes.</dd> 
<dt><b>-o</b></dt> 
<dd>Disable the display of a &quot;buffer adjusted&quot; line. If the <b>-o</b> option is not specified, <b>free</b> subtracts buffer memory from the used memory and adds it to the free memory reported.</dd> 
<dt><b>-r</b>, <b>--terabytes</b></dt> 
<dd>Display the amount of memory in terabytes.</dd> 
<dt><b>-s</b> <i>delay</i>, <b>--interval</b>=<i>delay</i>, <b>--seconds</b>=<i>delay</i></dt> 
<dd>Activate continuous polling <i>delay</i> seconds apart. You may specify any floating point number for <i>delay</i>, or indeed any valid <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3) specification, which includes microsecond resolution delay times. This can be used in conjunction with the <b>-c</b> option.</dd> 
<dt><b>-t</b>, <b>--total</b></dt> 
<dd>Display a line containing the totals.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-w</b>, <b>--wide</b></dt> 
<dd>Switch to the wide mode. The wide mode produces lines longer than 80 characters. In this mode <b>buffers</b> and <b>cache</b> are reported in two separate columns.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>NOTES</h2>
<p><b>pcp-free</b> is inspired by the <b><a href="/docs/linux/man/1-free/">free</a></b>(1) command and aims to be command line and output compatible with it.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-free/">free</a></b>(1), <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
