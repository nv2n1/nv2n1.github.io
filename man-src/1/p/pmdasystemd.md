---

title: "pmdasystemd(1)"
name: "pmdasystemd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdasystemd/"
description: "pmdasystemd – systemd performance metrics domain agent (PMDA)"
---

<p><b>pmdasystemd</b> - systemd performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/systemd/pmdasystemd [-f] [-D debug] [-d domain] [-l logfile] [-m memory] [-s interval] [-U username]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdasystemd</b> is a systemd log file monitoring Performance Metrics Domain Agent (PMDA). It can be seen as analogous to the <b>-f</b> option to <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and converts each new log line into a performance event, suitable for consumption by <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) client tools like <b><a href="/docs/linux/man/1-pmevent/">pmevent</a></b>(1).</p>
<p>The <b>systemd</b> PMDA exports both event-style metrics reflecting timestamped event records for messages logged to the system logs, as well as the more orthodox sample-style metrics such as message counts and throughput size values.</p>
<p>A brief description of the <b>pmdasystemd</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-f</b></dt> 
<dd>Disables per-uid/gid record filtering. By default the user and group credentials will be used to filter log records returned to the client tool, preventing information exposure to arbitrary users. This option disables that, so use only with extreme caution.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>systemd.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdasystemd</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-m</b></dt> 
<dd>Limit the physical memory used by the PMDA to buffer event records to <i>maxsize</i> bytes. As log events arrive at the PMDA, they must be buffered until individual client tools request the next batch since their previous batch of events. The default maximum is 2 megabytes.</dd> 
<dt><b>-s</b></dt> 
<dd>Sets the polling interval for detecting newly arrived log lines. Mirrors the same option from the <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1) command.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the &quot;adm&quot; user account.</dd>
</dl> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the systemd performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/systemd
# ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/systemd
# ./Remove
</pre>
<p><b>pmdasystemd</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdasystemd</b></dd> 
<dt><b>$PCP_PMDAS_DIR/systemd/help</b></dt> 
<dd>default help text file for the systemd metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/systemd/Install</b></dt> 
<dd>installation script for the <b>pmdasystemd</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/systemd/Remove</b></dt> 
<dd>undo installation script for the <b>pmdasystemd</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/systemd.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdasystemd</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdasystemd</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>filtering of journal records, access control, interactions with pmcd (1)</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>trace <b><a href="/docs/linux/man/2-select/">select</a></b>(2) calls</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmevent/">pmevent</a></b>(1), <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1), <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
