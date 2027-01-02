---
title: "zshutdown_notify(8)"
name: "zshutdown_notify"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zshutdown_notify/"
description: "zshutdown_notify – notify users of impending shutdown via Zephyr"
---

<p>zshutdown_notify – notify users of impending shutdown via Zephyr</p> <h2>SYNOPSIS</h2>
<pre><code>zshutdown_notify</code></pre><h2>DESCRIPTION</h2>
<p><i>zshutdown_notify</i> reads the standard input until EOF is reached, and then sends a Zephyr notice with the official hostname, the collected input, and a warning message as the message body of the notice. The notice is sent to class FILSRV, instance <i>&lt;hostname&gt;,</i> recipient &quot;*&quot;, where &lt;hostname&gt; is the official hostname of the sending host.</p>
<p>Any users who are using resources on the sending host are expected to subscribe to these messages so they will be warned of any impending shutdowns.</p>
<p><i>zshutdown_notify</i> is usually invoked from within <i>/etc/shutdown.</i></p> <h2>SEE ALSO</h2>
<p>attach(1), zephyr(1), zwgc(1), <a href="/docs/linux/man/8-shutdown/">shutdown</a>(8), zhm(8), zephyrd(8) <br/> Project Athena Technical Plan Section E.4.1, `Zephyr Notification Service'</p> <h2>AUTHOR</h2>
<p>C. Anthony Della Fera (Digital Equipment Corporation-Project Athena)</p>
 <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1987,1988 by the Massachusetts Institute of Technology. All Rights Reserved. <br/> <i>zephyr(1)</i> specifies the terms and conditions for redistribution.</p>
