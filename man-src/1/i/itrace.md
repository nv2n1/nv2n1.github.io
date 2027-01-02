---
title: "itrace(1)"
name: "itrace"
section: "1"
letter: "i"
url: "/docs/linux/man/1-itrace/"
description: "itrace – similar to traceroute, yet uses ICMP echo"
---

<p>itrace – similar to traceroute, yet uses ICMP echo</p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>itrace</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p>Itrace is a program that implements <a href="/docs/linux/man/1-traceroute/">traceroute</a>(1) functionality using ICMP echo request packets.</p>
<p>Therefore, it looks like you are just pinging your target while you traceroute there.</p>
<p>It often helps tracing behind firewalls.</p>
<p>Typical Usage:</p>
<p>itrace -i eth0 -d www.phenoelit.de</p>
<p>-v verbose</p>
<p>-n reverse lookup answering IPs (slow!)</p>
<p>-p x send x probes per hop (default=3)</p>
<p>-m x set TTL max to x (default=30)</p>
<p>-t x timeout after x seconds (default=3)</p>
<p>-i interface the normal eth0 stuff</p>
<p>-d destination Name or IP of destination</p> <h2>AUTHOR</h2>
<p>This manual page was written by Vince Mulhollon &lt;vlm@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
