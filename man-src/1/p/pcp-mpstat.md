---
title: "pcp-mpstat(1)"
name: "pcp-mpstat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-mpstat/"
description: "pcp-mpstat – Report CPU and interrupt related statistics."
---

<p><b>pcp-mpstat</b> - Report CPU and interrupt related statistics.</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] mpstat [ -A ] [ -u ] [ -V ] [ -I { SUM | CPU | SCPU | ALL } ] [ -P { cpu1,cpu2 [,...] | ON | ALL } ] [ -t interval ] [ -s count ] [ -a archive ] [ -? ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-mpstat</b> command writes to standard output activities for each available processor, processor 0 being the first one. If no activity/option has been selected, then the default report is the CPU utilization (<b>-u</b>) report.</p>
<p>The <i>interval</i> parameter specifies the amount of time in seconds between each report. The default is one second. The value of <i>count</i> parameter determines the number of samples to be displayed. The default is continuous.</p> <h2>OPTIONS</h2>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-a</b>/<b>--archive</b>, <b>-O</b>/<b>--origin</b>, <b>-s</b>/<b>--samples</b>, <b>-t</b>/<b>--interval</b>, <b>-Z</b>/<b>--timezone</b> and several other <i>pcp options</i> become indirectly available; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of these options.</p>
<p>The additional command line options available for <b>pcp-mpstat</b> are:</p>
<dl> 
<dt>-A</dt> 
<dd>This option is equivalent to specifying <b>-u -I ALL -P ALL</b></dd> 
<dt>-I { SUM | CPU | SCPU | ALL }</dt> 
<dd>Report interrupts statistics. <br/> With the <b>SUM</b> keyword, the <b>pcp-mpstat</b> command reports the total number of interrupts per processor. The following values are displayed:</dd>
</dl>
<p><b>CPU</b></p> <p>Processor number. The keyword <i>all</i> indicates that statistics are calculated as averages among all processors.</p>
<p><b>intr/s</b></p>
<p>Show the total number of interrupts received per second by the CPU or CPUs.</p>
<p>With the <b>CPU</b> keyword, the number of each individual interrupt received per second by the CPU or CPUs is displayed. Interrupts are those under the kernel.percpu.interrupts metric tree. <br/> Numeric instance names (for example IRQ numbers) are listed before non-numeric labels so the output remains stable as new named handlers are added. <br/> If the current source (host or archive) does not export per-CPU interrupt metrics, the report prints <b>No per-CPU interrupt metrics available for this context.</b> and skips the table.</p>
<p>With the <b>SCPU</b> keyword, the number of each individual software interrupt received per second by the CPU or CPUs is displayed. Software interrupts are those under the kernel.percpu.softirqs tree. <br/> The output follows the canonical softirq ordering of <b>HI</b>, <b>TIMER</b>, <b>NET_TX</b>, <b>NET_RX</b>, <b>BLOCK</b>, <b>IRQ_POLL</b>, <b>TASKLET</b>, <b>SCHED</b>, <b>HRTIMER</b> and <b>RCU</b> before any remaining softirq labels, ensuring consistent column placement across samples. <br/> When per-CPU softirq metrics are not present in the current context, the report emits <b>No per-CPU softirq metrics available for this context.</b> instead of the table.</p>
<p>The <b>ALL</b> keyword is equivalent to specifying all the keywords above and therefore all the interrupts statistics are displayed.</p> 
<dl> 
<dt>-P { cpu1,cpu2[,...] | ON | ALL }</dt> 
<dd>Indicate the processor number for which statistics are to be reported. <i>cpu1 and cpu2</i> are the processor numbers. A list of required processor numbers can be provided. Note that processor 0 is the first processor. <p>The <b>ON</b> keyword indicates that statistics are to be reported for every online processor, whereas the <b>ALL</b> keyword indicates that statistics are to be reported for all processors.</p> </dd> 
<dt>-u</dt> 
<dd>Report CPU utilization. The following values are displayed: <p><b>CPU</b></p> </dd>
</dl> <p>Processor number. The keyword <i>ALL</i> indicates that statistics are calculated as averages among all processors.</p>
<p><b>%usr</b></p>
<p>Show the percentage of CPU utilization that occurred while executing at the user level (application).</p>
<p><b>%nice</b></p>
<p>Show the percentage of CPU utilization that occurred while executing at the user level with nice priority.</p>
<p><b>%sys</b></p>
<p>Show the percentage of CPU utilization that occurred while executing at the system level (kernel). Note that this does not include time spent servicing hardware and software interrupts.</p>
<p><b>%iowait</b></p>
<p>Show the percentage of time that the CPU or CPUs were idle during which the system had an outstanding disk I/O request.</p>
<p><b>%irq</b></p>
<p>Show the percentage of time spent by the CPU or CPUs to service hardware interrupts.</p>
<p><b>%soft</b></p>
<p>Show the percentage of time spent by the CPU or CPUs to service software interrupts.</p>
<p><b>%steal</b></p>
<p>Show the percentage of time spent in involuntary wait by the virtual CPU or CPUs while the hypervisor was servicing another virtual processor.</p>
<p><b>%guest</b></p>
<p>Show the percentage of time spent by the CPU or CPUs to run a virtual processor.</p>
<p><b>%gnice</b></p>
<p>Show the percentage of time spent by the CPU or CPUs to run a niced guest.</p>
<p><b>%idle</b></p>
<p>Show the percentage of time that the CPU or CPUs were idle and the system did not have an outstanding disk I/O request.</p>
<p>Note: On SMP machines a processor that does not have any activity at all is a disabled (offline) processor.</p> 
<dl> 
<dt>-s  N , --samples = N</dt> 
<dd>Set the number of samples to be displayed. Since the first sample is used for the rate conversion of some of the metrics, the total number of samples reported are one less that N. Default is continuous.  </dd> 
<dt>-t DELTA , --interval = DELTA</dt> 
<dd>Set the interval between two samples. The default is one second.  </dd> 
<dt>-a FILE , --archive = FILE </dt> 
<dd>Causes <b>pcp-mpstat</b> to use the specified archive than connecting to PMCD. The argument to <b>-a</b> is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives.  </dd> 
<dt>-V , --version</dt> 
<dd>Print version number then exit.  </dd> 
<dt>-? , --help</dt> 
<dd>Print usage message then exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>pcp-mpstat -t 2 -s 5</b></p>
<p>Display four reports of global statistics among all processors at two second intervals.</p>
<p><b>pcp mpstat -P ALL -t 2 -s 5</b></p>
<p>Display four reports of statistics for all processors at two second intervals.</p> <h2>NOTES</h2>
<p><b>pcp-mpstat</b> is inspired by the <b><a href="/docs/linux/man/1-mpstat/">mpstat</a></b>(1) command and aims to be command line and output compatible with it.</p> <h2>ENVIRONMENT</h2>
<p><b>TZ</b> and <b>LC_TIME</b> environment variables can be used to override the default date display format for <b>pcp-mpstat</b>.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-mpstat/">mpstat</a>(1),</b> <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3), <b><a href="/docs/linux/man/3-pmtraversepmns/">pmTraversePMNS</a></b>(3) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
