---
title: "try-from(8)"
name: "try-from"
section: "8"
letter: "t"
url: "/docs/linux/man/8-try-from/"
description: "try-from – test program for the tcp_wrapper"
---

<p>try-from – test program for the tcp_wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>try-from</code></pre><h2>DESCRIPTION</h2>
<p>The <b>try-from</b> command can be called via a remote shell command to find out if the hostname and address are properly recognized by the <b>tcp_wrapper</b> library, if username lookup works, and (SysV only) if the TLI on top of IP heuristics work. Diagnostics are reported through <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) and redirected to stderr.</p>
<p>Example:</p>
<p>rsh host /usr/sbin/try-from</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5), <b><a href="/docs/linux/man/5-hosts_options/">hosts_options</a></b>(5), <b><a href="/docs/linux/man/8-tcpd/">tcpd</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Wietse Venema, Eindhoven University of Technology, The Netherlands.</p>
