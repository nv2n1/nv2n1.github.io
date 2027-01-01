---
title: "carp(4)"
name: "carp"
section: "4"
letter: "c"
url: "/docs/linux/man/4-carp/"
description: "carp – Common Address Redundancy Protocol"
---

<p><code>carp</code> – Common Address Redundancy Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>device carp</code></pre><h2>DESCRIPTION</h2>
<p>The CARP allows multiple hosts on the same local network to share a set of IPv4 and/or IPv6 addresses. Its primary purpose is to ensure that these addresses are always available.</p>
<p>To use <code>carp</code>, the administrator needs to configure at a minimum a common virtual host ID (vhid), and attach at least one IP address to this vhid on each machine which is to take part in the virtual group. Additional parameters can also be set on a per-vhid basis: <code>advbase</code> and <code>advskew</code>, which are used to control how frequently the host sends advertisements when it is the master for a virtual host, and <code>pass</code> which is used to authenticate <code>carp</code> advertisements. The <code>advbase</code> parameter stands for “advertisement base”. It is measured in seconds and specifies the base of the advertisement interval. The <code>advskew</code> parameter stands for “advertisement skew”. It is measured in 1/256 of seconds. It is added to the base advertisement interval to make one host advertise a bit slower that the other does. Both <code>advbase</code> and <code>advskew</code> are put inside CARP advertisements. These values can be configured using <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), or through the <code>SIOCSVH</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2).</p>
<p>CARP virtual hosts can be configured on multicast-capable interfaces: Ethernet, layer 2 VLAN, FDDI and Token Ring. An arbitrary number of virtual host IDs can be configured on an interface. An arbitrary number of IPv4 or IPv6 addresses can be attached to a particular vhid. It is important that all hosts participating in a vhid have the same list of prefixes configured on the vhid, since all the prefixes are included in the cryptographic checksum supplied in each advertisement. Multiple vhids running on one interface participate in master/backup elections independently.</p>
<p>Additionally, there are a number of global parameters which can be set using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8):</p>
<dl> 
<dt><var>net.inet.carp.allow</var></dt> 
<dd>Allow <code>carp</code> operation. When disabled, virtual hosts remain in initial state, neither sending nor receiving announcements or traffic. Enabled by default.</dd> 
<dt><var>net.inet.carp.preempt</var></dt> 
<dd>Allow virtual hosts to preempt each other. When enabled, a vhid in a backup state would preempt a master that is announcing itself with a lower advskew. Disabled by default.</dd> 
<dt><var>net.inet.carp.dscp</var></dt> 
<dd>DSCP value in carp packet. Valid Values are 0 to 63. A value of 4 is equivalent to the old standard of TOS LOW_DELAY. TOS values were deprecated and replaced by DSCP in 1998. The default value is 56 (CS7/Network Control).</dd> 
<dt><var>net.inet.carp.log</var></dt> 
<dd>Determines what events relating to <code>carp</code> vhids are logged. A value of 0 disables any logging. A value of 1 enables logging state changes of <code>carp</code> vhids. Values above 1 enable logging of bad <code>carp</code> packets. The default value is 1.</dd> 
<dt><var>net.inet.carp.demotion</var></dt> 
<dd>This value shows the current level of CARP demotion. The value is added to the actual advskew sent in announcements for all vhids. During normal system operation the demotion factor is zero. However, problematic conditions raise its level: when <code>carp</code> experiences problem with sending announcements, when an interface running a vhid goes down, or while the pfsync(4) interface is not synchronized. The demotion factor can be adjusted writing to the sysctl oid. The signed value supplied to the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) command is added to current demotion factor. This allows to control <code>carp</code> behaviour depending on some external conditions, for example on the status of some daemon utility.</dd> 
<dt><var>net.inet.carp.ifdown_demotion_factor</var></dt> 
<dd>This value is added to <var>net.inet.carp.demotion</var> when an interface running a vhid goes down. The default value is 240 (the maximum advskew value).</dd> 
<dt><var>net.inet.carp.senderr_demotion_factor</var></dt> 
<dd>This value is added to <var>net.inet.carp.demotion</var> when <code>carp</code> experiences errors sending its announcements. The default value is 240 (the maximum advskew value).</dd>
</dl> <h2>STATE CHANGE NOTIFICATIONS</h2>
<p>Sometimes it is useful to get notified about <code>carp</code> status change events. This can be accomplished by using devd(8) hooks. Master/slave events are signalled under system <code>CARP</code>. The subsystem specifies the vhid and name of the interface where the master/slave event occurred. The type of the message displays the new state of the vhid. Please see devd.conf(5) and the EXAMPLES section for more information.</p> <h2>EXAMPLES</h2>
<p>For firewalls and routers with multiple interfaces, it is desirable to failover all of the addresses running <code>carp</code> together, when one of the physical interfaces goes down. This is achieved by the use of the preempt option. Enable it on both hosts A and B:</p>

<p><code>sysctl net.inet.carp.preempt=1</code></p>
<p>Assume that host A is the preferred master and we are running the 192.168.1.0/24 prefix on em0 and 192.168.2.0/24 on em1. This is the setup for host A (advskew is above 0 so it could be overwritten in the emergency situation from the other host):</p> <pre>ifconfig em0 vhid 1 advskew 100 pass mekmitasdigoat 192.168.1.1/24
ifconfig em1 vhid 2 advskew 100 pass mekmitasdigoat 192.168.2.1/24</pre> <p>The setup for host B is identical, but it has a higher <code>advskew</code>:</p> <pre>ifconfig em0 vhid 1 advskew 200 pass mekmitasdigoat 192.168.1.1/24
ifconfig em1 vhid 2 advskew 200 pass mekmitasdigoat 192.168.2.1/24</pre> <p>When one of the physical interfaces of host A fails, <code>advskew</code> is demoted to a configured value on all its <code>carp</code> vhids. Due to the preempt option, host B would start announcing itself, and thus preempt host A on both interfaces instead of just the failed one.</p>
<p>Processing of <code>carp</code> status change events can be set up by using the following devd.conf rule:</p> <pre>notify 0 {
	match &quot;system&quot;          &quot;CARP&quot;;
	match &quot;subsystem&quot;       &quot;[0-9]+@[0-9a-z]+&quot;;
	match &quot;type&quot;            &quot;(MASTER|BACKUP)&quot;;
	action &quot;/root/carpcontrol.sh $subsystem $type&quot;;
};</pre> <p>To see <code>carp</code> packets decoded in tcpdump(1) output, one needs to specify the <code>-T</code> <var>carp</var> option, otherwise tcpdump(1) will interpret them as VRRP packets:</p> <pre>tcpdump -npi vlan0 -T carp</pre> <h2>SEE ALSO</h2>
<p>tcpdump(1), inet(4), pfsync(4), devd.conf(5), rc.conf(5), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>carp</code> device first appeared in OpenBSD 3.5. The <code>carp</code> device was imported into FreeBSD 5.4. In FreeBSD 10.0, <code>carp</code> was significantly rewritten, and is no longer a pseudo-interface.</p>
