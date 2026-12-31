---

title: "pcp-shping(1)"
name: "pcp-shping"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-shping/"
description: "pcp-shping – report on shell service availability and response"
---

<p><b>pcp-shping</b> - report on shell service availability and response</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] shping [-cl?] tag ...</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-shping</b> samples and reports on the shell-ping service metrics exported by the <b><a href="/docs/linux/man/1-pmdashping/">pmdashping</a></b>(1) agent.</p>
<p>The default report from <b>pcp-shping</b> shows two columns for each service <i>tag</i>, the first showing service status (zero indicating success) and the second service response time, for the last <b>pmdashping</b> command refresh cycle.</p>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-a</b>/<b>--archive</b>, <b>-O</b>/<b>--origin</b>, <b>-s</b>/<b>--samples</b>, <b>-t</b>/<b>--interval</b>, <b>-Z</b>/<b>--timezone</b> and several other <b>pcp</b> <i>options</i> become indirectly available, see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for their descriptions.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-c</b>, <b>--status</b></dt> 
<dd>Display a summary of the current shell-ping collector, including information about service refresh interval, the current command timeout setting, count of refreshes, and the full command line associated with each <i>tag</i>.</dd> 
<dt><b>-l</b>, <b>--tags</b></dt> 
<dd>Displays the valid <i>tag</i>s.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) and <b><a href="/docs/linux/man/1-pmdashping/">pmdashping</a></b>(1).</p>
