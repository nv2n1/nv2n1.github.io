---
title: "zhm(8)"
name: "zhm"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zhm/"
description: "zhm – Zephyr HostManager"
---

<p>zhm – Zephyr HostManager</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/zhm [ -d ] [ -n ] [ -h ] [ -r ] [ -i ] [ -f ] [ -N ] [ server ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Zhm</i> is the link between a client machine and the zephyr server. All notices sent from programs on the client are funneled through <i>zhm.</i> This allows all client programs to be much simpler in function, since the HostManager is responsible for handling errors, retransmitting lost notices, and holding all notices until they are acknowledged.</p>
<p>The <i>-d</i> option turns on debugging mode, and sends its information to syslog LOG_DAEMON messages.</p>
<p>The <i>-n</i> option causes zhm to not attempt to put itself in the background.</p>
<p>The <i>-h</i> option causes <i>zhm</i> to send a shutdown message and exit upon delivery of a SIGHUP signal. The normal action on SIGHUP is to send a flush notice to the zephyr server.</p>
<p>The <i>-r</i> option causes <i>zhm</i> to send a boot notice to the server and exit when the notice is acknowledged.</p>
<p>The <i>-i</i> option indicates that <i>zhm</i> is being started by <i><a href="/docs/linux/man/8-inetd/">inetd</a>(8).</i> When this option is specified, <i>zhm</i> assumes that file descriptor zero (0) is bound to the UDP datagram port designated for hostmanager use. In this mode, SIGHUP is handled as if the <i>-h</i> option were specified.</p>
<p>The <i>-f</i> option disables the &quot;flush&quot; operation which allows any client to flush all subscriptions for the host.</p>
<p>The <i>-N</i> option supresses the initial &quot;boot&quot; message that flushes all subscriptions for the host, which is useful if you're restarting zhm on a host that people are using.</p>
<p>The optional <i>server</i> arguments are used to replace the set of server names supplied by the <i><a href="/docs/linux/man/3-hesiod/">hesiod</a>(3)</i> name server.</p> <h2>SEE ALSO</h2>
<p>zephyr(1), zephyrd(8), <a href="/docs/linux/man/8-inetd/">inetd</a>(8) <br/> Project Athena Technical Plan Section E.4.1, `Zephyr Notification Service'</p> <h2>AUTHOR</h2>
<p>David C. Jedlinsky, MIT Project Athena</p> <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1987,1988 by the Massachusetts Institute of Technology. All Rights Reserved. <br/> <i>zephyr(1)</i> specifies the terms and conditions for redistribution.</p>
