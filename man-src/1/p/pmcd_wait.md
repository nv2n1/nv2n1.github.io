---

title: "pmcd_wait(1)"
name: "pmcd_wait"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmcd_wait/"
description: "pmcd_wait – wait for PMCD to accept client connections"
---

<p><b>pmcd_wait</b> - wait for PMCD to accept client connections</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmcd_wait [-v?] [-D debug] [-h host] [-t timeout]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmcd_wait</b> waits for the Performance Metrics Collector Daemon (PMCD) to be running and accepting client connections.</p>
<p>Unless directed to another host by the <b>-h</b> option, <b>pmcd_wait</b> will try to contact <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on the local host.</p>
<p><b>pmcd_wait</b> will timeout and abandon the attempt to connect to <b>pmcd</b> after 60 seconds. This default timeout interval may be changed using the <b>-t</b> option, where the <i>interval</i> argument follows the syntax described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) and in the simplest form may be an unsigned integer (the implied units in this case are seconds).</p>
<p>On successful connection to <b>pmcd</b> an exit status of zero is returned.</p>
<p>If an error or timeout occurs, then a non-zero exit status is returned as described below.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Connect <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>host</i>, rather than the one on the default localhost.</dd> 
<dt><b>-t</b> timeout<i></i>, <b>--interval</b>=<i>timeout</i></dt> 
<dd>Timeout after <i>timeout</i> seconds if not connected. The default timeout value is 60 seconds.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>This option turns the verbose mode on. With the verbose mode off (which is the default), no output will be generated. With verbose mode on, error messages will be output on <i>stderr</i>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Error messages will be output to <i>stderr</i> only if the verbose mode is on.</p>
<p>The following exit status codes are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd><b>pmcd_wait</b> was able to successfully connect to <b>pmcd</b> within the timeout period.</dd> 
<dt><b>1</b></dt> 
<dd>A usage error occurred, use <b>-v</b> for more details.</dd> 
<dt><b>2</b></dt> 
<dd>No connection was made in the timeout interval. This will happen if <b>pmcd</b> is running but takes too long to complete the client connection, or if <b>pmcd</b> is not running and all connection attempts in the timeout interval failed with the error ECONNREFUSED.</dd> 
<dt><b>3</b></dt> 
<dd>A UNIX error occurred, use <b>-v</b> for more details.</dd> 
<dt><b>4</b></dt> 
<dd>A PCP error occurred, use <b>-v</b> for more details.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
