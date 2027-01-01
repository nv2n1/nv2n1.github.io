---
title: "mac_seeotheruids(4)"
name: "mac_seeotheruids"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mac_seeotheruids/"
description: "mac_seeotheruids – simple policy controlling whether users see other users"
---

<p><code>mac_seeotheruids</code> – simple policy controlling whether users see other users</p> <h2>SYNOPSIS</h2>
<p>To compile the policy into your kernel, place the following lines in your kernel configuration file:</p><p>options MAC options MAC_SEEOTHERUIDS</p><p>Alternately, to load the module at boot time, place the following line in your kernel configuration file:</p><p>options MAC</p><p>and in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mac_seeotheruids_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mac_seeotheruids</code> policy module, when enabled, denies users to see processes or sockets owned by other users.</p>
<p>To enable <code>mac_seeotheruids</code>, set the sysctl OID <var>security.mac.seeotheruids.enabled</var> to 1. To permit superuser awareness of other credentials by virtue of privilege, set the sysctl OID <var>security.mac.seeotheruids.suser_privileged</var> to 1.</p>
<p>To allow users to see processes and sockets owned by the same primary group, set the sysctl OID <var>security.mac.seeotheruids.primarygroup_enabled</var> to 1.</p>
<p>To allow processes with a specific group ID to be exempt from the policy, set the sysctl OID <var>security.mac.seeotheruids.specificgid_enabled</var> to 1, and <var>security.mac.seeotheruids.specificgid</var> to the group ID to be exempted.</p> <h3>Label Format</h3>
<p>No labels are defined for <code>mac_seeotheruids</code>.</p> <h2>SEE ALSO</h2>
<p>mac(4), mac_biba(4), mac_bsdextended(4), mac_ifoff(4), mac_lomac(4), mac_mls(4), mac_none(4), mac_partition(4), mac_portacl(4), mac_test(4), mac(9)</p> <h2>HISTORY</h2>
<p>The <code>mac_seeotheruids</code> policy module first appeared in FreeBSD 5.0 and was developed by the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>This software was contributed to the FreeBSD Project by Network Associates Labs, the Security Research Division of Network Associates Inc. under DARPA/SPAWAR contract N66001-01-C-8035 (“CBOSS”), as part of the DARPA CHATS research program.</p> <h2>BUGS</h2>
<p>While the MAC Framework design is intended to support the containment of the root user, not all attack channels are currently protected by entry point checks. As such, MAC Framework policies should not be relied on, in isolation, to protect against a malicious privileged user.</p>
