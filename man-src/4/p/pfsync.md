---
title: "pfsync(4)"
name: "pfsync"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pfsync/"
description: "pfsync – packet filter state table sychronisation interface"
---

<p><code>pfsync</code> – packet filter state table sychronisation interface</p> <h2>SYNOPSIS</h2>
<pre><code>device pfsync</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pfsync</code> interface is a pseudo-device which exposes certain changes to the state table used by pf(4). State changes can be viewed by invoking tcpdump(1) on the <code>pfsync</code> interface. If configured with a physical synchronisation interface, <code>pfsync</code> will also send state changes out on that interface, and insert state changes received on that interface from other systems into the state table.</p>
<p>By default, all local changes to the state table are exposed via <code>pfsync</code>. State changes from packets received by <code>pfsync</code> over the network are not rebroadcast. Updates to states created by a rule marked with the <var>no-sync</var> keyword are ignored by the <code>pfsync</code> interface (see pf.conf(5) for details).</p>
<p>The <code>pfsync</code> interface will attempt to collapse multiple state updates into a single packet where possible. The maximum number of times a single state can be updated before a <code>pfsync</code> packet will be sent out is controlled by the <var>maxupd</var> parameter to ifconfig (see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) and the example below for more details). The sending out of a <code>pfsync</code> packet will be delayed by a maximum of one second.</p> <h2>NETWORK SYNCHRONISATION</h2>
<p>States can be synchronised between two or more firewalls using this interface, by specifying a synchronisation interface using <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8). For example, the following command sets fxp0 as the synchronisation interface:</p> <pre># ifconfig pfsync0 syncdev fxp0</pre> <p>By default, state change messages are sent out on the synchronisation interface using IP multicast packets to the 224.0.0.240 group address. An alternative destination address for <code>pfsync</code> packets can be specified using the <code>syncpeer</code> keyword. This can be used in combination with ipsec(4) to protect the synchronisation traffic. In such a configuration, the syncdev should be set to the enc(4) interface, as this is where the traffic arrives when it is decapsulated, e.g.:</p> <pre># ifconfig pfsync0 syncpeer 10.0.0.2 syncdev enc0</pre> <p>It is important that the pfsync traffic be well secured as there is no authentication on the protocol and it would be trivial to spoof packets which create states, bypassing the pf ruleset. Either run the pfsync protocol on a trusted network - ideally a network dedicated to pfsync messages such as a crossover cable between two firewalls, or specify a peer address and protect the traffic with ipsec(4).</p>
<p><code>pfsync</code> has the following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) tunables:</p>
<dl> 
<dt><var>net.pfsync.carp_demotion_factor</var></dt> 
<dd>Value added to <var>net.inet.carp.demotion</var> while <code>pfsync</code> tries to perform its bulk update. See carp(4) for more information. Default value is 240.</dd> 
<dt><var>net.pfsync.pfsync_buckets</var></dt> 
<dd>The number of <code>pfsync</code> buckets. This affects the performance and memory tradeoff. Defaults to twice the number of CPUs. Change only if benchmarks show this helps on your workload.</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>pfsync</code> and carp(4) can be used together to provide automatic failover of a pair of firewalls configured in parallel. One firewall will handle all traffic until it dies, is shut down, or is manually demoted, at which point the second firewall will take over automatically.</p>
<p>Both firewalls in this example have three <a href="/docs/linux/man/4-sis/">sis</a>(4) interfaces. sis0 is the external interface, on the 10.0.0.0/24 subnet; sis1 is the internal interface, on the 192.168.0.0/24 subnet; and sis2 is the <code>pfsync</code> interface, using the 192.168.254.0/24 subnet. A crossover cable connects the two firewalls via their sis2 interfaces. On all three interfaces, firewall A uses the .254 address, while firewall B uses .253. The interfaces are configured as follows (firewall A unless otherwise indicated):</p>
<p>Interfaces configuration in /etc/rc.conf:</p> <pre>network_interfaces=&quot;lo0 sis0 sis1 sis2&quot;
ifconfig_sis0=&quot;10.0.0.254/24&quot;
ifconfig_sis0_alias0=&quot;inet 10.0.0.1/24 vhid 1 pass foo&quot;
ifconfig_sis1=&quot;192.168.0.254/24&quot;
ifconfig_sis1_alias0=&quot;inet 192.168.0.1/24 vhid 2 pass bar&quot;
ifconfig_sis2=&quot;192.168.254.254/24&quot;
pfsync_enable=&quot;YES&quot;
pfsync_syncdev=&quot;sis2&quot;</pre> <p>pf(4) must also be configured to allow <code>pfsync</code> and carp(4) traffic through. The following should be added to the top of /etc/pf.conf:</p> <pre>pass quick on { sis2 } proto pfsync keep state (no-sync)
pass on { sis0 sis1 } proto carp keep state (no-sync)</pre> <p>It is preferable that one firewall handle the forwarding of all the traffic, therefore the <var>advskew</var> on the backup firewall's carp(4) vhids should be set to something higher than the primary's. For example, if firewall B is the backup, its carp1 configuration would look like this:</p> <pre>ifconfig_sis1_alias0=&quot;inet 192.168.0.1/24 vhid 2 pass bar advskew 100&quot;</pre> <p>The following must also be added to /etc/sysctl.conf:</p> <pre>net.inet.carp.preempt=1</pre> <h2>SEE ALSO</h2>
<p>tcpdump(1), bpf(4), carp(4), enc(4), inet(4), inet6(4), ipsec(4), netintro(4), pf(4), pf.conf(5), <a href="/docs/linux/man/5-protocols/">protocols</a>(5), rc.conf(5), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>pfsync</code> device first appeared in OpenBSD 3.3. It was first imported to FreeBSD 5.3.</p>
<p>The <code>pfsync</code> protocol and kernel implementation were significantly modified in FreeBSD 9.0. The newer protocol is not compatible with older one and will not interoperate with it.</p>
