---
title: "mpvis(1)"
name: "mpvis"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpvis/"
description: "mpvis – visualize cpu utilization/performance"
---

<p><b>mpvis</b> - visualize cpu utilization/performance</p> <h2>SYNOPSIS</h2>
<pre><code>mpvis [-biV] [-r rowlength] [-R rowlength] [pmview options] [cpuid ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mpvis</b> displays a three dimensional bar chart of CPU utilization. The display is updated with new values retrieved from the target <i>host</i> or <i>archive</i> every <i>interval</i> seconds (default is 2 seconds).</p>
<p>The height of the bars is proportional to the CPU utilization in each of the modes <b>idle</b> (with no I/O pending), <b>wait</b> (idle, but waiting for I/O - only visible in IRIX), <b>intr</b> (interrupt processing - only visible in IRIX), <b>nice</b> (nice state - only visible in Linux), <b>sys</b> (in the kernel) and <b>user</b>.</p>
<p>The number of CPUs per row in the scene is governed by the default maximum row length, and the options <b>-b</b>, <b>-r</b> and <b>-R</b>. If none of these flags are specified, <b>mpvis</b> uses the default maximum row length to calculate the actual number of rows and columns in the view, according to:</p>

<pre>	nrows = (ncpus + maxrowlen - 1) / maxrowlen
	ncols = (ncpus + nrows - 1) / nrows.</pre>
<p>The <b>-r</b> option uses the above algorithm, but allows the user to override the maximum row length.</p>
<p>The CPUs are sorted in ascending order. They are displayed from left to right, and front to back (in the case where there is more than one row of CPUs).</p>
<p>The user can specify a list of CPUs as <i>cpuid</i> arguments using the naming scheme reported by</p>
<p>$ pminfo -f kernel.percpu.cpu.user</p>
<p>i.e. <b>cpu</b><i>N</i> or <b>cpu</b><i>A</i><b>:</b><i>B</i> depending on the operating system version and platform. Alternatively, if the <i>cpuid</i> argument contains one of the characters <b>^</b> or <b>.</b> or <b>[</b> then <i>cpuid</i> will be treated as a regular expression in the style of <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) and the matching set of CPU names will be used instead of <i>cpuid</i>.</p>
<p>If one or more <i>cpuid</i> arguments is specified, then only the CPUs in this list are displayed in the view. The list of CPUs is sorted into ascending CPU number and they are displayed from left to right, and front to back (in the case where there is more than one row of CPUs).</p>
<p><b>mpvis</b> generates a <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) configuration file, and passes most command line options to <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1). Therefore, the command line options <b>-A</b>, <b>-a</b>, <b>-C</b>, <b>-h</b>, <b>-n</b>, <b>-O</b>, <b>-p</b>, <b>-S</b>, <b>-t</b>, <b>-T</b>, <b>-Z</b> and <b>-z</b>, and the user interface are described in the <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) man page.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>The <b>mpvis</b> specific options are:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Use a ratio for row:column of 1:8. This option is best for large numbers of CPUs. If the row length is not a factor of the number of CPUs, then the last row will be shorter than all other rows. This option ignores the maximum row length.</dd> 
<dt><b>-i</b></dt> 
<dd>Label each CPU column with the CPU number.</dd> 
<dt><b>-r</b></dt> 
<dd>Split the view into a number of rows, where each row has a maximum length of <i>n</i> CPUs. This is a soft limit. The actual row length is calculated by an algorithm (see above) which prduces a balanced view with no more than <i>n</i> CPUs per row.</dd> 
<dt><b>-R</b></dt> 
<dd>Split the view into a number of rows, where each row has a length of <i>n</i> CPUs. This is a hard limit. If the row length is not a factor of the number of CPUs, then the last row will be shorter than all other rows.</dd> 
<dt><b>-V</b></dt> 
<dd>Verbose mode - output the generated <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) configuration file.</dd>
</dl> <h2>LAUNCH</h2>
<p>The behavior of <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) when launched from <b>mpvis</b> is dependent on the number of CPUs in each row. If there are more than 6 CPUs in a row then each chart will contain a separate metric, otherwise each chart will contain a separate CPU instance.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_VAR_DIR/config/pmlogger/config.mpvis</b></dt> 
<dd>A <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration file for <b>mpvis</b> metrics.</dd> 
<dt><b>$PCP_SHARE_DIR/lib/pmview-args</b></dt> 
<dd>Shell procedures for parsing <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) command line options.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b>pcp.conf</b>(4).</p> <h2>SEE ALSO</h2>
<p><b>dkvis</b>(1), <b>nfsvis</b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1).</p>
<p>The <b>CPU</b> view for <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1).</p>
