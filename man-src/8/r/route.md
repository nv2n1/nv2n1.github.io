---
title: "route(8)"
name: "route"
section: "8"
letter: "r"
url: "/docs/linux/man/8-route/"
description: "route – show / manipulate the IP routing table"
---

<p>route – show / manipulate the IP routing table</p> <h2>SYNOPSIS</h2>
<p>route [-CFvnNee] [-A family |-4|-6]</p><dl> 
<dt><b>route</b></dt> 
<dd>[<b>-v</b>] [<b>-A</b> family |<b>-4</b>|<b>-6</b>] <b>add</b> [<b>-net</b>|<b>-host</b>] <i>target</i> [<b>netmask</b> <i>Nm</i>] [<b>gw</b> <i>Gw</i>] [<b>metric</b> <i>N</i>] [<b>mss</b> <i>M</i>] [<b>window</b> <i>W</i>] [<b>irtt</b> <i>I</i>] [<b>reject</b>] [<b>mod</b>] [<b>dyn</b>] [<b>reinstate</b>] [[<b>dev</b>] <i>If</i>]</dd> 
<dt><b>route</b></dt> 
<dd>[<b>-v</b>] [<b>-A</b> <i>family</i> |<b>-4</b>|<b>-6</b>] <b>del</b> [<b>-net</b>|<b>-host</b>] <i>target</i> [<b>gw</b> <i>Gw</i>] [<b>netmask</b> <i>Nm</i>] [<b>metric</b> <i>M</i>] [[<b>dev</b>] <i>If</i>]</dd> 
<dt><b>route</b></dt> 
<dd>[<b>-V</b>] [<b>--version</b>] [<b>-h</b>] [<b>--help</b>]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>Route</b> manipulates the kernel's IP routing tables. Its primary use is to set up static routes to specific hosts or networks via an interface after it has been configured with the <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8) program.</p>
<p>When the <b>add</b> or <b>del</b> options are used, <b>route</b> modifies the routing tables. Without these options, <b>route</b> displays the current contents of the routing tables.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A </b><i>family</i></dt> 
<dd>use the specified address family (eg `inet'). Use <b>route --help</b> for a full list. You can use <b>-6</b> as an alias for <b>--inet6</b> and <b>-4</b> as an alias for <b>-A inet</b>  </dd> 
<dt><b>-F</b></dt> 
<dd>operate on the kernel's FIB (Forwarding Information Base) routing table. This is the default.</dd> 
<dt><b>-C</b></dt> 
<dd>operate on the kernel's routing cache.</dd> 
<dt><b>-v</b></dt> 
<dd>select verbose operation.</dd> 
<dt><b>-n</b></dt> 
<dd>show numerical addresses instead of trying to determine symbolic host names. This is useful if you are trying to determine why the route to your nameserver has vanished.</dd> 
<dt><b>-e</b></dt> 
<dd>use <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8)-format for displaying the routing table. <b>-ee</b> will generate a very long line with all parameters from the routing table.</dd> 
<dt><b>del</b></dt> 
<dd>delete a route.</dd> 
<dt><b>add</b></dt> 
<dd>add a new route.</dd> 
<dt><i>target</i></dt> 
<dd>the destination network or host. You can provide an addresses or symbolic network or host name. Optionally you can use <b>/</b><i>prefixlen</i> notation instead of using the <b>netmask</b> option.</dd> 
<dt><b>-net</b></dt> 
<dd>the <i>target</i> is a network.</dd> 
<dt><b>-host</b></dt> 
<dd>the <i>target</i> is a host.</dd> 
<dt><b>netmask </b><i>NM</i></dt> 
<dd>when adding a network route, the netmask to be used.</dd> 
<dt><b>gw </b><i>GW</i></dt> 
<dd>route packets via a gateway. <br/> <b>NOTE:</b> The specified gateway must be reachable first. This usually means that you have to set up a static route to the gateway beforehand. If you specify the address of one of your local interfaces, it will be used to decide about the interface to which the packets should be routed to. This is a BSDism compatibility hack.</dd> 
<dt><b>metric </b><i>M</i></dt> 
<dd>set the metric field in the routing table (used by routing daemons) to <i>M</i>. If this option is not specified the metric for inet6 (IPv6) address family defaults to '1', for inet (IPv4) it defaults to '0'. You should always specify an explicit metric value to not rely on those defaults - they also differ from iproute2.</dd> 
<dt><b>mss </b><i>M</i></dt> 
<dd>sets MTU (Maximum Transmission Unit) of the route to <i>M</i> bytes. Note that the current implementation of the route command does not allow the option to set the Maximum Segment Size (MSS).</dd> 
<dt><b>window </b><i>W</i></dt> 
<dd>set the TCP window size for connections over this route to <i>W</i> bytes. This is typically only used on AX.25 networks and with drivers unable to handle back to back frames.</dd> 
<dt><b>irtt </b><i>I</i></dt> 
<dd>set the initial round trip time (irtt) for TCP connections over this route to <i>I</i> milliseconds (1-12000). This is typically only used on AX.25 networks. If omitted the RFC 1122 default of 300ms is used.</dd> 
<dt><b>reject</b></dt> 
<dd>install a blocking route, which will force a route lookup to fail. This is for example used to mask out networks before using the default route. This is NOT for firewalling.</dd> 
<dt><b>mod, dyn, reinstate</b></dt> 
<dd>install a dynamic or modified route. These flags are for diagnostic purposes, and are generally only set by routing daemons.</dd> 
<dt><b>dev </b><i>If</i></dt> 
<dd>force the route to be associated with the specified device, as the kernel will otherwise try to determine the device on its own (by checking already existing routes and device specifications, and where the route is added to). In most normal networks you won't need this. <p>If <b>dev </b><i>If</i> is the last option on the command line, the word <b>dev</b> may be omitted, as it's the default. Otherwise the order of the route modifiers (<b>metric netmask gw dev</b>) doesn't matter.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>route add -net 127.0.0.0 netmask 255.0.0.0 metric 1024 dev lo</b></dt> 
<dd>adds the normal loopback entry, using netmask 255.0.0.0 and associated with the &quot;lo&quot; device (assuming this device was previously set up correctly with <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8)).  </dd> 
<dt><b>route add -net 192.56.76.0 netmask 255.255.255.0 metric 1024 dev eth0</b></dt> 
<dd>adds a route to the local network 192.56.76.x via &quot;eth0&quot;. The word &quot;dev&quot; can be omitted here.  </dd> 
<dt><b>route del default</b></dt> 
<dd>deletes the current default route, which is labeled &quot;default&quot; or 0.0.0.0 in the destination field of the current routing table.  </dd> 
<dt><b>route del -net 192.56.76.0 netmask 255.255.255.0</b></dt> 
<dd>deletes the route. Since the Linux routing kernel uses classless addressing, you pretty much always have to specify the netmask that is same as as seen in 'route -n' listing.  </dd> 
<dt><b>route add default gw mango</b></dt> 
<dd>adds a default route (which will be used if no other route matches). All packets using this route will be gatewayed through the address of a node named &quot;mango&quot;. The device which will actually be used for that route depends on how we can reach &quot;mango&quot; - &quot;mango&quot; must be on directly reachable route.  </dd> 
<dt><b>route add mango sl0</b></dt> 
<dd>Adds the route to the host named &quot;mango&quot; via the SLIP interface (assuming that &quot;mango&quot; is the SLIP host).  </dd> 
<dt><b>route add -net 192.57.66.0 netmask 255.255.255.0 gw mango</b></dt> 
<dd>This command adds the net &quot;192.57.66.x&quot; to be gatewayed through the former route to the SLIP interface.  </dd> 
<dt><b>route add -net 224.0.0.0 netmask 240.0.0.0 dev eth0</b></dt> 
<dd>This is an obscure one documented so people know how to do it. This sets all of the class D (multicast) IP routes to go via &quot;eth0&quot;. This is the correct normal configuration line with a multicasting kernel.  </dd> 
<dt><b>route add -net 10.0.0.0 netmask 255.0.0.0 metric 1024 reject</b></dt> 
<dd>This installs a rejecting route for the private network &quot;10.x.x.x.&quot;  </dd> 
<dt><b>route -6 add 2001:0002::/48 metric 1 dev eth0</b></dt> 
<dd>This adds a IPv6 route with the specified metric to be directly reachable via eth0.  </dd>
</dl> <h2>OUTPUT</h2>
<p>The output of the kernel routing table is organized in the following columns</p>
<dl> 
<dt><b>Destination</b></dt> 
<dd>The destination network or destination host.</dd> 
<dt><b>Gateway</b></dt> 
<dd>The gateway address or '*' if none set.</dd> 
<dt><b>Genmask</b></dt> 
<dd>The netmask for the destination net; '255.255.255.255' for a host destination and '0.0.0.0' for the <b>default</b> route.</dd> 
<dt><b>Flags</b></dt> 
<dd>Possible flags include <br/> <b>U</b> (route is <b>up</b>) <br/> <b>H</b> (target is a <b>host</b>) <br/> <b>G</b> (use <b>gateway</b>) <br/> <b>R</b> (<b>reinstate</b> route for dynamic routing) <br/> <b>D</b> (<b>dynamically</b> installed by daemon or redirect) <br/> <b>M</b> (<b>modified</b> from routing daemon or redirect) <br/> <b>A</b> (installed by <b>addrconf</b>) <br/> <b>C</b> (<b>cache</b> entry) <br/> <b>!</b> (<b>reject</b> route)</dd> 
<dt><b>Metric</b></dt> 
<dd>The 'distance' to the target (usually counted in hops).</dd> 
<dt><b>Ref</b></dt> 
<dd>Number of references to this route. (Not used in the Linux kernel.)</dd> 
<dt><b>Use</b></dt> 
<dd>Count of lookups for the route. Depending on the use of -F and -C this will be either route cache misses (-F) or hits (-C).</dd> 
<dt><b>Iface</b></dt> 
<dd>Interface to which packets for this route will be sent.</dd> 
<dt><b>MSS</b></dt> 
<dd>Default maximum segment size for TCP connections over this route.</dd> 
<dt><b>Window</b></dt> 
<dd>Default window size for TCP connections over this route.</dd> 
<dt><b>irtt</b></dt> 
<dd>Initial RTT (Round Trip Time). The kernel uses this to guess about the best TCP protocol parameters without waiting on (possibly slow) answers.</dd> 
<dt><b>HH (cached only)</b></dt> 
<dd>The number of ARP entries and cached routes that refer to the hardware header cache for the cached route. This will be -1 if a hardware address is not needed for the interface of the cached route (e.g. lo).</dd> 
<dt><b>Arp (cached only)</b></dt> 
<dd>Whether or not the hardware address for the cached route is up to date.</dd>
</dl> <h2>FILES</h2>
<p><i>/proc/net/ipv6_route</i> <br/> <i>/proc/net/route</i> <br/> <i>/proc/net/rt_cache</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-ethers/">ethers</a></b>(5), <b><a href="/docs/linux/man/8-arp/">arp</a></b>(8), <b><a href="/docs/linux/man/8-rarp/">rarp</a></b>(8), <b><a href="/docs/linux/man/8-route/">route</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8)</p> <h2>HISTORY</h2>
<p><b>Route</b> for Linux was originally written by Fred N. van Kempen, &lt;waltje@uwalt.nl.mugnet.org&gt; and then modified by Johannes Stille and Linus Torvalds for pl15. Alan Cox added the mss and window options for Linux 1.1.22. irtt support and merged with netstat from Bernd Eckenfels.</p> <h2>AUTHOR</h2>
<p>Currently maintained by Phil Blundell &lt;Philip.Blundell@pobox.com&gt; and Bernd Eckenfels &lt;net-tools@lina.inka.de&gt;.</p>
