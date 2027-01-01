---
title: "smem(8)"
name: "smem"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smem/"
description: "smem – Report memory usage with shared memory divided proportionally."
---

<p>smem – Report memory usage with shared memory divided proportionally.</p>
 <h2>SYNOPSIS</h2>
<pre><code>smem [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>smem</b> reports physical memory usage, taking shared memory pages into account. Unshared memory is reported as the USS (Unique Set Size). Shared memory is divided evenly among the processes sharing that memory. The unshared memory (USS) plus a process's proportion of shared memory is reported as the PSS (Proportional Set Size). The USS and PSS only include physical memory usage. They do not include memory that has been swapped out to disk.</p>
<p>Memory can be reported by process, by user, by mapping, or systemwide. Both text mode and graphical output are available.</p>
 <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help.  </dd>
</dl> <h3>SOURCE DATA</h3>
<p>By default, smem will pull most of the data it needs from the /proc filesystem of the system it is running on. The --source option lets you used a tarred set of /proc data saved earlier, possibly on a different machine. The --kernel and --realmem options let you specify a couple things that smem cannot discover on its own.</p>

<dl> 
<dt><b>-K </b><i>KERNEL</i><b>, --kernel=</b><i>KERNEL</i></dt> 
<dd>Path to an uncompressed kernel image. This lets smem include the size of the kernel's code and statically allocated data in the systemwide (-w) output. (To obtain an uncompressed image of a kernel on disk, you may need to build the kernel yourself, then locate file vmlinux in the source tree.)  </dd> 
<dt><b>-R </b><i>REALMEM</i><b>, --realmem=</b><i>REALMEM</i></dt> 
<dd>Amount of physical RAM. This lets smem detect the amount of memory used by firmware/hardware in the systemwide (-w) output. If provided, it will also be used as the total memory size to base percentages on. Example: --realmem=1024M  </dd> 
<dt><b>-S </b><i>SOURCE</i><b>, --source=</b><i>SOURCE</i></dt> 
<dd>/proc data source. This lets you specify an alternate source of the /proc data. For example, you can capture data from an embedded system using smemcap, and parse the data later on a different machine. If the --source option is not included, smem reports memory usage on the running system.  </dd>
</dl> <h3>REPORT BY</h3>
<p>If none of the following options are included, smem reports memory usage by process.</p>

<dl> 
<dt><b>-m, --mappings</b></dt> 
<dd>Report memory usage by mapping.  </dd> 
<dt><b>-u, --users</b></dt> 
<dd>Report memory usage by user.  </dd> 
<dt><b>-w, --system</b></dt> 
<dd>Report systemwide memory usage summary.  </dd>
</dl> <h3>FILTER BY</h3>
<p>If none of these options are included, memory usage is reported for all processes, users, or mappings. (Note: If you are running as a non-root user, and if you are not using the --source options, then you will only see data from processes whose /proc/ information you have access to.)</p>

<dl> 
<dt><b>-M </b><i>MAPFILTER</i><b>, --mapfilter=</b><i>MAPFILTER</i></dt> 
<dd>Mapping filter regular expression.  </dd> 
<dt><b>-P </b><i>PROCESSFILTER</i><b>, --processfilter=</b><i>PROCESSFILTER</i></dt> 
<dd>Process filter regular expression.  </dd> 
<dt><b>-U </b><i>USERFILTER</i><b>, --userfilter=</b><i>USERFILTER</i></dt> 
<dd>User filter regular expression.  </dd>
</dl> <h3>OUTPUT FORMATTING</h3>
<dl> 
<dt><b>-a, --autosize</b></dt> 
<dd>Size columns to fit terminal size.  </dd> 
<dt><b>-c </b><i>COLUMNS</i><b>, --columns=</b><i>COLUMNS</i></dt> 
<dd>Columns to show.  </dd> 
<dt><b>-H, --no-header</b></dt> 
<dd>Disable header line.  </dd> 
<dt><b>-k, --abbreviate</b></dt> 
<dd>Show unit suffixes.  </dd> 
<dt><b>-n, --numeric</b></dt> 
<dd>Show numeric user IDs instead of usernames.  </dd> 
<dt><b>-p, --percent</b></dt> 
<dd>Show percentages.  </dd> 
<dt><b>-r, --reverse</b></dt> 
<dd>Reverse sort.  </dd> 
<dt><b>-s </b><i>SORT</i><b>, --sort=</b><i>SORT</i></dt> 
<dd>Field to sort on.  </dd> 
<dt><b>-t, --totals</b></dt> 
<dd>Show totals.  </dd>
</dl> <h3>OUTPUT TYPE</h3>
<p>These options specify graphical output styles.</p>

<dl> 
<dt><b>--bar=</b><i>BAR</i></dt> 
<dd>Show bar graph.  </dd> 
<dt><b>--pie=</b><i>PIE</i></dt> 
<dd>Show pie graph.  </dd>
</dl> <h2>REQUIREMENTS</h2>
<p><b>smem</b> requires:</p>

<ul> <li>Linux kernel providing 'Pss' metric in /proc/&lt;pid&gt;/smaps (generally 2.6.27 or newer).</li> <li>Python 2.x (at least 2.4 or so).</li> <li>The matplotlib library (only if you want to generate graphical charts).  </li>
</ul> <h2>EMBEDDED USAGE</h2>
<p>To capture memory statistics on resource-constrained systems, the the <b>smemcap</b> package includes a utility named <b>smemcap</b>. <b>smemcap</b> captures all /proc entries required by <b>smem</b> and outputs them as an uncompressed .tar file to STDOUT. <b>smem</b> can analyze the output using the <b>--source</b> option. <b>smemcap</b> is small and does not require Python.</p>
<p>To use <b>smemcap</b>:</p>
<dl> 
<dt>1.</dt> 
<dd>Install package smemcap on target system.</dd> 
<dt>2.</dt> 
<dd>Run <b>smemcap</b> on the target system and save the output: <br/> smemcap &gt; memorycapture.tar</dd> 
<dt>3.</dt> 
<dd>Copy the output to another machine and run smem on it: <br/> smem -S memorycapture.tar  </dd>
</dl> <h2>FILES</h2>
<p><i>/proc/$pid/cmdline</i></p>
<p><i>/proc/$pid/smaps</i></p>
<p><i>/proc/$pid/stat</i></p>
<p><i>/proc/meminfo</i></p>
<p><i>/proc/version</i></p>
 <h2>RESOURCES</h2>
<p>Main Web Site: http://www.selenic.com/smem</p>
<p>Source code repository: http://selenic.com/repo/smem</p>
<p>Mailing list: http://selenic.com/mailman/listinfo/smem</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-free/">free</a></b>(1), <b><a href="/docs/linux/man/1-pmap/">pmap</a></b>(1), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/8-vmstat/">vmstat</a></b>(8)</p>
 <h2>COPYING</h2>
<p>Copyright (C) 2008-2009 Matt Mackall. Free use of this software is granted under the terms of the GNU General Public License version 2 or later.</p>
 <h2>AUTHOR</h2>
<p><b>smem</b> was written by Matt Mackall.</p>
