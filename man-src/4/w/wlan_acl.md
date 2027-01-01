---
title: "wlan_acl(4)"
name: "wlan_acl"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wlan_acl/"
description: "wlan_acl – MAC-based ACL support for 802.11 devices"
---

<p><code>wlan_acl</code> – MAC-based ACL support for 802.11 devices</p> <h2>SYNOPSIS</h2>
<pre><code>device wlan_acl</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wlan_acl</code> module implements a MAC-based access control plugin for use with 802.11 devices operating as an access point. The <code>wlan_acl</code> must be loaded for <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) to handle the <code>mac:*</code> requests.</p> <h2>SEE ALSO</h2>
<p>wlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>STANDARDS</h2>
<p>More information can be found in the IEEE 802.11 Standard.</p> <h2>HISTORY</h2>
<p>The <code>wlan_acl</code> driver first appeared in FreeBSD 6.0.</p>
