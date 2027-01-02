---
title: "macipgw.conf(5)"
name: "macipgw-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-macipgw-conf/"
description: "macipgw – MacIP Gateway Daemon"
---

<p>macipgw – MacIP Gateway Daemon</p> <h2>Synopsis</h2>
<p>macipgw [-d debugclass] [-f configfile] [-n nameserver] [-u unprivileged-user] [-z zone] [network] [netmask]</p><p>macipgw [-v | -V]</p><h2>Description</h2>
<p><b>macipgw</b> provides IP connectivity for devices connected through an AppleTalk-only network, i.e. LocalTalk or Apple Remote Access (ARA). <b>macipgw</b> is normally started out of <i>/etc/rc</i>.</p>
<p>MacIP (formerly known as KIP) is a protocol that allows the encapsulation of IP packets in AppleTalk packets. <b>macipgw</b> registers itself as a MacIP gateway on the AppleTalk network and configures and brings up a tunnel interface (see <b><a href="/docs/linux/man/4-tun/">tun</a></b>(4)). It then forwards IP packets received from the AppleTalk network to the kernel through the tunnel interface. Likewise, IP packets received through the tunnel are forwarded to the AppleTalk device registered for the destination IP address.</p>
<p>Unlike other MacIP gateways, <b>macipgw</b> needs its own IP (sub-)net to operate, and does not use proxy-ARP for the addresses registered. The gateway will always use the first address in the network for the local address, i.e. 192.168.1.1 for the network 192.168.1.0/24.</p>
<p>If present, <b>macipgw</b> reads configuration options from the <i>macipgw.conf</i> file located in the sysconf path. Command line options will take precedence over configuration file options. See below for an example.</p>
<p><b>macipgw</b> will log operational messages through <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) under the facility <i>LOG_DAEMON</i>.</p> <h2>Options</h2>
<p><b>-d</b> <i>debugclass</i></p> <p>Specifies that the daemon should not fork, and that a trace of all actions be written to <i>stdout</i>. See the source code for useful values of debugclass.</p> <p><b>-f</b> <i>configfile</i></p> <p>Consult <i>configfile</i> instead of <i>macipgw.conf</i> for the configuration information.</p> <p><b>-n</b> <i>nameserver</i></p> <p>Specifies the IP address of a DNS name server the AppleTalk devices connected through the gateway should use.</p> <p><b>-u</b> <i>unprivileged-user</i></p> <p>Drop root privileges and change to user <i>unprivileged-user</i> after the server has started.</p> <p><b>-z</b> <i>zone</i></p> <p>Specifies that <b>macipgw</b> should register in <i>zone</i> instead of the default zone.</p> <p><b>-v</b> | <b>-V</b></p> <p>Show version information and exit.</p> <p><i>network</i></p> <p>Specifies the network number to use for the clients.</p> <p><i>netmask</i></p> <p>Specifies the netmask for the network.</p> <h2>Examples</h2> <h3>Example: macipgw invocation</h3>
<dl> 
 
<dd> <pre>macipgw -n 192.168.1.1 -z &quot;Remote Users&quot; 192.168.1.0 255.255.255.0
</pre> </dd>
</dl>
<p>Starts <b>macipgw</b>, assigning the Class C network 192.168.1.0 for devices connected through the gateway, specifying that the system <b>macipgw</b> is running on can be used as a name server, and that it should register in the zone Remote Users.</p> <h3>Example: macipgw.conf configuration file</h3>
<dl> 
 
<dd> <pre>[Global]
network = 192.168.151.0
netmask = 255.255.255.0
nameserver = 8.8.8.8
zone = My Zone
unprivileged user = foobar
</pre> </dd>
</dl> <h2>See Also</h2>
<p><a href="/docs/linux/man/4-tun/">tun</a>(4), <a href="/docs/linux/man/4-ip/">ip</a>(4), <a href="/docs/linux/man/8-atalkd/">atalkd</a>(8), <a href="/docs/linux/man/3-syslog/">syslog</a>(3), syslogd(8)</p> <h2>Bugs</h2>
<p>No information besides the log messages is available on which AppleTalk devices are using the gateway.</p> <h2>Author</h2>
<p>Stefan Bethke Stefan.Bethke@Hanse.DE (mailto:Stefan.Bethke@Hanse.DE)</p>
