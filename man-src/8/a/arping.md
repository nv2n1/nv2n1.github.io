---
title: "arping(8)"
name: "arping"
section: "8"
letter: "a"
url: "/docs/linux/man/8-arping/"
description: "arping – send ARP REQUEST to a neighbour host"
---

<p>arping – send ARP REQUEST to a neighbour host</p> <h2>SYNOPSIS</h2>
<pre><code>arping [-AbDfhqUV]
    [-c count]
    [-w deadline]
    [-i interval]
    [-s source]
    [-I interface] {destination}</code></pre><h2>DESCRIPTION</h2>
<p>Ping <i>destination</i> on device <i>interface</i> by ARP packets, using source address <i>source</i>.</p>
<p>arping supports IPv4 addresses only. For IPv6, see <b><a href="/docs/linux/man/8-ndisc6/">ndisc6</a></b>(8).</p> <h2>OPTIONS</h2>
<p><b>-A</b></p>
<p>The same as <b>-U</b>, but ARP REPLY packets used instead of ARP REQUEST.</p>
<p><b>-b</b></p>
<p>Send only MAC level broadcasts. Normally <b>arping</b> starts from sending broadcast, and switch to unicast after reply received.</p>
<p><b>-c </b><b></b><i>count</i></p>
<p>Stop after sending <i>count</i> ARP REQUEST packets. With <i>deadline</i> option, instead wait for <i>count</i> ARP REPLY packets, or until the timeout expires.</p>
<p><b>-D</b></p>
<p>Duplicate address detection mode (DAD). See RFC2131, 4.4.1. Returns 0, if DAD succeeded i.e. no replies are received.</p>
<p><b>-f</b></p>
<p>Finish after the first reply confirming that target is alive.</p>
<p><b>-I </b><b></b><i>interface</i></p>
<p>Name of network device where to send ARP REQUEST packets.</p>
<p><b>-h</b></p>
<p>Print help page and exit.</p>
<p><b>-q</b></p>
<p>Quiet output. Nothing is displayed.</p>
<p><b>-s </b><b></b><i>source</i></p>
<p>IP source address to use in ARP packets. If this option is absent, source address is:</p>
<p>• In DAD mode (with option <b>-D</b>) set to 0.0.0.0.</p>

<p>• In Unsolicited ARP mode (with options <b>-U</b> or <b>-A</b>) set to <i>destination</i>.</p>

<p>• Otherwise, it is calculated from routing tables.</p> <p><b>-U</b></p>
<p>Unsolicited ARP mode to update neighbours' ARP caches. No replies are expected.</p>
<p><b>-V</b></p>
<p>Print version of the program and exit.</p>
<p><b>-w </b><b></b><i>deadline</i></p>
<p>Specify a timeout, in seconds, before <b>arping</b> exits regardless of how many packets have been sent or received. If any replies are received, exit with status 0, otherwise status 1. When combined with the <i>count</i> option, exit with status 0 if <i>count</i> replies are received before the deadline expiration, otherwise status 1.</p>
<p><b>-i </b><b></b><i>interval</i></p>
<p>Specify an interval, in seconds, between packets.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ndisc6/">ndisc6</a></b>(8), <b><a href="/docs/linux/man/8-ping/">ping</a></b>(8), <b><a href="/docs/linux/man/8-clockdiff/">clockdiff</a></b>(8), <b><a href="/docs/linux/man/8-tracepath/">tracepath</a></b>(8).</p> <h2>AUTHOR</h2>
<p><b>arping</b> was written by Alexey Kuznetsov &lt;kuznet@ms2.inr.ac.ru&gt;.</p> <h2>SECURITY</h2>
<p><b>arping</b> requires CAP_NET_RAW capability to be executed. It is not recommended to be used as set-uid root, because it allows user to modify ARP caches of neighbour hosts.</p> <h2>AVAILABILITY</h2>
<p><b>arping</b> is part of <i>iputils</i> package.</p>
