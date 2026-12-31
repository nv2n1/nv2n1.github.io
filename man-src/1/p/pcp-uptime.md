---

title: "pcp-uptime(1)"
name: "pcp-uptime"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-uptime/"
description: "pcp-uptime – tell how long the system has been running"
---

<p><b>pcp-uptime</b> - tell how long the system has been running</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] uptime [-V?]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-uptime</b> gives a one line display of the following information. The current time, how long the system has been running, how many users are currently logged on, and the system load averages for the past 1, 5, and 15 minutes.</p>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-a</b>/<b>--archive</b>, <b>-O</b>/<b>--origin</b>, <b>-Z</b>/<b>--timezone</b> and several other <i>pcp options</i> become indirectly available.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl>
<p>When replaying from an archive using the <b>-a</b> option, the required information may not be available at the default starting time, in which case the reported values will be ``?''. In this case, use the <b>-S</b> or <b>-O</b> options to move the starting time into a point in the archive where the required information is available.</p> <h2>NOTES</h2>
<p><b>pcp-uptime</b> is inspired by the <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1) command and aims to be command line and output compatible with it.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
