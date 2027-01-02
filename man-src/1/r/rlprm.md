---
title: "rlprm(1)"
name: "rlprm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rlprm/"
description: "rlprm – remove jobs from a remote line printer spooling queue"
---

<p>rlprm – remove jobs from a remote line printer spooling queue</p> <h2>SYNOPSIS</h2>
<pre><code>rlprm [-qNV] [-Hprinthost] [-Pprinter] [-Xproxyhost] [--debug] [--timeout=seconds] [--port=port] [-] [ job # ... ] [ username ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rlprm</b> uses TCP/IP to remove jobs you own from printers anywhere on a network. Unlike lprm, it does not require that the remote printers be explicitly known to the local system (traditionally through <i>/etc/printcap</i>), and thus is considerably more flexible and requires less administration.</p>
<p><b>rlprm</b> can be used anywhere a traditional <b>lprm</b> might be used, and is backwards compatible with traditional BSD <b>lprm</b>. If <b>rlprm</b> is invoked as <b>lprm</b>, it preserves all known lprm semantics, with the exceptions of those semantics mentioned in <b>BUGS / LIMITATIONS</b> below.</p>
<p><b>rlprm</b> can be set up, installed, and used in the same two ways as <b>rlpr</b>(1) (that is, either with or without the <b>rlprd</b>(8) proxy daemon). Please see <b>rlpr</b>(1) for details, and to see whether you will need to use the <b>rlprd</b>(8) proxy daemon or not.</p> <h2>OPTIONS</h2> <h3>Environment/Setup</h3>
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
<dd>Set the inactivity timer. If the connection hangs for more than <b>seconds</b> seconds, then <b>rlprm</b> will give up. Use the special value `-1' to wait forever. Default timeout is 3 seconds.</dd> 
<dt><i>-V, --version</i></dt> 
<dd>Print version and exit.</dd>
</dl> <h3>Behavior</h3>
<dl> 
<dt><i>-</i></dt> 
<dd>Remove all of your jobs. Note that this option must be specified immediately following the end of all other options. This option is a mutant supported only for compatibility. Instead of using this, include your username as the first argument to <b>rlprm</b>.</dd> 
<dt><i>-q, --quiet, --silent</i></dt> 
<dd>Quiet mode - stay quiet (except for fatal errors). See <b>BUGS / LIMITATIONS</b> for problems using <b>rlprm</b> in silent-mode operation.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are used by <b>rlprm</b>:</p>
<dl> 
<dt><b>RLPR_PRINTHOST</b></dt> 
<dd>Specifies the default host's queue to remove jobs from.</dd> 
<dt><b>PRINTER</b> or <b>LPDEST</b></dt> 
<dd>Specifies the default printer to remove jobs from on the host. <br/> First <b>PRINTER</b> is consulted, then <b>LPDEST</b>. <p>Note that one can also specify the host to examine by setting printer to be <i>printer@hostname</i>. This may be more convenient than setting <b>RLPR_PRINTHOST</b>, but will confuse the traditional BSD print commands.</p> </dd> 
<dt><b>RLPR_PROXYHOST</b></dt> 
<dd>Specifies a proxy host to use, if necessary.</dd>
</dl> <h2>FILES</h2>
<pre>~/.rlprrc	Personal printer/host database
/etc/hosts.lpd	Host-based security on printhost
/etc/hosts.equiv	Host-based security on printhost
/etc/passwd	Personal identification
/etc/rlprrc	System-wide printer/host database</pre> <h2>SEE ALSO</h2>
<p><b>rlpr</b>(1), <b>rlpq</b>(1), <b>rlprd</b>(8), <b>rlprrc</b>(5)</p> <h2>AUTHOR</h2>
<p>meem &lt;meem@gnu.org&gt;</p> <h2>BUGS / LIMITATIONS</h2>
<p>Due to limitations in the current lpd protocol, it is not currently possible to tell whether or not the job removal succeeded when operating in silent mode.</p>
<p>Due to limitations in the current lpd protocol, it is not currently possible to emulate the superuser semantics for the `-' option. Instead, only root's jobs are removed.</p>
<p>Due to general niavete in the lpd protocol, <b>rlprm</b>(1) provides a lot of room for misbehavior; it is trivial to imagine how it can be used to remove jobs that do not belong to you. Unfortunately, any security added at this point is just sugar-coating -- the underlying protocol is flawed.</p>
