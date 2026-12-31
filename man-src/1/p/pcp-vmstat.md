---

title: "pcp-vmstat(1)"
name: "pcp-vmstat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-vmstat/"
description: "pcp-vmstat, pmstat – high-level system performance overview"
---

<p><b>pcp-vmstat</b>, <b>pmstat</b> - high-level system performance overview</p> <h2>SYNOPSIS</h2>
<p>pcp [pcp options] vmstat [interval [samples]]</p><p>pmstat [-gLlPVxz?] [-a archive] [-A align] [-D debug] [-h host] [-H file] [-n pmnsfile] [-O offset] [-p port] [-s samples] [-S starttime] [-t interval] [-T endtime] [-Z timezone]</p><p>pcp-vmstat ...</p><h2>DESCRIPTION</h2>
<p><b>pmstat</b> provides a one line summary of system performance every <i>interval</i> unit of time (the default is 5 seconds). <b>pmstat</b> is intended to monitor system performance at the highest level, after which other tools may be used to examine subsystems in which potential performance problems may be observed in greater detail.</p>
<p><b>pcp-vmstat</b> is a simple wrapper for use with the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, providing a more familiar command line format for some users. It also enables the extended reporting option by default, see the <i>-x</i> option below.</p>
<p>Multiple hosts may be monitored by supplying more than one host with multiple <b>-h</b> flags (for live monitoring) or by providing a name of the hostlist file, where each line contain one host name, with <b>-H,</b> or multiple <b>-a</b> flags (for retrospective monitoring from sets of archives).</p>
<p>By default, <b>pmstat</b> fetches metrics by connecting to the Performance Metrics Collector Daemon (PMCD) on the local host. If the <b>-L</b> option is specified, then <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) is bypassed, and metrics are fetched from PMDAs on the local host using the stand-alone <b>PM_CONTEXT_LOCAL</b> variant of <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3). When the <b>-h</b> option is specified, <b>pmstat</b> connects to the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>host</i> and fetches metrics from there. As mentioned above, multiple hosts may be monitored by supplying multiple <b>-h</b> flags.</p>
<p>Alternatively, if the <b>-a</b> option is used, the metrics are retrieved from the Performance Co-Pilot archive files identified by <i>archive</i>, which is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives. Multiple sets of archives may be replayed by supplying multiple <b>-a</b> flags. When the <b>-a</b> flag is used, the <b>-P</b> flag may also be used to pause the output after each interval.</p>
<p>Stand-alone mode can only connect to the local host, using a set of archives implies a host name, and nominating a host precludes using an archive, so the options <b>-L</b>, <b>-a</b> and <b>-h</b> are mutually exclusive.</p>
<p><b>pmstat</b> may relinquish its own timing control, and operate under the control of a <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1) process that uses a GUI dialog to provide timing control. In this case, either the <b>-g</b> option should be used to start <b>pmstat</b> as the sole client of a new <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1) instance, or <b>-p</b> should be used to attach <b>pmstat</b> to an existing <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1) instance via the IPC channel identified by the <i>port</i> argument.</p>
<p>The <b>-S</b>, <b>-T</b>, <b>-O</b> and <b>-A</b> options may be used to define a time window to restrict the samples retrieved, set an initial origin within the time window, or specify a ``natural'' alignment of the sample times; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of these options.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b> <i>archive</i>, <b>--archive</b>=<i>archive</i></dt> 
<dd>Performance metric values are retrieved from the set of Performance Co-Pilot (PCP) archive files identified by the <i>archive</i> argument, which is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives.</dd> 
<dt><b>-A</b> <i>align</i>, <b>--align</b>=<i>align</i></dt> 
<dd>Force the initial sample to be aligned on the boundary of a natural time unit <i>align</i>. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>align</i>.</dd> 
<dt><b>-g</b>, <b>--guimode</b></dt> 
<dd>Start <b>pmstat</b> as the client of a new <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1) server process for replay of archived performance data using the <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1) graphical user interface.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Fetch performance metrics from <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>host</i>, rather than from the default localhost.</dd> 
<dt><b>-H</b> <i>path</i>, <b>--hostsfile</b>=<i>path</i></dt> 
<dd>Specify the <i>path</i> to a file containing a set of hostnames where <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) is running , rather than using the default localhost.</dd> 
<dt><b>-K</b> <i>spec</i>, <b>--spec-local</b>=<i>spec</i></dt> 
<dd>When fetching metrics from a local context (see <b>-L</b>), the <b>-K</b> option may be used to control the DSO PMDAs that should be made accessible. The <i>spec</i> argument conforms to the syntax described in <b>pmSpecLocalPMDA</b>(3). More than one <b>-K</b> option may be used.</dd> 
<dt><b>-l</b>, <i>--suffix</i></dt> 
<dd>Prints the last 7 characters of a hostname in summaries involving more than one host (when more than one <b>-h</b> option has been specified on the command line).</dd> 
<dt><b>-L</b>, <b>--local-PMDA</b></dt> 
<dd>Use a local context to collect metrics from DSO PMDAs on the local host without PMCD. See also <b>-K</b>.</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Load an alternative Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) from the file <i>pmnsfile</i>.</dd> 
<dt><b>-O</b> <i>origin</i>, <b>--origin</b>=<i>origin</i></dt> 
<dd>When reporting archived metrics, start reporting at <i>origin</i> within the time window (see <b>-S</b> and <b>-T</b>). Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>origin</i>.</dd> 
<dt><b>-p</b> <i>port</i>, <b>--guiport</b>=<i>port</i></dt> 
<dd>Attach <b>pmstat</b> to an existing <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1) time control process instance via the IPC channel identified by the <i>port</i> argument. This option is normally only used by other tools, e.g. <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), when they launch <b>pmstat</b> with synchronized time control.</dd> 
<dt><b>-P</b>, <b>--pause</b></dt> 
<dd>Pause between updates for archive replay.</dd> 
<dt><b>-s</b> <i>samples</i>, <b>--samples</b>=<i>samples</i></dt> 
<dd>The <i>samples</i> option defines the number of samples to be retrieved and reported. If <i>samples</i> is 0 or <b>-s</b> is not specified, <b>pmstat</b> will sample and report continuously - this is the default behavior.</dd> 
<dt><b>-S</b> <i>starttime</i>, <b>--start</b>=<i>starttime</i></dt> 
<dd>When reporting archived metrics, the report will be restricted to those records logged at or after <i>starttime</i>. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>starttime</i>.</dd> 
<dt><b>-t</b> <i>interval</i>, <b>--interval</b>=<i>interval</i></dt> 
<dd>Set the reporting <i>interval</i> to something other than the default 5 seconds. The <i>interval</i> argument follows the syntax described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), and in the simplest form may be an unsigned integer (the implied units in this case are seconds).</dd> 
<dt><b>-T</b> <i>endtime</i>, <b>--finish</b>=<i>endtime</i></dt> 
<dd>When reporting archived metrics, the report will be restricted to those records logged before or at <i>endtime</i>.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b>, <i>--xcpu</i></dt> 
<dd>The extended CPU metrics option, causes three additional CPU metrics to be reported, namely wait for I/O (&quot;wa&quot;), virtualisation steal time (&quot;st&quot;), and virtual guest time (&quot;gu&quot;).</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Change the reporting timezone to the local timezone at the host that is the source of the performance metrics, as identified via either the <b>-h</b> or <b>-a</b> options.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>By default, <b>pmtime</b> reports the time of day according to the local timezone on the system where <b>pmstat</b> is run. The <b>-Z</b> option changes the timezone to <i>timezone</i> in the format of the environment variable TZ as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output from <b>pmstat</b> is directed to standard output, and the columns in the report are interpreted as follows:</p>
<dl> 
<dt><b>loadavg</b></dt> 
<dd>The <i>1 minute</i> load average.</dd> 
<dt><b>memory</b></dt> 
<dd>The <b>swpd</b> column indicates average swap space used during the interval, in Kbytes. The <b>free</b> column indicates average free memory during the interval, in Kbytes. The <b>buff</b> column indicates average buffer memory in use during the interval, in Kbytes. The <b>cache</b> column indicates average cached memory in use during the interval, in Kbytes.</dd>
</dl> <p>If the values become large, they are reported as Mbytes <b></b>(<b>m</b> suffix) or Gbytes <b></b>(<b>g</b> suffix).</p> <dl> 
<dt><b>swap</b></dt> 
<dd>The metrics in this area of the kernel instrumentation are of varying value. We try to report the average number of <b>pages</b> that are paged in (<b>pi</b>) and out (<b>po</b>) per second during the interval. If the corresponding page swapping metrics are unavailable, we report the average rate per second of swap <b>operations</b> in (<b>si</b>) and out (<b>so</b>) during the interval. It is normal for the ``in'' values to be non-zero, but the system is suffering memory stress if the ``out'' values are non-zero over an extended period.</dd>
</dl> <p>If the values become large, they are reported as thousands of operations per second <b></b>(<b>K</b> suffix) or millions of operations per second <b></b>(<b>M</b> suffix).</p> <dl> 
<dt><b>io</b></dt> 
<dd>The <b>bi</b> and <b>bo</b> columns indicate the average rate per second of block input and block output operations (respectfully) during the interval. Unless all file systems have a 1 Kbyte block size, these rates do not directly indicate Kbytes transferred.</dd>
</dl> <p>If the values become large, they are reported as thousands of operations per second <b></b>(<b>K</b> suffix) or millions of operations per second <b></b>(<b>M</b> suffix).</p> <dl> 
<dt><b>system</b></dt> 
<dd>Interrupt rate (<b>in</b>) and context switch rate (<b>cs</b>). Rates are expressed as average operations per second during the interval. Note that the interrupt rate is normally at least <i>HZ</i> (the clock interrupt rate, usually 100) interrupts per second.</dd>
</dl> <p>If the values become large, they are reported as thousands of operations per second <b></b>(<b>K</b> suffix) or millions of operations per second <b></b>(<b>M</b> suffix).</p> <dl> 
<dt><b>cpu</b></dt> 
<dd>Percentage of CPU time spent executing user and &quot;nice user&quot; code (<b>us</b>), system and interrupt processing code (<b>sy</b>), idle loop (<b>id</b>).</dd>
</dl>
<p>If any values for the associated performance metrics are unavailable, the value appears as ``?'' in the output.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/pmns/*</i></dt> 
<dd>default PMNS specification files</dd> 
<dt><i>$PCP_VAR_DIR/config/pmlogger/config.pmstat</i></dt> 
<dd><b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration for creating an archive suitable for replay with <b>pmstat</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmclient/">pmclient</a></b>(1), <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
