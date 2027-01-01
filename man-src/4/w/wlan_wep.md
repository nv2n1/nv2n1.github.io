---
title: "wlan_wep(4)"
name: "wlan_wep"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wlan_wep/"
description: "wlan_wep – WEP crypto support for 802.11 devices"
---

<p><code>wlan_wep</code> – WEP crypto support for 802.11 devices</p> <h2>SYNOPSIS</h2>
<pre><code>device wlan_wep</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wlan_wep</code> module handles the WEP cryptographic requirements of the 802.11 protocol. It does encapsulation and decapsulation of WEP-encoded 802.11 frames and optionally calculates the WEP cipher. The <code>wlan_wep</code> module is an 802.11 cryptographic plugin module for use by the wlan(4) module. This module is automatically loaded if a WEP key is configured with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8). Should the underlying network device not be capable of doing the WEP calculations in hardware, the <code>wlan_wep</code> module will do the work.</p> <h2>SEE ALSO</h2>
<p>wlan(4), wlan_ccmp(4), wlan_tkip(4)</p> <h2>STANDARDS</h2>
<p>More information can be found in the IEEE 802.11 Standard.</p> <h2>HISTORY</h2>
<p>The <code>wlan_wep</code> driver first appeared in FreeBSD 6.0.</p>
