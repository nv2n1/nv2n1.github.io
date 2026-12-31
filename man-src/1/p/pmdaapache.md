---

title: "pmdaapache(1)"
name: "pmdaapache"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaapache/"
description: "pmdaapache – Apache2 web server performance metrics domain agent (PMDA)"
---

<p><b>pmdaapache</b> - Apache2 web server performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/apache/pmdaapache [-D debug] [-d domain] [-l logfile] [-U username] [-S server] [-P port] [-L location]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdaapache</b> is a Performance Metrics Domain Agent (PMDA) which extracts performance metrics describing the state of an Apache web server.</p>
<p>The <b>apache</b> PMDA exports metrics that measure the request rate, cumulative request sizes, uptime and various connection states for active clients.</p>
<p>This information is obtained by performing a HTTP request to the server status URL, which must be enabled in the <i>httpd.conf</i> configuration file.</p>

<pre>ExtendedStatus on
&lt;Location /server-status&gt;
SetHandler server-status
Order deny,allow
Deny from all
Allow from localhost
&lt;/Location&gt;
</pre>
<p>A brief description of the <b>pmdaapache</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>apache.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdaapache</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd .</b> If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-S</b></dt> 
<dd>Query the Apache status information from the named <i>server</i> rather than the local host.</dd> 
<dt><b>-P</b></dt> 
<dd>Query the Apache status information from the given <i>port</i> rather than the default (80).</dd> 
<dt><b>-L</b></dt> 
<dd>Specify an alternative <i>location</i> for finding the server-status page.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the apache performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/apache
# ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/apache
# ./Remove
</pre>
<p><b>pmdaapache</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdaapache</b></dd> 
<dt><b>$PCP_PMDAS_DIR/apache/help</b></dt> 
<dd>default help text file for the apache metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/apache/Install</b></dt> 
<dd>installation script for the <b>pmdaapache</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/apache/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaapache</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/apache.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdaapache</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdaapache</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>trace each refreshData() call</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>report badness detected in refreshData()</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>dump internal data after each refreshData() call</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/8-httpd/">httpd</a></b>(8), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
