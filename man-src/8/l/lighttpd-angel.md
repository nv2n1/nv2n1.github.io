---
title: "lighttpd-angel(8)"
name: "lighttpd-angel"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lighttpd-angel/"
description: "lighttpd-angel – monitor/supervise lighttpd daemon"
---

<p>lighttpd-angel – monitor/supervise lighttpd daemon</p> <h2>SYNOPSIS</h2>
<pre><code>lighttpd-angel &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>lighttpd-angel</b> monitors/supervises lighttpd daemon (started with &lt;args&gt;). lighttpd-angel will restart lighttpd if lighttpd exits for any reason, other than by signals sent by lighttpd-angel.</p>
<p>Send lighttpd-angel SIGTERM to initiate immediate shutdown of lighttpd.</p>
<p>Send lighttpd-angel SIGINT to initiate graceful shutdown of lighttpd.</p>
<p>Send lighttpd-angel SIGHUP to initiate graceful restart of lighttpd.</p>
<p>Send lighttpd-angel SIGUSR1 to initiate graceful reload of lighttpd config.</p> <h2>SEE ALSO</h2>
<p>Online Documentation:</p>
<p>https://wiki.lighttpd.net/InstallFromSource https://blog.lighttpd.net/articles/2007/09/02/there-is-an-angel-for-lighty/</p> <h2>AUTHOR</h2>
<p>Jan Kneschke &lt;jan@kneschke.de&gt;</p>
