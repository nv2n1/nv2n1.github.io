---

title: "telnet-probe(1)"
name: "telnet-probe"
section: "1"
letter: "t"
url: "/docs/linux/man/1-telnet-probe/"
description: "telnet-probe – lightweight telnet-like port probe"
---

<p><b>telnet-probe</b> - lightweight telnet-like port probe</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/telnet-probe [-cv?] host port</code></pre><h2>DESCRIPTION</h2>
<p><b>telnet-probe</b> allows the <b><a href="/docs/linux/man/1-pmdashping/">pmdashping</a></b>(1) daemons to establish connections to arbitrary local and remote service-providing daemons so that response time and service availability information can be obtained.</p>
<p>The required <i>host</i> and <i>port</i> number arguments have the same meaning as their <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1) equivalents.</p>
<p>The <b>-c</b> option causes <b>telnet-probe</b> to perform a <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) only. This skips the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) exercise that would otherwise be done after connecting (see below).</p>
<p>Once the telnet connection has been established, <b>telnet-probe</b> reads from <i>stdin</i> until end-of-file, and writes all the input data to the telnet connection. Next, <b>telnet-probe</b> will read from the telnet connection until end-of-file, discarding whatever data it receives. Then <b>telnet-probe</b> exits.</p>
<p>To operate successfully, the input passed via <b>telnet-probe</b> to the remote service must be sufficient to cause the remote service to close the connection when the last line of input has been processed, e.g. ending with ``quit'' when probing SMTP on port 25.</p>
<p>By default <b>telnet-probe</b> will not produce any output, unless there is an error in which case a diagnostic message can be displayed (in verbose mode only) and the exit status will be non-zero indicating a failure.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Connect only, do not read or write.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-?</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If <b>telnet-probe</b> succeeds, then 0 will be returned. If the attempt to establish a connection fails or is terminated, then a non-zero exit status is returned.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmdashping/">pmdashping</a></b>(1), <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2).</p>
