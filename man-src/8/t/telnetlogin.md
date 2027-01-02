---
title: "telnetlogin(8)"
name: "telnetlogin"
section: "8"
letter: "t"
url: "/docs/linux/man/8-telnetlogin/"
description: "telnetlogin – login wrapper for telnetd"
---

<p><code>telnetlogin</code> – login wrapper for telnetd</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>telnetlogin</code></td> <td>[<code>-h</code> <var>host</var>] [<code>-p</code>] [<code>-f</code> <var>username</var>] [<var>username</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>telnetlogin</code> is a setuid wrapper that runs <a href="/docs/linux/man/1-login/">login</a>(1). It is meant to be invoked by telnetd(8); the idea is to remove the necessity of running telnetd as root.</p>
<p><code>telnetlogin</code> should be installed mode 4750, user root, group telnetd. Then, telnetd may be run from /etc/inetd.conf as user ``nobody'', group ``telnetd'', and with the option <code>-L</code> <var>path-to-telnetlogin</var>.</p>
<p><code>telnetlogin</code> accepts only the subset of options to <a href="/docs/linux/man/1-login/">login</a>(1) shown above, in the order listed. This is the order telnetd(8) normally provides them in. <code>telnetlogin</code> also does sanity checks on the environment variables <code>TERM</code>, and <code>REMOTEHOST</code>. It also insists that the standard input, output, and error streams are open on a terminal, and that it is the process group leader of the foreground process of that terminal. After checking all of these conditions, checking the values of the above environment variables for reasonable values, resetting signal handlers, and so forth, it execs login.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-login/">login</a>(1), <a href="/docs/linux/man/5-inetd-conf/">inetd.conf</a>(5), <a href="/docs/linux/man/8-inetd/">inetd</a>(8), telnetd(8)</p> <h2>RESTRICTIONS</h2>
<p>THIS IS PRESENTLY EXPERIMENTAL CODE; USE WITH CAUTION.</p> <h2>HISTORY</h2>
<p><code>telnetlogin</code> was written during the development of NetKit 0.17.</p>
