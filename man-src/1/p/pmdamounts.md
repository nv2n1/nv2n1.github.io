---

title: "pmdamounts(1)"
name: "pmdamounts"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdamounts/"
description: "pmdamounts – filesystem mounts performance metrics domain agent (PMDA)"
---

<p><b>pmdamounts</b> - filesystem mounts performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/mounts/pmdamounts [-D debug] [-d domain] [-l logfile] [-U username]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdamounts</b> is a simple Performance Metrics Domain Agent (PMDA) which monitors availability of a given set of filesystem mounts.</p>
<p>The <b>mounts</b> PMDA exports metrics that reflect whether the configured filesystems are mounted (&quot;up&quot;) or not. The list of mount points to monitor is specified via the <i>$PCP_PMDAS_DIR/mounts/mounts.conf</i> file which simply contains one line for each mount point.</p>
<p>A brief description of the <b>pmdamounts</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>mounts.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdamounts</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the mounts performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/mounts
# ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/mounts
# ./Remove
</pre>
<p><b>pmdamounts</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdamounts</b></dd> 
<dt><b>$PCP_PMDAS_DIR/mounts/help</b></dt> 
<dd>default help text file for the mounts metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/mounts/Install</b></dt> 
<dd>installation script for the <b>pmdamounts</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/mounts/Remove</b></dt> 
<dd>undo installation script for the <b>pmdamounts</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/mounts.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdamounts</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
