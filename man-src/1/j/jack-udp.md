---
title: "jack-udp(1)"
name: "jack-udp"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack-udp/"
description: "jack-udp – JACK UDP Transport Client"
---

<p>jack-udp – JACK UDP Transport Client</p> <h2>SYNOPSIS</h2>
<pre><code>jack-udp [options] send|recv</code></pre><h2>OPTIONS</h2>
<p><b>-b</b> : Set the ring buffer size in frames (default=4096). <b>-c</b> : Set the client name (default=jack-udp-PID). <b>-n</b> : Set the number of channels, and therefore the number of JACK ports (default=2). <b>-p</b> : Set the port number (default=57160). <b>-r</b> : The remote host name, for use in send mode (default=&quot;127.0.0.1&quot;).</p> <h2>DESCRIPTION</h2>
<p>jack-udp is a UDP audio transport mechansim for JACK. The send mode reads signals from a set of JACK input ports and sends UDP packets to the indicated port at the indicated host at a rate determined by the local JACK daemon. The recv mode reads incoming packets at the indi- cated port and writes the incoming data to a set of JACK output ports at a rate that is determined by the local JACK daemon.</p>
<p>This transport mechanism is unreliable. Both send and recv clients will report buffer overflow and underflow occurences, and recv clients will report dropped and out-of-order packets, and shutdown on channel mismatch packets. In practice this mechanism can be made highly reli- able over local networks.</p>
<p>jack-udp implements no connection logic, use jack-plumbing(1) instead.</p> <h2>EXAMPLE</h2> <pre>192.0.0.1:~$ jack-udp -r 192.0.0.2 send
192.0.0.2:~$ jack-udp recv</pre> <h2>AUTHOR</h2>
<p>Rohan Drape http://rd.slavepianos.org/</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-jackd/">jackd</a>(1)</p> <h2>AUTHOR</h2>
<p><b>Rohan Drape</b> &lt;rd@slavepianos.org&gt;</p>
<p>Author.</p>
