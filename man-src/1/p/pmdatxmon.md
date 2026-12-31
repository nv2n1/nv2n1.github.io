---

title: "pmdatxmon(1)"
name: "pmdatxmon"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdatxmon/"
description: "pmdatxmon, txrecord, genload – txmon performance metrics domain agent (PMDA)"
---

<p><b>pmdatxmon</b>, <b>txrecord</b>, <b>genload</b> - txmon performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/txmon/pmdatxmon [-D debug] [-d domain] [-l logfile] [-U username] tx_type ...
$PCP_PMDAS_DIR/txmon/txrecord [-l]
$PCP_PMDAS_DIR/txmon/txrecord tx_type servtime [tx_type servtime ... ]
$PCP_PMDAS_DIR/txmon/genload</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdatxmon</b> is an example Performance Metrics Domain Agent (PMDA) which exports a small number of performance metrics from a simulated transaction monitor.</p>
<p>The txmon PMDA is shipped as both binary and source code and is designed to be an aid for PMDA developers; the txmon PMDA demonstrates how performance data can be exported from an application (in this case <b>txrecord</b>) to the PCP infrastructure via a shared memory segment. As a matter of convenience, <b>pmdatxmon</b> creates (and destroys on exit) the shared memory segment.</p>
<p>The <i>tx_type</i> arguments are arbitrary unique tags used to identify different transaction types.</p>
<p>The <b>txrecord</b> application simulates the processing of one or more transactions identified by <i>tx_type</i> and with an observed service time of <i>servtime .</i></p>
<p>With the <b>-l</b> option, <b>txrecord</b> displays the current summary of the transaction activity from the shared memory segment.</p>
<p><b>genload</b> is a shell and <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1) script that acts as a front-end to <b>txrecord</b> to generate a constant load of simulated transaction activity.</p>
<p>A brief description of the <b>pmdatxmon</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>txmon.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdatxmon</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the txmon performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/txmon
# ./Install
</pre>
<p>You will be prompted for the <i>tx_type</i> tags.</p>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/txmon
# ./Remove
</pre>
<p><b>pmdatxmon</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdatxmon</b></dd> 
<dt><b>$PCP_PMDAS_DIR/txmon/help</b></dt> 
<dd>default help text file for the txmon metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/txmon/Install</b></dt> 
<dd>installation script for the <b>pmdatxmon</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/txmon/Remove</b></dt> 
<dd>undo installation script for the <b>pmdatxmon</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/txmon.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdatxmon</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdatxmon</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>shared memory operations</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdasample/">pmdasample</a></b>(1), <b><a href="/docs/linux/man/1-pmdatrivial/">pmdatrivial</a></b>(1), <b>txmonvis</b>(1) and <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3).</p>
