---

title: "pmdamailq(1)"
name: "pmdamailq"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdamailq/"
description: "pmdamailq – mail queue performance metrics domain agent (PMDA)"
---

<p><b>pmdamailq</b> - mail queue performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/mailq/pmdamailq [-b binlist] [-D debug] [-d domain] [-l logfile] [-r regex] [-U username] [queuedir]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdamailq</b> is a Performance Metrics Domain Agent (PMDA) which extracts performance metrics describing the state of the e-mail queues managed by <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) and other mail transfer agents.</p>
<p>The <b>mailq</b> PMDA exports metrics that measure the total number of entries in the mail queue, and the subtotals for entries that have been queued for various time periods.</p>
<p>A brief description of the <b>pmdamailq</b> command line options follows:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>The <i>binlist</i> argument specifies a list of delay thresholds used to ``bin'' the entries in the queue into a a histogram based on how long the entry has been in the mail queue. The default thresholds are: 1 hour, 4 hours, 8 hours, 1 day, 3 days and 7 days. The entries in <i>binlist</i> are comma separated time intervals, using the syntax described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for an update or reporting interval, e.g. the default list could be specified using the value <b>1hr,4hrs,8hrs,1day,3days,7days</b>.</dd>
</dl> <p>Values in <i>binlist</i> are assumed to be in ascending order, and mail items in the queue less than the first threshold are binned into a special bin labeled ``recent''.</p> <dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>mailq.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdamailq</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd .</b> If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-r</b></dt> 
<dd>Use an extended regular expression to match file names in the mail queue directory, rather than assuming all &quot;df&quot; prefixed files in the directory are mail files (the &quot;df&quot; prefix is the <b>sendmail</b> convention, but this convention is not followed by other mail daemons). The <i>regex</i> pattern specified should conform to the POSIX format described in <b><a href="/docs/linux/man/3-regex/">regex</a></b>(3), and it describes file names that should be considered mail.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl>
<p>The optional <i>queuedir</i> argument defines the directory in which <b>pmdamailq</b> expects to find the mail queue. The default is <b>/var/spool/mqueue</b>.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the mailq performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/mailq
# ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/mailq
# ./Remove
</pre>
<p><b>pmdamailq</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdamailq</b></dd> 
<dt><b>$PCP_PMDAS_DIR/mailq/help</b></dt> 
<dd>default help text file for the mailq metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/mailq/Install</b></dt> 
<dd>installation script for the <b>pmdamailq</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/mailq/Remove</b></dt> 
<dd>undo installation script for the <b>pmdamailq</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/mailq.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdamailq</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
