---
title: "wlan_ccmp(4)"
name: "wlan_ccmp"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wlan_ccmp/"
description: "wlan_ccmp – AES-CCMP crypto support for 802.11 devices"
---

<p><code>wlan_ccmp</code> – AES-CCMP crypto support for 802.11 devices</p> <h2>SYNOPSIS</h2>
<pre><code>device wlan_ccmp</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wlan_ccmp</code> module handles the AES-CCMP cryptographic requirements of the WPA and 802.11i protocols. It does encapsulation and decapsulation of CCMP-encoded 802.11 frames and optionally calculates the AES-CCMP cipher. The <code>wlan_ccmp</code> module is an 802.11 cryptographic plugin module for use by the wlan(4) module. This module is automatically loaded if an AES-CCMP key is configured; typically by a WPA supplicant program such as wpa_supplicant, or a WPA authenticator program such as <code>hostapd</code>. Should the underlying network device not be capable of doing the AES-CCMP calculations in hardware, the <code>wlan_ccmp</code> module will do the work.</p> <h2>SEE ALSO</h2>
<p>wlan(4), wlan_tkip(4), wlan_wep(4)</p> <h2>STANDARDS</h2>
<p>More information can be found in the IEEE 802.11, WPA, and 802.11i Standards.</p> <h2>HISTORY</h2>
<p>The <code>wlan_ccmp</code> driver first appeared in FreeBSD 6.0.</p>
