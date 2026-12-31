---

title: "pmdasummary(1)"
name: "pmdasummary"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdasummary/"
description: "pmdasummary – summary performance metrics domain agent (PMDA)"
---

<p><b>pmdasummary</b> - summary performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/summary/pmdasummary [-D debug] [-d domain] [-h helpfile] [-l logfile] [-U username] pmie-command-line</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdasummary</b> is a Performance Metrics Domain Agent (PMDA) which derives performance metrics values from values made available by other PMDAs. <b>pmdasummary</b> consists of two processes:</p>
<dl> 
<dt><b>pmie process</b></dt> 
<dd>The inference engine for performance values <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) is used to periodically sample values for the base metrics and compute the derived values. This process is launched with the given <i>pmie-command-line</i> arguments by the main process, described below.</dd> 
<dt><b>main process</b></dt> 
<dd>The main process reads and buffers the values computed by <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) and makes them available to the performance metrics collector daemon <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</dd>
</dl>
<p>A brief description of the <b>pmdasummary</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-h</b></dt> 
<dd>This option specifies an alternative help text file <i>helpfile</i> for describing the metrics that <b>pmdasummary</b> represents.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>summary.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdasummary</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the summary performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/summary
# ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/summary
# ./Remove
</pre>
<p><b>pmdasummary</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdasummary</b></dd> 
<dt><b>$PCP_PMDAS_DIR/summary/expr.pmie</b></dt> 
<dd>default <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) expressions defining the summary metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/summary/help</b></dt> 
<dd>default help text for the summary metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/summary/Install</b></dt> 
<dd>installation script for the <b>pmdasummary</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/summary/Remove</b></dt> 
<dd>undo installation script for the <b>pmdasummary</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/summary.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdasummary</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1).</p>
