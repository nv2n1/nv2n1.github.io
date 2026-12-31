---

title: "pmdalogger(1)"
name: "pmdalogger"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdalogger/"
description: "pmdalogger – log file performance metrics domain agent (PMDA)"
---

<p><b>pmdalogger</b> - log file performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/logger/pmdalogger [-D debug] [-d domain] [-l logfile] [-m memory] [-s interval] [-U username] [configfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdalogger</b> is a configurable log file monitoring Performance Metrics Domain Agent (PMDA). It can be seen as analogous to the <b>-f</b> option to <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1) and converts each new log line into a performance event. It was the first PMDA to make extensive use of event metrics, which can be consumed by client tools like <b><a href="/docs/linux/man/1-pmevent/">pmevent</a></b>(1).</p>
<p>The <b>logger</b> PMDA exports both event-style metrics reflecting timestamped event records for text logged to a file (or set of files or output from a process), as well as the more orthodox sample-style metrics such as event counts and throughput size values.</p>
<p>The PMDA is configured via a <i>configfile</i> which contains one line for each source of events (file or process). This file is setup by the Install script described in the later section on ``INSTALLATION'' of the PMDA.</p>
<p>A brief description of the <b>pmdalogger</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>logger.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdalogger</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-m</b></dt> 
<dd>Limit the physical memory used by the PMDA to buffer event records to <i>maxsize</i> bytes. As log events arrive at the PMDA, they must be buffered until individual client tools request the next batch since their previous batch of events. The default maximum is 2 megabytes.</dd> 
<dt><b>-s</b></dt> 
<dd>Sets the polling interval for detecting newly arrived log lines. Mirrors the same option from the <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1) command.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the logger performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/logger
# ./Install
</pre>
<p>This is an interactive installation process which prompts for each log file path to be monitored (or command to be run), a metric instance name to identify it, and whether access should be restricted (refer to the <b>-x</b> option to <b><a href="/docs/linux/man/1-pmevent/">pmevent</a></b>(1) for further details).</p>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/logger
# ./Remove
</pre>
<p><b>pmdalogger</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdalogger</b></dd> 
<dt><b>$PCP_PMDAS_DIR/logger/logger.conf</b></dt> 
<dd>default configuration file for the logger metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/logger/help</b></dt> 
<dd>default help text file for the logger metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/logger/Install</b></dt> 
<dd>installation script for the <b>pmdalogger</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/logger/Remove</b></dt> 
<dd>undo installation script for the <b>pmdalogger</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/logger.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdalogger</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdalogger</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td><i>configfile</i> processing and PMNS setup</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>loading event data from the log files</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>interaction with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmevent/">pmevent</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
