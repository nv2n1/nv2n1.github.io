---

title: "pmdashping(1)"
name: "pmdashping"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdashping/"
description: "pmdashping – \"shell-ping\" performance metrics domain agent"
---

<p><b>pmdashping</b> - &quot;shell-ping&quot; performance metrics domain agent</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/shping/pmdashping [-C] [-D debug] [-d domain] [-l logfile] [-I interval] [-t timeout] [-U username] configfile</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdashping</b> is a Performance Metrics Domain Agent (PMDA) which exports quality of service and response time measurements for arbitrary commands as might be run from a shell such as <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1).</p>
<p>These measurements are intended to be used to quantify service quality and service availability for those services that are either mission critical or act as early indicators of adverse system performance.</p>
<p>The sample configuration monitors simple shell commands (<b>exit</b> and <b><a href="/docs/linux/man/1-date/">date</a></b>(1)), a short computationally intensive task using <b><a href="/docs/linux/man/1-sum/">sum</a></b>(1), a short C compilation, DNS lookup via <b><a href="/docs/linux/man/1-nslookup/">nslookup</a></b>(1), YP lookup via <b><a href="/docs/linux/man/1-ypcat/">ypcat</a></b>(1), bind/portmapper service using <b>rpcbind</b>(1), SMTP by connecting to telnet port 25 and sending an ``expn root'' request, and NNTP by connecting to telnet port 119 and running a ``listgroup'' command.</p>
<p>It is expected that other commands would follow the examples in the sample configuration file, and most deployments of the <b>pmdashping</b> PMDA are expected to use a customized configuration file.</p>
<p>A brief description of the <b>pmdashping</b> command line options follows:</p>
<dl> 
<dt><b>-C</b></dt> 
<dd>Parse <i>configfile</i>, reporting any errors and exiting with non-zero status if the file contains syntactical errors.</dd> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>shping.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdashping</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-I</b></dt> 
<dd>Amount of time (in seconds) between subsequent executions of the list of commands provided via the configuration file <i>configfile</i>. The default is 2 minutes.</dd> 
<dt><b>-t</b></dt> 
<dd>Amount of time (in seconds) to wait before timing out awaiting a response for a command from <i>configfile</i>. The default is 20 seconds.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent and all commands. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl>
<p>The required <i>configfile</i> specifies ``tag'' and ``command'' pairs, each on a separate line. All of the commands are run one after another, with the whole group rescheduled to be run once per <i>interval</i>. For each command that is run, <b>pmdashping</b> records information related to the success (or timeout), exit status, elapsed time and CPU time (system and user), and this information is exported by the PMDA. The tags are used to identify the individual commands amongst the values exported by the PMDA, and form the external instance domain identifiers for the <b>pmdashping</b> metrics which relate to each command.</p> <h2>INSTALLATION</h2>
<p>In order for a host to export the names, help text and values for the shping performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/shping
# ./Install
</pre>
<p>The set of ``tag'' and ``command'' pairs may be specified from a default (sample) configuration file, a customized file or entered interactively as part of the <b>Install</b> script.</p>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/shping
# ./Remove
</pre>
<p><b>pmdashping</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdashping</b></dd> 
<dt><b>$PCP_PMDAS_DIR/shping/help</b></dt> 
<dd>default help text file for the shping metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/shping/sample.conf</b></dt> 
<dd>example configuration file with a number of common commands</dd> 
<dt><b>$PCP_PMDAS_DIR/shping/Install</b></dt> 
<dd>installation script for the <b>pmdashping</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/shping/Remove</b></dt> 
<dd>undo installation script for <b>pmdashping</b></dd> 
<dt><b>$PCP_LOG_DIR/pmcd/shping.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdashping</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdashping</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>exit handling</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td><i>configfile</i> parsing, timeouts, refresh cycle</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>append commands and arguments to <i>shping.out</i> as they are executed</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/1-pcp-shping/">pcp-shping</a></b>(1).</p>
