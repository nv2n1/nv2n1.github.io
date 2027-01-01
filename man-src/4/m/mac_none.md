---
title: "mac_none(4)"
name: "mac_none"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mac_none/"
description: "mac_none – null MAC policy module"
---

<p><code>mac_none</code> – null MAC policy module</p> <h2>SYNOPSIS</h2>
<p>To compile the null policy into your kernel, place the following lines in your kernel configuration file:</p><p>options MAC options MAC_NONE</p><p>Alternately, to load the none module at boot time, place the following line in your kernel configuration file:</p><p>options MAC</p><p>and in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mac_none_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mac_none</code> policy module implements a none MAC policy that has no effect on access control in the system. Unlike mac_stub(4), none of the MAC entry points are defined.</p> <h3>Label Format</h3>
<p>No labels are defined for <code>mac_none</code>.</p> <h2>SEE ALSO</h2>
<p>mac(4), mac_biba(4), mac_bsdextended(4), mac_ifoff(4), mac_lomac(4), mac_mls(4), mac_partition(4), mac_portacl(4), mac_seeotheruids(4), mac_stub(4), mac_test(4), mac(9)</p> <h2>HISTORY</h2>
<p>The <code>mac_none</code> policy module first appeared in FreeBSD 5.0 and was developed by the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>This software was contributed to the FreeBSD Project by Network Associates Labs, the Security Research Division of Network Associates Inc. under DARPA/SPAWAR contract N66001-01-C-8035 (“CBOSS”), as part of the DARPA CHATS research program.</p> <h2>BUGS</h2>
<p>While the MAC Framework design is intended to support the containment of the root user, not all attack channels are currently protected by entry point checks. As such, MAC Framework policies should not be relied on, in isolation, to protect against a malicious privileged user.</p>
