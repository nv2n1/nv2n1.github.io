---
title: "rlpq(1)"
name: "rlpq"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rlpq/"
description: "rlpq – remote line printer queue examination program"
---

<p>rlpq – remote line printer queue examination program</p> <h2>SYNOPSIS</h2>
<pre><code>rlpq [-lmqNV] [-Hprinthost] [-Pprinter] [-Xproxyhost] [--debug] [--timeout=seconds] [--port=port] [ job # ... ] [ username ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rlpq</b> uses TCP/IP to examine print queues for printers anywhere on a network. Unlike lpq, it does not require that the remote printers be explicitly known to the local system (traditionally through <i>/etc/printcap</i>), and thus is considerably more flexible and requires less administration.</p>
<p><b>rlpq</b> can be used anywhere a traditional <b>lpq</b> might be used, and is backwards compatible with traditional BSD <b>lpq</b>. If <b>rlpq</b> is invoked as <b>lpq</b>, it preserves all known lpq semantics.</p>
<p><b>rlpq</b> can be set up, installed, and used in the same two ways as <b>rlpr</b>(1) (that is, either with or without the <b>rlprd</b>(8) proxy daemon). Please see <b>rlpr</b>(1) for details, and to see whether you will need to use the <b>rlprd</b>(8) proxy daemon or not.</p> <h2>OPTIONS</h2> <h3>Environment/Setup</h3>
<dl> 
<dt><i>--debug</i></dt> 
<dd>Print gobs of debugging information.</dd> 
<dt><i>-N, --no-bind</i></dt> 
<dd>Don't try to bind to privileged port before connecting to lpd. Please see the <b>CONFIGURING A PROXY</b> section in <b>rlpr</b>(1) for information on use of this option.</dd> 
<dt><i>--port=number</i></dt> 
<dd>Select an alternate port (instead of 7290) to connect to, if using rlprd. Usually not needed.</dd> 
<dt><i>-H, --printhost=host</i></dt> 
<dd>Select the host to print to (used with <i>-P</i>). <p>Instead of using <i>-H</i>, one can specify the hostname directly including it with the printer name with the <i>printer@hostname</i> syntax.</p> </dd> 
<dt><i>-P, --printer=printername, --queue=printername</i></dt> 
<dd>Select the printer to print to (used with <i>-H</i>).</dd> 
<dt><i>-X, --proxy=proxyhost, --proxyhost=proxyhost</i></dt> 
<dd>Select the proxy host to use, if necessary.</dd> 
<dt><i>--timeout=seconds</i></dt> 
<dd>Set the inactivity timer. If the connection hangs for more than <b>seconds</b> seconds, then <b>rlpq</b> will give up. Use the special value `-1' to wait forever. Default timeout is 3 seconds.</dd> 
<dt><i>-V, --version</i></dt> 
<dd>Print version and exit.</dd>
</dl> <h3>Behavior</h3>
<dl> 
<dt><i>-l, --long</i></dt> 
<dd>Produce a more detailed report.</dd> 
<dt><i>-m, --mine</i></dt> 
<dd>List only the jobs belonging to you.</dd> 
<dt><i>-q, --quiet, --silent</i></dt> 
<dd>Quiet mode - stay quiet (except for fatal errors). When this flag is set, rlpq's return value indicates whether there are any items in the specified queue that meet the specified criteria (a return value of zero indicates success).</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are used by <b>rlpq</b>:</p>
<dl> 
<dt><b>RLPR_PRINTHOST</b></dt> 
<dd>Specifies the default host's queue to examine.</dd> 
<dt><b>PRINTER</b> or <b>LPDEST</b></dt> 
<dd>Specifies the default printer to check on the host. <br/> First <b>PRINTER</b> is consulted, then <b>LPDEST</b>. <p>Note that one can also specify the host to examine by setting printer to be <i>printer@hostname</i>. This may be more convenient than setting <b>RLPR_PRINTHOST</b>, but will confuse the traditional BSD print commands.</p> </dd> 
<dt><b>RLPR_PROXYHOST</b></dt> 
<dd>Specifies a proxy host to use, if necessary.</dd>
</dl> <h2>FILES</h2>
<pre>~/.rlprrc	Personal printer/host database
/etc/hosts.lpd	Host-based security on printhost
/etc/hosts.equiv	Host-based security on printhost
/etc/passwd	Personal identification
/etc/rlprrc	System-wide printer/host database</pre> <h2>SEE ALSO</h2>
<p><b>rlpr</b>(1), <b>rlprm</b>(1), <b>rlprd</b>(8), <b>rlprrc</b>(5)</p> <h2>AUTHOR</h2>
<p>meem &lt;meem@gnu.org&gt;</p> <h2>BUGS / LIMITATIONS</h2>
<p>Due to the dynamic nature of print queues, it is possible that the actual state of the queue may have changed between the time the snapshot was generated and the output was produced.</p>
