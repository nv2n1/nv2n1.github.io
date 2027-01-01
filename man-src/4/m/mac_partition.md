---
title: "mac_partition(4)"
name: "mac_partition"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mac_partition/"
description: "mac_partition – process partition policy"
---

<p><code>mac_partition</code> – process partition policy</p> <h2>SYNOPSIS</h2>
<p>To compile the process partition policy into your kernel, place the following lines in your kernel configuration file:</p><p>options MAC options MAC_PARTITION</p><p>Alternately, to load the process partition module at boot time, place the following line in your kernel configuration file:</p><p>options MAC</p><p>and in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mac_partition_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mac_partition</code> policy module implements a process partition policy, which allows administrators to place running processes into “partitions”, based on their numeric process partition (specified in the process's MAC label). Processes with a specified partition can only see processes that are in the same partition. If no partition is specified for a process, it can see all other processes in the system (subject to other MAC policy restrictions not defined in this man page). No provisions for placing processes into multiple partitions are available.</p> <h3>Label Format</h3>
<p>Partition labels take on the following format:</p>

<p><code><code>partition/</code><var>value</var></code></p>
<p>Where <var>value</var> can be any integer value or “<code>none</code>”. For example:</p> <pre>partition/1
partition/20
partition/none</pre> <h2>SEE ALSO</h2>
<p>mac(4), mac_biba(4), mac_bsdextended(4), mac_ifoff(4), mac_lomac(4), mac_mls(4), mac_none(4), mac_portacl(4), mac_seeotheruids(4), mac_test(4), maclabel(7), mac(9)</p> <h2>HISTORY</h2>
<p>The <code>mac_partition</code> policy module first appeared in FreeBSD 5.0 and was developed by the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>This software was contributed to the FreeBSD Project by Network Associates Labs, the Security Research Division of Network Associates Inc. under DARPA/SPAWAR contract N66001-01-C-8035 (“CBOSS”), as part of the DARPA CHATS research program.</p> <h2>BUGS</h2>
<p>While the MAC Framework design is intended to support the containment of the root user, not all attack channels are currently protected by entry point checks. As such, MAC Framework policies should not be relied on, in isolation, to protect against a malicious privileged user.</p>
