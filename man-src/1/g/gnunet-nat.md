---
title: "gnunet-nat(1)"
name: "gnunet-nat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-nat/"
description: "gnunet-nat – interact with the NAT service"
---

<p><code>gnunet-nat</code> – interact with the NAT service</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-nat</code></td> <td>[<code>-b</code> <var>ADDRESS</var> | <code>--bind=</code><var>ADDRESS</var>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-e</code> <var>ADDRESS</var> | <code>--external=</code><var>ADDRESS</var>] [<code>-i</code> <var>ADDRESS</var> | <code>--in=</code><var>ADDRESS</var>] [<code>-r</code> <var>ADDRESS</var> | <code>--remote=</code><var>ADDRESS</var>] [<code>-S</code> <var>NAME</var> | <code>--section=</code><var>NAME</var>] [<code>-s</code> | <code>--stun</code>] [<code>-t</code> | <code>--tcp</code>] [<code>-u</code> | <code>--udp</code>] [<code>-W</code> | <code>--watch</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This tool allows testing various NAT traversal functions, as well as attempting auto-configuration.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-b</code> <var>ADDRESS</var> | <code>--bind=</code><var>ADDRESS</var></dt> 
<dd>Assume that the service is (locally) bound to ADDRESS.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-e</code> <var>ADDRESS</var> | <code>--external=</code><var>ADDRESS</var></dt> 
<dd>Assume that ADDRESS is the globally visible address of the peer.</dd> 
<dt><code>-i</code> <var>ADDRESS</var> | <code>--in=</code><var>ADDRESS</var></dt> 
<dd>Assuming we are listening at ADDRESS for connection reversal requests.</dd> 
<dt><code>-r</code> <var>ADDRESS</var> | <code>--remote=</code><var>ADDRESS</var></dt> 
<dd>Ask the peer at ADDRESS for connection reversal, using the local address for the target address of the reversal.</dd> 
<dt><code>-S</code> <var>NAME</var> | <code>--section=</code><var>NAME</var></dt> 
<dd>Name of section in configuration file to use for additional options.</dd> 
<dt><code>-s</code> | <code>--stun</code></dt> 
<dd>Enable processing of STUN requests. Will try to read UDP packets from the bind address and handle the packets if they are STUN packets. Will only work with UDP.</dd> 
<dt><code>-t</code> | <code>--tcp</code></dt> 
<dd>Use TCP.</dd> 
<dt><code>-u</code> | <code>--udp</code></dt> 
<dd>Use UDP.</dd> 
<dt><code>-W</code> | <code>--watch</code></dt> 
<dd>Watch for connection reversal requests.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Basic examples</h3>
<p><code># gnunet-nat -i 0.0.0.0:8080 -u</code></p>
<p>We are bound to &quot;0.0.0.0:8080&quot; on UDP and want to obtain all applicable IP addresses.</p>

<p><code># gnunet-nat -i '[::0]':8080 -t</code></p>
<p>We are bound to &quot;::0&quot; on port 8080 on TCP and want to obtain all applicable IP addresses.</p>

<p><code># gnunet-nat -i 127.0.0.1:8080 -u</code></p>
<p>We are bound to &quot;127.0.0.1:8080&quot; on UDP and want to obtain all applicable IP addresses:</p> <h3>ICMP-based NAT traversal</h3>
<p><code># gnunet-nat -Wt -i 192.168.178.12:8080</code></p>
<p>Watch for connection reversal request (you must be bound to NAT range or to wildcard, 0.0.0.0), only works for IPv4:</p>

<p><code># gnunet-nat -t -r 1.2.3.4:8080 -i 2.3.4.5:8080</code></p>

<p><code># gnunet-nat -t -r 1.2.3.4:8080 -i 0.0.0.0:8080</code></p>
<p>Initiate connection reversal request from peer at external IPv4 address 1.2.3.4, and let the kernel fill in whatever IPv4 address we happen to have:</p> <h3>Manual hole punching</h3>
<p><code># gnunet-nat -t -p AUTO:8080</code></p>
<p>Assume manually punched NAT, but determine external IP automatically:</p> <h3>STUN-based XXX:</h3>
<p><code># gnunet-nat FIXME -s</code></p>
<p>XXX</p> <h2>SEE ALSO</h2>
<p>gnunet-transport(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
