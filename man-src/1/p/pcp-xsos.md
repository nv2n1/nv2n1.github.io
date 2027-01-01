---
title: "pcp-xsos(1)"
name: "pcp-xsos"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-xsos/"
description: "pcp-xsos – high-level summary reports for a system"
---

<p><b>pcp-xsos</b> - high-level summary reports for a system</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] xsos [--all] [-dmnNopx] [-u units]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-xsos</b> gives a summary report of a system using either a PCP archive or live metric values from that system.</p>
<p>It is designed to be fast and performs a single-sample only, similar to tools like <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1). Thus, level of detail in reporting is traded off in favour of execution speed. <b>pcp-xsos</b> is designed as an initial performance triage tool that quickly informs an operator as to avenues of investigation that may prove more fruitful. At this time the focus is entirely on operating system metrics, however this is not a requirement and in time it may be extended to report on any performance domain with associated PCP metrics.</p>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-a</b>/<b>--archive</b>, <b>-O</b>/<b>--origin</b> <b>pcp</b> <i>options</i> become indirectly available, see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for their descriptions.</p>
<p>The default report with no command line options presented is the operating system overview.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>--all</b></dt> 
<dd>iteratively report each subsection, one after the other.</dd> 
<dt><b>-o</b>, <b>--os</b></dt> 
<dd>display the default report with high level kernel information, including version, uptime, number of users, process states and aggregated processor utilisation.</dd> 
<dt><b>-d</b>, <b>--disks</b></dt> 
<dd>Report storage information from the archive or live host, including the total capacity for each block device as well as available filesystem space for each mounted filesystem.</dd> 
<dt><b>-m</b>, <b>--memory</b></dt> 
<dd>Detailed memory report, including percentage of total memory used for various operating system functions, swap use, and optionally hugepages and virtual machine balloon information.</dd> 
<dt><b>-n</b>, <b>--netdev</b></dt> 
<dd>Statistics for each configured network interface, including packet and byte transfer rates (since boot), errors, drops, and so on. Additionally, socket statistics are also reported with this command line option, for raw, UDP and TCP (IPv4 and IPv6).</dd> 
<dt><b>-N</b>, <b>--netstats</b></dt> 
<dd>Report aggregate network statistics such as various ICMP and TCP error and timeout counters.</dd> 
<dt><b>-p</b>, <b>--ps</b></dt> 
<dd>Inspect running processes in a style similar to <b>ps</b>. These are grouped and filtered to show the most important processes in terms of resource use (CPU, memory) as well as processes in zombie or blocked states.</dd> 
<dt><b>-u</b> <i>unit</i>, <b>--units</b>=<i>unit</i></dt> 
<dd>Change the byte display for various reports. Valid values for <i>unit</i> are &quot;b&quot; (bytes), &quot;k&quot; (kibibytes), &quot;m&quot; (mibibytes), &quot;g&quot; (gibibytes) or &quot;t&quot; (tebibytes).</dd> 
<dt><b>-x</b>, <b>--nocolor</b></dt> 
<dd>Display reports without using colors to highlight various aspects of each subsystem.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>NOTES</h2>
<p><b>pcp-xsos</b> is inspired by the <b>xsos</b> utility, aims to be command line compatible with it where possible and also provide a consistent output style.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3) which provides <b><a href="/docs/linux/man/1-pmgetopt/">pmgetopt</a></b>(1) functionality used by <b>pcp-xsos</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-pmgetopt/">pmgetopt</a></b>(1), <b>pmGetOptions</b>(3) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
