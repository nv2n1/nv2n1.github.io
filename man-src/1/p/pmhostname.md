---

title: "pmhostname(1)"
name: "pmhostname"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmhostname/"
description: "pmhostname – report hostname"
---

<p><b>pmhostname</b> - report hostname</p> <h2>SYNOPSIS</h2>
<pre><code>pmhostname [-D debug] [-?] [hostname]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmhostname</b> reports the name of the host <i>hostname</i> as returned by <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3).</p>
<p>If <i>hostname</i> is not specified, then the local host name is retrieved using <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2) and this is than passed to <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3).</p>
<p><b>pmhostname</b> provides a service for shell scripts that mimics the logic formerly used by Performance Co-Pilot applications when trying to determine the official name of a host. PCP applications no longer use DNS-based heuristics, and therefore this command is <i>deprecated</i>.</p>
<p>If <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3) fails, the input host name (either <i>hostname</i> or the result from calling <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2)) is reported.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmhostname</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>detailed diagnostics, e.g. result from calling <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2) and PMAPI routines</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nslookup/">nslookup</a></b>(1), <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2), <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-resolver/">resolver</a></b>(5).</p>
