---
title: "mac_portacl(4)"
name: "mac_portacl"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mac_portacl/"
description: "mac_portacl – network port access control policy"
---

<p><code>mac_portacl</code> – network port access control policy</p> <h2>SYNOPSIS</h2>
<p>To compile the port access control policy into your kernel, place the following lines in your kernel configuration file:</p><p>options MAC options MAC_PORTACL</p><p>Alternately, to load the port access control policy module at boot time, place the following line in your kernel configuration file:</p><p>options MAC</p><p>and in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><p>mac_portacl_load="YES"</p><h2>DESCRIPTION</h2>
<p>The <code>mac_portacl</code> policy allows administrators to administratively limit binding to local UDP and TCP ports via the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface.</p>
<p>In order to enable the <code>mac_portacl</code> policy, MAC policy must be enforced on sockets (see mac(4)), and the port(s) protected by <code>mac_portacl</code> must not be included in the range specified by the <var>net.inet.ip.portrange.reservedlow</var> and <var>net.inet.ip.portrange.reservedhigh</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIBs.</p>
<p>The <code>mac_portacl</code> policy only affects ports explicitly bound by a user process (either for a listen/outgoing TCP socket, or a send/receive UDP socket). This policy will not limit ports bound implicitly for outgoing connections where the process has not explicitly selected a port: these are automatically selected by the IP stack.</p>
<p>When <code>mac_portacl</code> is enabled, it will control binding access to ports up to the port number set in the <var>security.mac.portacl.port_high</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable. By default, all attempts to bind to <code>mac_portacl</code> controlled ports will fail if not explicitly allowed by the port access control list, though binding by the superuser will be allowed, if the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>security.mac.portacl.suser_exempt</var> is set to a non-zero value.</p> <h3>Runtime Configuration</h3>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIBs are available for fine-tuning the enforcement of this MAC policy. All <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables, except <var>security.mac.portacl.rules</var>, can also be set as loader(8) tunables in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>security.mac.portacl.enabled</var></dt> 
<dd>Enforce the <code>mac_portacl</code> policy. (Default: 1).</dd> 
<dt><var>security.mac.portacl.port_high</var></dt> 
<dd>The highest port number <code>mac_portacl</code> will enforce rules for. (Default: 1023).</dd> 
<dt><var>security.mac.portacl.rules</var></dt> 
<dd>The port access control list is specified in the following format:  <p><var>idtype</var>:<var>id</var>:<var>protocol</var>:<var>port</var>[,<var>idtype</var>:<var>id</var>:<var>protocol</var>:<var>port</var>,<var>...</var>]</p> <dl> 
<dt><var>idtype</var></dt> 
<dd>Describes the type of subject match to be performed. Either <code>uid</code> for user ID matching, or <code>gid</code> for group ID matching.</dd> 
<dt><var>id</var></dt> 
<dd>The user or group ID (depending on <var>idtype</var>) allowed to bind to the specified port. <p>NOTE: User and group names are not valid; only the actual ID numbers may be used.</p> </dd> 
<dt><var>protocol</var></dt> 
<dd>Describes which protocol this entry applies to. Either <code>tcp</code> or <code>udp</code> are supported.</dd> 
<dt><var>port</var></dt> 
<dd>Describes which port this entry applies to. <p>NOTE: MAC security policies may not override other security system policies by allowing accesses that they may deny, such as <var>net.inet.ip.portrange.reservedlow /</var> <var>net.inet.ip.portrange.reservedhigh</var>.</p> If the specified port falls within the range specified, the <code>mac_portacl</code> entry will not function (i.e., even the specified user/group may not be able to bind to the specified port).</dd> </dl> </dd> 
<dt><var>security.mac.portacl.suser_exempt</var></dt> 
<dd>Allow superuser (i.e., root) to bind to all <code>mac_portacl</code> protected ports, even if the port access control list does not explicitly allow this. (Default: 1).</dd> 
<dt><var>security.mac.portacl.autoport_exempt</var></dt> 
<dd>Allow applications to use automatic binding to port 0. Applications use port 0 as a request for automatic port allocation when binding an IP address to a socket. This tunable will exempt port 0 allocation from rule checking. (Default: 1).</dd>
</dl> <h2>SEE ALSO</h2>
<p>mac(3), ip(4), mac_biba(4), mac_bsdextended(4), mac_ifoff(4), mac_mls(4), mac_none(4), mac_partition(4), mac_seeotheruids(4), mac_test(4), mac(9)</p> <h2>HISTORY</h2>
<p>MAC first appeared in FreeBSD 5.0 and <code>mac_portacl</code> first appeared in FreeBSD 5.1.</p> <h2>AUTHORS</h2>
<p>This software was contributed to the FreeBSD Project by NAI Labs, the Security Research Division of Network Associates Inc. under DARPA/SPAWAR contract N66001-01-C-8035 (“CBOSS”), as part of the DARPA CHATS research program.</p>
