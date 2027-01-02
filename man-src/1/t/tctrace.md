---
title: "tctrace(1)"
name: "tctrace"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tctrace/"
description: "tctrace – similar to traceroute, yet uses TCP SYN packets"
---

<p>tctrace – similar to traceroute, yet uses TCP SYN packets</p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>tctrace</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p>TCtrace is like itrace a <a href="/docs/linux/man/1-traceroute/">traceroute</a>(1) brother - but it uses TCP SYN packets to trace.</p>
<p>This makes it possible for you to trace through firewalls if you know one TCP service that is allowed to pass from the outside.</p>
<p>Typical Usage:</p>
<p>tctrace -i eth0 -d www.phenoelit.de</p>
<p>-v verbose</p>
<p>-n reverse lookup answering IPs (slow!)</p>
<p>-p x send x probes per hop (default=3)</p>
<p>-m x set TTL max to x (default=30)</p>
<p>-t x timeout after x seconds (default=3)</p>
<p>-D x destination port x (default=80)</p>
<p>-S x source port x (default=1064)</p>
<p>-i interface the normal eth0 stuff</p>
<p>-d destination Name or IP of destination</p>
<p>Note there have been bugs reported on tctrace. It sometimes has a mind of its own.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Vince Mulhollon &lt;vlm@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
