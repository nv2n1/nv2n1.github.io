---
title: "wlan_tkip(4)"
name: "wlan_tkip"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wlan_tkip/"
description: "wlan_tkip – TKIP and Michael crypto support for 802.11 devices"
---

<p><code>wlan_tkip</code> – TKIP and Michael crypto support for 802.11 devices</p> <h2>SYNOPSIS</h2>
<pre><code>device wlan_tkip</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wlan_tkip</code> module handles the TKIP and Michael cryptographic requirements of the WPA and 802.11i protocols. It does encapsulation and decapsulation of TKIP-encoded 802.11 frames and optionally calculates the TKIP cipher and Michael MIC. The <code>wlan_tkip</code> module is an 802.11 cryptographic plugin module for use by the wlan(4) module. This module is automatically loaded if a TKIP key is configured; typically by a WPA supplicant program such as wpa_supplicant, or a WPA authenticator program such as <code>hostapd</code>. Should the underlying network device not be capable of doing the TKIP and/or Michael calculations in hardware, the <code>wlan_tkip</code> module will do the work.</p> <h2>SEE ALSO</h2>
<p>wlan(4), wlan_ccmp(4), wlan_wep(4)</p> <h2>STANDARDS</h2>
<p>More information can be found in the IEEE 802.11, WPA, and 802.11i Standards.</p> <h2>HISTORY</h2>
<p>The <code>wlan_tkip</code> driver first appeared in FreeBSD 6.0.</p>
