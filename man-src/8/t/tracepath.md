---
title: "tracepath(8)"
name: "tracepath"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tracepath/"
description: "tracepath – traces path to a network host discovering MTU along this path"
---

<p>tracepath – traces path to a network host discovering MTU along this path</p> <h2>SYNOPSIS</h2>
<pre><code>tracepath [-4] [-6] [-n]
    [-b] [-l pktlen]
    [-m max_hops]
    [-p port] [-V] {destination}</code></pre><h2>DESCRIPTION</h2>
<p>It traces the network path to <i>destination</i> discovering MTU along this path. It uses UDP port <i>port</i> or some random port. It is similar to <b>traceroute</b>. However, it does not require superuser privileges and has no fancy options.</p>
<p><b>tracepath -6</b> is a good replacement for <b>traceroute6</b> and classic example of application of Linux error queues. The situation with IPv4 is worse, because commercial IP routers do not return enough information in ICMP error messages. Probably, it will change, when they are updated. For now it uses Van Jacobson's trick, sweeping a range of UDP ports to maintain trace history.</p> <h2>OPTIONS</h2>
<p><b>-4</b></p>
<p>Use IPv4 only.</p>
<p><b>-6</b></p>
<p>Use IPv6 only.</p>
<p><b>-n</b></p>
<p>Print primarily IP addresses numerically.</p>
<p><b>-b</b></p>
<p>Print both: Host names and IP addresses.</p>
<p><b>-l</b></p>
<p>Sets the initial packet length to <i>pktlen</i> instead of 65535 for <b>IPv4</b> or 128000 for <b>IPv6</b>.</p>
<p><b>-m</b></p>
<p>Set maximum hops (or maximum TTLs) to <i>max_hops</i> instead of 30.</p>
<p><b>-p</b></p>
<p>Sets the initial destination port to use.</p>
<p><b>-V</b></p>
<p>Print version and exit.</p> <h2>OUTPUT</h2> <pre>root@mops:~ # tracepath -6 3ffe:2400:0:109::2
 1?: [LOCALHOST]                              pmtu 1500
 1:  dust.inr.ac.ru                   0.411ms
 2:  dust.inr.ac.ru        asymm  1   0.390ms pmtu 1480
 2:  3ffe:2400:0:109::2               463.514ms reached
     Resume: pmtu 1480 hops 2 back 2
    </pre> <p>The first column shows the TTL of the probe, followed by colon. Usually the value of TTL is obtained from the reply from the network, but sometimes it does not contain the necessary information and we have to guess it. In this case the number is followed by ?.</p>
<p>The second column shows the network hop which replied to the probe. It is either the address of the router or the word [LOCALHOST], if the probe was not sent to the network.</p>
<p>The rest of the line shows miscellaneous information about the path to the corresponding network hop. It contains the value of RTT, and additionally it can show Path MTU when it changes. If the path is asymmetric or the probe finishes before it reaches the prescribed hop, the number of hops in return direction is shown next to the keyword &quot;asymm&quot;. This information is not reliable, e.g. the third line shows asymmetry of 1. This is because the first probe with TTL of 2 was rejected at the first hop due to Path MTU Discovery.</p>
<p>The last line summarizes information about all the paths to the destination. It shows detected Path MTU, amount of hops to the destination and our guess about the number of hops from the destination to us, which can be different when the path is asymmetric.</p> <h2>HANDLING ERRORS</h2>
<p>In case of errors <b>tracepath</b> prints short error code.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Output</b></td> <td><b>Code</b></td> <td><b>Meaning</b></td> </tr> <tr> <td><b>!A</b></td> <td><b>EACCES</b></td> <td><b>Communication administratively prohibited</b></td> </tr> <tr> <td><b>!H</b></td> <td><b>EHOSTUNREACH</b></td> <td><b>Destination host unreachable</b></td> </tr> <tr> <td><b>!N</b></td> <td><b>ENETUNREACH</b></td> <td><b>Destination network unreachable</b></td> </tr> <tr> <td><b>!P</b></td> <td><b>EPROTO</b></td> <td><b>Destination protocol unreachable</b></td> </tr> <tr> <td><b>pmtu N</b></td> <td><b>EMSGSIZE</b></td> <td><b>Message too long</b></td> </tr> <tr> <td><b>reached</b></td> <td><b>ECONNREFUSED</b></td> <td><b>Connection refused</b></td> </tr> <tr> <td><b> </b></td> <td><b>ETIMEDOUT</b></td> <td><b>Connection timed out</b></td> </tr> <tr> <td><b>NET ERROR N</b></td> <td><b> </b></td> <td><b>Any other error</b></td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-traceroute/">traceroute</a></b>(8), <b><a href="/docs/linux/man/8-traceroute6/">traceroute6</a></b>(8), <b><a href="/docs/linux/man/8-ping/">ping</a></b>(8).</p> <h2>AUTHOR</h2>
<p><b>tracepath</b> was written by Alexey Kuznetsov &lt;kuznet@ms2.inr.ac.ru&gt;.</p> <h2>SECURITY</h2>
<p>No security issues.</p>
<p>This lapidary deserves to be elaborated. <b>tracepath</b> is not a privileged program, unlike <b>traceroute</b>, <b>ping</b> and other beasts of their kind. <b>tracepath</b> may be executed by everyone who has enough access to the network to send UDP datagrams to the desired destination using the given port.</p> <h2>AVAILABILITY</h2>
<p><b>tracepath</b> is part of <i>iputils</i> package.</p>
