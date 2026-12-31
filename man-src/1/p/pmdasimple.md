---

title: "pmdasimple(1)"
name: "pmdasimple"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdasimple/"
description: "pmdasimple – simple performance metrics domain agent (PMDA)"
---

<p><b>pmdasimple</b> - simple performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/simple/pmdasimple [-D debug] [-d domain] [-i port] [-l logfile] [-p] [-U username] [-u socket]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdasimple</b> is a simple Performance Metrics Domain Agent (PMDA) which exports a small number of synthetic performance metrics.</p>
<p>The simple PMDA is shipped as source code and is designed to be an aid for PMDA developers. In terms of code size and features, it is more complex than the trivial PMDA, about the same as the txmon PMDA and less complex than the sample PMDA. The source for the simple PMDA is a good template from which production, customized PMDAs can be developed.</p>
<p>A brief description of the <b>pmdasimple</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-i</b></dt> 
<dd>Expect PMCD to connect to <b>pmdasimple</b> on the specified TCP/IP port. <i>port</i> may be a port number or port name.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>simple.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdasimple</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-p</b></dt> 
<dd>Expect PMCD to create a pipe and the connection to <b>pmdasimple</b> is via standard input and standard output. This is the default connection mode.</dd> 
<dt><b>-u</b></dt> 
<dd>Expect PMCD to connect to <b>pmdasimple</b> on the Unix domain socket named <i>socket</i>.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl>
<p>At most one of the options <b>-i</b>, <b>-p</b> and <b>-u</b> may be specified.</p> <h2>INSTALLATION</h2>
<p>If you want access the names, help text and values for the simple performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/simple
# ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/simple
# ./Remove
</pre>
<p><b>pmdasimple</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdasimple</b></dd> 
<dt><b>$PCP_PMDAS_DIR/simple/help</b></dt> 
<dd>default help text file for the simple metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/simple/Install</b></dt> 
<dd>installation script for the <b>pmdasimple</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/simple/Remove</b></dt> 
<dd>undo installation script for the <b>pmdasimple</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/simple/simple.conf</b></dt> 
<dd>configuration file for the dynamic instance domain that underlies the <b>simple.now</b> performance metric. For a description, refer to the help text file, or run the command <p>$ pminfo -T simple.now</p>  </dd> 
<dt><b>$PCP_PMDAS_DIR/simple/*.pmda_simple.so</b></dt> 
<dd>The DSO version of the PMDA. The same source is used to create both the DSO and the daemon versions of the simple PMDA, and one or the other may be installed as part of the dialog in the <b>Install</b> script.</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/simple.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdasimple</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdasample/">pmdasample</a></b>(1), <b><a href="/docs/linux/man/1-pmdatrivial/">pmdatrivial</a></b>(1), <b><a href="/docs/linux/man/1-pmdatxmon/">pmdatxmon</a></b>(1), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
