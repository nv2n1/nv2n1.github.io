---
title: "svc(8)"
name: "svc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-svc/"
description: "svc – controls services monitored by supervise(8)."
---

<p>svc – controls services monitored by <b>supervise(8).</b></p> <h2>SYNOPSIS</h2>
<pre><code>svc [ -udopchaitkx ] services</code></pre><h2>DESCRIPTION</h2>
<p><i>services</i> consists of any number of arguments, each argument naming a directory used by <b>supervise</b>(8).</p>
<p><b>svc</b> applies all the options to each <i>service</i> in turn.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b></dt> 
<dd>Up. If the <i>service</i> is not running, start it. If the <i>service</i> stops, restart it.</dd> 
<dt><b>-d</b></dt> 
<dd>Down. If the <i>service</i> is running, send it a TERM signal and then a CONT signal. After it stops, do not restart it.</dd> 
<dt><b>-o</b></dt> 
<dd>Once. If the <i>service</i> is not running, start it. Do not restart it if it stops.</dd> 
<dt><b>-p</b></dt> 
<dd>Pause. Send the <i>service</i> a STOP signal.</dd> 
<dt><b>-c</b></dt> 
<dd>Continue. Send the <i>service</i> a CONT signal.</dd> 
<dt><b>-h</b></dt> 
<dd>Hangup. Send the <i>service</i> a HUP signal.</dd> 
<dt><b>-a</b></dt> 
<dd>Alarm. Send the <i>service</i> an ALRM signal.</dd> 
<dt><b>-i</b></dt> 
<dd>Interrupt. Send the <i>service</i> an INT signal.</dd> 
<dt><b>-t</b></dt> 
<dd>Terminate. Send the <i>service</i> a TERM signal.</dd> 
<dt><b>-k</b></dt> 
<dd>Kill. Send the <i>service</i> a KILL signal.</dd> 
<dt><b>-q</b></dt> 
<dd>Quit. Send the <i>service</i> a QUIT signal.</dd> 
<dt><b>-1</b></dt> 
<dd>Send the <i>service</i> a USR1 signal.</dd> 
<dt><b>-2</b></dt> 
<dd>Send the <i>service</i> a USR2 signal.</dd> 
<dt><b>-x</b></dt> 
<dd>Exit. <b>supervise</b>(8) will exit as soon as the <i>service</i> is down. If you use this option on a stable system, you're doing something wrong; <b>supervise</b>(8) is designed to run forever.</dd>
</dl> <h2>SEE ALSO</h2>
<p>supervise(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
