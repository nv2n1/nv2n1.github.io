---
title: "wlan(4)"
name: "wlan"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wlan/"
description: "wlan – generic 802.11 link-layer support"
---

<p><code>wlan</code> – generic 802.11 link-layer support</p> <h2>SYNOPSIS</h2>
<pre><code>device wlan</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wlan</code> module provides generic code to support 802.11 drivers. Where a device does not directly support 802.11 functionality this layer fills in. The <code>wlan</code> module is required by all native 802.11 drivers as well as the ndis(4) support.</p>
<p><code>wlan</code> supports multi-mode devices capable of operating in both 2.4GHz and 5GHz bands and supports numerous 802.11 standards: 802.11a, 802.11b, 802.11g, 802.11n, and 802.11s (Draft 3.0). The WPA, 802.11i, and 802.1x security protocols are supported through a combination of in-kernel code and user-mode applications. The WME/WMM multi-media protocols are supported entirely within the <code>wlan</code> module but require a suitably capable hardware device. Likewise the 802.11h specification is supported only by suitably capable devices.</p>
<p>Drivers provide 802.11 functionality through <code>wlan</code> interfaces that are created at runtime using interface cloning. This is done with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>create</code> command or using the <var>wlans_IFX</var> variable in rc.conf(5). Some drivers support the creation of multiple <code>wlan</code> interfaces that share the same underlying device; this is the way by which ``multi-bss support'' is provided but it can also be used to create WDS links and other interesting applications.</p>
<p>There are several types of <code>wlan</code> interfaces that may be created:</p>
<dl> 
<dt><code>sta</code></dt> 
<dd>A client station in an infrastructure bss (i.e. one that associates to an access point).</dd> 
<dt><code>hostap</code></dt> 
<dd>An access point in an infrastructure bss.</dd> 
<dt><code>mesh</code></dt> 
<dd>A mesh station in an MBSS network.</dd> 
<dt><code>adhoc</code></dt> 
<dd>A station in an IBSS network.</dd> 
<dt><code>ahdemo</code></dt> 
<dd>A station operating in ``adhoc demo mode''. This is essentially an IBSS station that does not use management frames (e.g. no beacons are transmitted). An <code>ahdemo</code> interface is especially useful for applications that want to transmit and receive raw 802.11 packets.</dd> 
<dt><code>monitor</code></dt> 
<dd>An interface used exclusively for capturing 802.11 frames. In particular this specified to have read-only properties which enables it to be operated on frequencies where one would otherwise not be allowed.</dd> 
<dt><code>wds</code></dt> 
<dd>A station that passes 4-address 802.11 traffic for the purpose of tunneling traffic over a wireless link. Typically this station would share the same MAC address as a <code>hostap</code> interface. It may be possible to create <code>wds</code> interfaces without a companion <code>hostap</code> interface but that is not guaranteed; one may need to create a <code>hostap</code> interface that does not send beacon frames before <code>wds</code> interfaces may be created.</dd>
</dl>
<p>Note that an interface's type cannot be changed once it is created.</p>
<p><code>wlan</code> defines several mechanisms by which plugin modules may be used to extend its functionality. Cryptographic support such as WEP, TKIP, and AES-CCMP are implemented as standalone modules (if not statically configured into a system) that register with <code>wlan</code>. Similarly there is an authenticator framework for defining 802.11 authentication services and a framework for integrating access control mechanisms specific to the 802.11 protocol.</p> <h2>DEBUGGING</h2>
<p>If the <code>IEEE80211_DEBUG</code> option is included in the kernel configuration, debugging controls are available using:</p>

<p><code>sysctl net.wlan.X.debug=mask</code></p>
<p>where <var>X</var> is the number of the <code>wlan</code> instance and mask is a bit-or of control bits that determine which debugging messages to enable. For example,</p>

<p><code>sysctl net.wlan.0.debug=0x00200000</code></p>
<p>enables debugging messages related to scanning for an access point, adhoc neighbor, or an unoccupied channel when operation as an access point. The wlandebug(8) tool provides a more user-friendly mechanism for doing the same thing. Note that</p>

<p><code>sysctl net.wlan.debug=mask</code></p>
<p>defines the initial value of the debugging flags for each cloned <code>wlan</code> interface; this is useful to enable debug messages during interface creation.</p> <h2>COMPATIBILITY</h2>
<p>The module name of <code>wlan</code> was used to be compatible with NetBSD.</p>
<p>Mesh stations follow the 802.11s Draft 3.0 specification which is not ratified and subject to change. Be aware that this specification is incompatible with earlier drafts. Stations implementing earlier drafts (e.g., Linux) may be incompatible.</p> <h2>SEE ALSO</h2>
<p>an(4), ath(4), bwi(4), bwn(4), ipw(4), iwi(4), iwm(4), iwn(4), malo(4), mwl(4), netintro(4), otus(4), ral(4), rsu(4), rtwn(4), rum(4), run(4), uath(4), upgt(4), ural(4), urtw(4), wi(4), wlan_acl(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), wlan_xauth(4), wpi(4), zyd(4)</p> <h2>STANDARDS</h2>
<p>More information can be found in the IEEE 802.11 Standards.</p> <h2>HISTORY</h2>
<p>The <code>wlan</code> driver first appeared in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Atsushi Onoe is the author of original NetBSD software from which this work began. Sam Leffler brought the code into FreeBSD and then rewrote it to support multi-mode devices, 802.11g, 802.11n, WPA/802.11i, WME, multi-bss, and add the extensible frameworks for cryptographic, authentication, and access control plugins. This manual page was written by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt;.</p>
