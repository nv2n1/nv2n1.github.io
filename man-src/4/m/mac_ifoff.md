---
title: "mac_ifoff(4)"
name: "mac_ifoff"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mac_ifoff/"
description: "mac_ifoff – interface silencing policy"
---

<p><code>mac_ifoff</code> – interface silencing policy</p> <h2>SYNOPSIS</h2>
<p>To compile the interface silencing policy into your kernel, place the following lines in your kernel configuration file:</p><p>options MAC options MAC_IFOFF</p><p>Alternately, to load the interface silencing policy module at boot time, place the following line in your kernel configuration file:</p><p>options MAC</p><p>and in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mac_ifoff_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mac_ifoff</code> interface silencing module allows administrators to enable and disable incoming and outgoing data flow on system network interfaces via the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface.</p>
<p>To disable network traffic over the loopback (lo(4)) interface, set the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) OID <var>security.mac.ifoff.lo_enabled</var> to 0 (default 1).</p>
<p>To enable network traffic over other interfaces, set the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) OID <var>security.mac.ifoff.other_enabled</var> to 1 (default 0).</p>
<p>To allow BPF traffic to be received, even while other traffic is disabled, set the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) OID <var>security.mac.ifoff.bpfrecv_enabled</var> to 1 (default 0).</p> <h3>Label Format</h3>
<p>No labels are defined.</p> <h2>SEE ALSO</h2>
<p>mac(4), mac_bsdextended(4), mac_lomac(4), mac_mls(4), mac_none(4), mac_partition(4), mac_portacl(4), mac_seeotheruids(4), mac_test(4), mac(9)</p> <h2>HISTORY</h2>
<p>The <code>mac_ifoff</code> policy module first appeared in FreeBSD 5.0 and was developed by the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>This software was contributed to the FreeBSD Project by Network Associates Labs, the Security Research Division of Network Associates Inc. under DARPA/SPAWAR contract N66001-01-C-8035 (“CBOSS”), as part of the DARPA CHATS research program.</p> <h2>BUGS</h2>
<p>While the MAC Framework design is intended to support the containment of the root user, not all attack channels are currently protected by entry point checks. As such, MAC Framework policies should not be relied on, in isolation, to protect against a malicious privileged user.</p>
