---
title: "rlprd(8)"
name: "rlprd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rlprd/"
description: "rlprd – remote printing proxy daemon"
---

<p>rlprd – remote printing proxy daemon</p> <h2>SYNOPSIS</h2>
<pre><code>rlprd [-nqV] [-pport] [-ttimeout] [--debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>rlprd</b> is a proxy which runs between the remote printing commands (<b>rlpr</b>(1), <b>rlpq</b>(1), and <b>rlprm</b>(1)) and standard <b>lpd</b> print servers in situations where the remote printing commands cannot be installed setuid root. For a discussion on how to configure the remote printing commands, please see <b>rlpr</b>(1).</p>
<p><b>rlprd</b> needs to be installed setuid root - if it cannot be run this way, it is <b>useless</b>.</p>
<p><b>rlprd</b> works by mapping non-privileged port requests from <b>rlpr</b>(1) clients to privileged ports so that <b>lpd</b>'s will listen to them. Eliminating the &quot;security&quot; gained by having privileged ports is a non-issue, since the Internet is no longer just Unix, and Unix is the only OS that has the privileged port concept.</p>
<p><b>rlprd</b> is <b>not</b> a replacement for <b>lpd</b>(8). It merely passes data to a <b>lpd</b>(8) on a target machine (which is specified by an invocation of a remote printing command). However, when a client is using the <b>rlpr</b> suite of tools to do remote printing, the client does not need to run an <b>lpd</b>(8) locally.</p>
<p>Note that once an <b>rlprd</b> is set up on a network (including the Internet), any host may connect to it and use its proxy services if it knows the name of the machine running it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>--debug</i></dt> 
<dd>Print gobs of debugging information.</dd> 
<dt><i>-n, --no-daemon</i></dt> 
<dd>Don't run rlprd as a daemon. Usually not needed.</dd> 
<dt><i>-p, --port=number</i></dt> 
<dd>Select an alternate port (instead of 7290) to listen on. Usually not needed.</dd> 
<dt><i>-q, --quiet, --silent</i></dt> 
<dd>Quiet mode - stay quiet (except for fatal errors).</dd> 
<dt><i>-t --timeout=seconds</i></dt> 
<dd>Set the inactivity timer. If the connection hangs for more than <b>seconds</b> seconds, then <b>rlprd</b> will time out the connection. Use the special value `-1' to wait forever. Default timeout is 3 seconds.</dd> 
<dt><i>-V, --version</i></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rlpr</b>(1), <b>rlpq</b>(1), <b>rlprm</b>(1), <b>rlprrc</b>(5)</p> <h2>AUTHOR</h2>
<p>meem &lt;meem@gnu.org&gt;</p> <h2>BUGS/LIMITATIONS</h2>
<p>It is not currently possible to run <b>rlprd</b> from <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8).</p>
