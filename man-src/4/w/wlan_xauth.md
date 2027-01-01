---
title: "wlan_xauth(4)"
name: "wlan_xauth"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wlan_xauth/"
description: "wlan_xauth – External authenticator support for 802.11 devices"
---

<p><code>wlan_xauth</code> – External authenticator support for 802.11 devices</p> <h2>SYNOPSIS</h2>
<pre><code>device wlan_xauth</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wlan_xauth</code> module is a wlan(4) authenticator plugin for use with user-mode authentication implementations such as <code>hostapd</code>. It hooks into the 802.11 layer and does nothing. As a result, 802.11 stations that associate are not authorized to send or receive frames until they are authorized by an external agent; typically using a protocol such as WPA, 802.1x, or 802.11i.</p>
<p>This module is automatically loaded by the rc script that normally starts <a href="/docs/linux/man/8-hostapd/">hostapd</a>(8).</p> <h2>SEE ALSO</h2>
<p>wlan(4)</p> <h2>STANDARDS</h2>
<p>More information can be found in the IEEE 802.11, WPA, and 802.11i Standards.</p> <h2>HISTORY</h2>
<p>The <code>wlan_xauth</code> driver first appeared in FreeBSD 6.0.</p>
