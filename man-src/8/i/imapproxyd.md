---
title: "imapproxyd(8)"
name: "imapproxyd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-imapproxyd/"
description: "imapproxyd – IMAP proxy daemon"
---

<p><b>imapproxyd</b> - IMAP proxy daemon</p> <h2>SYNOPSIS</h2>
<pre><code>imapproxyd [ -f &lt;config file name&gt; ] [ -p &lt;pidfile name&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>imapproxyd</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p>IMAP Proxy proxies IMAP transactions between an IMAP client and an IMAP server. The general idea is that the client should never know that it is not talking to the real IMAP server, but IMAP Proxy caches server connections.</p>
<p>IMAP Proxy was written to compensate for webmail clients that are unable to maintain persistent connections to an IMAP server. Most webmail clients need to log in to an IMAP server for nearly every single transaction; This behaviour can cause tragic performance problems on the IMAP server. IMAP Proxy tries to deal with this problem by leaving server connections open for a short time after a webmail client logs out. When the webmail client connects again, IMAP Proxy will determine if there is a cached connection available and reuse it if possible.</p> <h2>FILES</h2>
<p>By default, IMAP Proxy reads /etc/imapproxy.conf on startup. This can be changed by using the <i>-f</i> option</p>
<p>Unless foreground_mode has been enabled, IMAP Proxy will write its PID to to a PID-file. It defaults to /run/imapproxy.pid, but can be overridden with the <i>-p</i> option</p> <h2>SEE ALSO</h2>
<p><b>pimpstat</b>(8),</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jose Luis Tallon &lt;jltallon@adv-solutions.net&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
