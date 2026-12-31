---

title: "pmdabash(1)"
name: "pmdabash"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdabash/"
description: "pmdabash – Bourne-Again SHell trace performance metrics domain agent"
---

<p><b>pmdabash</b> - Bourne-Again SHell trace performance metrics domain agent</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/bash/pmdabash [-C] [-D debug] [-d domain] [-l logfile] [-I interval] [-t timeout] [-U username] configfile</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdabash</b> is an experimental Performance Metrics Domain Agent (PMDA) which exports &quot;xtrace&quot; events from a traced <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) process. This includes the command execution information that would usually be sent to standard error with the <b>set -x</b> option to the shell.</p>
<p>Event metrics are exported showing each command executed, the function name and line number in the script, and a timestamp. Additionally, the process identifier for the shell and its parent process are exported.</p>
<p>This requires <b>bash</b> version 4 or later.</p>
<p>A brief description of the <b>pmdabash</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>bash.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdabash</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-s</b></dt> 
<dd>Amount of time (in seconds) between subsequent evaluations of the shell trace file descriptor(s). The default is 2 seconds.</dd> 
<dt><b>-m</b></dt> 
<dd>Maximum amount of memory to be allowed for each event queue (one per traced process). The default is 2 megabytes.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl> <h2>INSTALLATION</h2>
<p>In order for a host to export the names, help text and values for the bash performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/bash
# ./Install
</pre>
<p>As soon as an instrumented shell script (see INSTRUMENTATION selection below) is run, with tracing enabled, new metric values will appear - no further setup of the agent is required.</p>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/bash
# ./Remove
</pre>
<p><b>pmdabash</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>INSTRUMENTATION</h2>
<p>In order to allow the flow of event data between a <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) script and <b>pmdabash</b>, the script should take the following actions:</p>

<pre>#!/bin/sh
source $PCP_DIR/etc/pcp.env
source $PCP_SHARE_DIR/lib/bashproc.sh
pcp_trace on $@       # enable tracing
echo &quot;awoke, $count&quot;
pcp_trace off         # disable tracing
</pre>
<p>The tracing can be enabled and disabled any number of times by the script. On successful installation of the agent, several metrics will be available:</p>

<pre>$ pminfo bash
bash.xtrace.numclients
bash.xtrace.maxmem
bash.xtrace.queuemem
bash.xtrace.count
bash.xtrace.records
bash.xtrace.parameters.pid
bash.xtrace.parameters.parent
bash.xtrace.parameters.lineno
bash.xtrace.parameters.function
bash.xtrace.parameters.command
</pre>
<p>When an instrumented script is running, the generation of event records can be verified using the <b><a href="/docs/linux/man/1-pmevent/">pmevent</a></b>(1) command, as follows:</p>

<pre>$ pmevent -t 1 -x '' bash.xtrace.records
host:      localhost
samples:   all
bash.xtrace.records[&quot;4538 ./test-trace.sh 1 2 3&quot;]: 5 event records
  10:00:05.000 --- event record [0] flags 0x19 (point,id,parent) ---
    bash.xtrace.parameters.pid 4538
    bash.xtrace.parameters.parent 4432
    bash.xtrace.parameters.lineno 43
    bash.xtrace.parameters.command &quot;true&quot;
  10:00:05.000 --- event record [1] flags 0x19 (point,id,parent) ---
    bash.xtrace.parameters.pid 4538
    bash.xtrace.parameters.parent 4432
    bash.xtrace.parameters.lineno 45
    bash.xtrace.parameters.command &quot;((  count++  ))&quot;
  10:00:05.000 --- event record [2] flags 0x19 (point,id,parent) ---
    bash.xtrace.parameters.pid 4538
    bash.xtrace.parameters.parent 4432
    bash.xtrace.parameters.lineno 46
    bash.xtrace.parameters.command &quot;echo 'awoke, 3'&quot;
  10:00:05.000 --- event record [3] flags 0x19 (point,id,parent) ---
    bash.xtrace.parameters.pid 4538
    bash.xtrace.parameters.parent 4432
    bash.xtrace.parameters.lineno 47
    bash.xtrace.parameters.command &quot;tired 2&quot;
  10:00:05.000 --- event record [4] flags 0x19 (point,id,parent) ---
    bash.xtrace.parameters.pid 4538
    bash.xtrace.parameters.parent 4432
    bash.xtrace.parameters.lineno 38
    bash.xtrace.parameters.function &quot;tired&quot;
    bash.xtrace.parameters.command &quot;sleep 2&quot;
</pre> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdabash</b></dd> 
<dt><b>$PCP_PMDAS_DIR/bash/help</b></dt> 
<dd>default help text file for the bash metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/bash/Install</b></dt> 
<dd>installation script for the <b>pmdabash</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/bash/Remove</b></dt> 
<dd>undo installation script for <b>pmdabash</b></dd> 
<dt><b>$PCP_LOG_DIR/pmcd/bash.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdabash</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdabash</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>verbose logging of events of interest</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/1-pmevent/">pmevent</a></b>(1) and <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
