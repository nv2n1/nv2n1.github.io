---
title: "pcp-slabinfo(1)"
name: "pcp-slabinfo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-slabinfo/"
description: "pcp-slabinfo – Report statistics for kernel slab allocator"
---

<p><b>pcp-slabinfo</b> - Report statistics for kernel slab allocator</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] slabinfo [-a archive] [-s samples] [-Z timezone]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pcp-slabinfo</b> command is used for viewing different stats related to slab. It helps users analyze useful information related to the slab allocator. The information includes the total number of objects that are currently active, allocated objects, pages per slab, etc. By default, <b>pcp-slabinfo</b> reports live data for the local host.</p>
<p>The statistics shown are as follows:</p>
<table> <tr> <td><b>HEADER</b></td> <td><b>DESCRIPTION</b></td> </tr> <tr> <td></td> <td></td> </tr> <tr> <td>active_objs</td> <td>The number of objects that are currently active (i.e., in use)</td> </tr> <tr> <td>num_objs</td> <td>The total number of allocated objects (i.e. objects that are both in use and not in use).</td> </tr> <tr> <td>objsize</td> <td>The size of objects in this slab, in bytes.</td> </tr> <tr> <td>objperslab</td> <td>The number of objects stored in each slab.</td> </tr> <tr> <td>pagesperslab</td> <td>The number of pages allocated for each slab</td> </tr> <tr> <td>active_slabs</td> <td>The number of active slabs.</td> </tr> <tr> <td>num_slabs</td> <td>The total number of slabs.</td> </tr>
</table> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>file</i>, <b>--archive</b>=<i>file</i></dt> 
<dd>Fetch /proc/slabinfo for a specified archive <i>file</i></dd> 
<dt><b>-s</b> <i>count</i>, <b>--samples</b>=<i>count</i></dt> 
<dd>Get the slabinfo statistics for specified number of samples <i>count</i></dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Use the local timezone of the host that is the source of the performance metrics, as identified by either the <b>-h</b> or the <b>-a</b> options. The default is to use the timezone of the local host.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>Use <i>timezone</i> for the date and time. <i>Timezone</i> is in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>NOTES</h2>
<p><b>pcp-slabinfo</b> collects information from <i>/proc/slabinfo</i>.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3), <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
