---
title: "gnunet-vpn(1)"
name: "gnunet-vpn"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-vpn/"
description: "gnunet-vpn – manually setup a GNUnet VPN tunnel"
---

<p><code>gnunet-vpn</code> – manually setup a GNUnet VPN tunnel</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-vpn</code></td> <td>[<code>-4</code> | <code>--ipv4</code>] [<code>-6</code> | <code>--ipv6</code>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-d</code> <var>TIME</var> | <code>--duration</code> <var>TIME</var>] [<code>-h</code> | <code>--help</code>] [<code>-i</code> <var>IP</var> | <code>--ip</code> <var>IP</var>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-p</code> <var>PEERID</var> | <code>--peer=</code><var>PEERID</var>] [<code>-s</code> <var>NAME</var> | <code>--service=</code><var>NAME</var>] [<code>-t</code> | <code>--tcp</code>] [<code>-u</code> | <code>--udp</code>] [<code>-V</code> | <code>--verbose</code>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-vpn</code> can be used to manually setup a VPN tunnel via the GNUnet network. There are two main types of tunnels. Tunnels to an exit node which routes the traffic to the global Internet, and tunnels to a node that runs a service only within GNUnet. Depending on the type of tunnel, gnunet-vpn takes different options. The <code>-i</code> option is required for tunnels to an exit node, whereas the <code>-p</code> and <code>-s</code> options in conjunction with either <code>-u</code> or <code>-t</code> are required for tunnels to services. For exit tunnels, both UDP and TCP traffic will be redirected. For service tunnels, either UDP (<code>-u</code>) or TCP (<code>-t</code>) traffic will be redirected. The tool will display the IP address for this end of the tunnel. The address can be displayed as soon as it has been allocated, or only after (<code>-a</code>) the tunnel has been created.</p>
<dl> 
<dt><code>-4</code> | <code>--ipv4</code></dt> 
<dd>Desired IP address on this end of the tunnel should be an IPv4 address.</dd> 
<dt><code>-6</code> | <code>--ipv6</code></dt> 
<dd>Desired IP address on this end of the tunnel should be an IPv6 address.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-d</code> <var>TIME</var> | <code>--duration</code> <var>TIME</var></dt> 
<dd>The mapping should be established for TIME. The value given must be a number followed by a space and a time unit, for example &quot;500 ms&quot;. Note that the quotes are required on the shell. The default value is 5 minutes.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-i</code> <var>IP</var> | <code>--ip</code> <var>IP</var></dt> 
<dd>Tunnel should be to an exit node and connect to the given IPv4 or IPv6 IP address. Note that you can specify an IPv6 address as the target here, even in combination with &quot;-4&quot; (4to6) and similarly you can specify an IPv4 address in combination with &quot;-6&quot; (6to4).</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-p</code> <var>PEERID</var> | <code>--peer=</code><var>PEERID</var></dt> 
<dd>Name of the peer offering the service to connect to. Cannot be used in conjunction with <code>-i</code>, requires <code>-s</code>.</dd> 
<dt><code>-s</code> <var>NAME</var> | <code>--service=</code><var>NAME</var></dt> 
<dd>Name of the service running on the target peer. Cannot be used in conjunction with <code>-i</code>, requires <code>-p</code>.</dd> 
<dt><code>-t</code> | <code>--tcp</code></dt> 
<dd>Service runs TCP. Either <code>-t</code> or <code>-u</code> must be specified when using <code>-s</code>.</dd> 
<dt><code>-u</code> | <code>--udp</code></dt> 
<dd>Service runs UDP. Either <code>-t</code> or <code>-u</code> must be specified when using <code>-s</code>.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>Be verbose.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-setup(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
