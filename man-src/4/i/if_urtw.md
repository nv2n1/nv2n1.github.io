---
title: "if_urtw(4)"
name: "if_urtw"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_urtw/"
description: "urtw – Realtek RTL8187B/L USB IEEE 802.11b/g wireless network device"
---

<p><code>urtw</code> – Realtek RTL8187B/L USB IEEE 802.11b/g wireless network device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device urtw device wlan</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_urtw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>urtw</code> driver supports USB 802.11b/g wireless adapters based on the Realtek RTL8187B/L.</p>
<p><code>urtw</code> supports <code>station</code> and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>urtw</code> driver supports Realtek RTL8187B/L based wireless network devices, including:</p>

<table> <tr> <td><i>Card</i></td> <td>Radio</td> <td>Bus</td> </tr> <tr> <td>Belkin F5D7050E</td> <td>RTL8225</td> <td>USB</td> </tr> <tr> <td>Linksys WUSB54GCv2</td> <td>RTL8225</td> <td>USB</td> </tr> <tr> <td>Netgear WG111v2</td> <td>RTL8225</td> <td>USB</td> </tr> <tr> <td>Netgear WG111v3</td> <td>RTL8225</td> <td>USB</td> </tr> <tr> <td>Safehome WLG-1500SMA5</td> <td>RTL8225</td> <td>USB</td> </tr> <tr> <td>Shuttle XPC Accessory PN20</td> <td>RTL8225</td> <td>USB</td> </tr> <tr> <td>Sitecom WL168v1</td> <td>RTL8225</td> <td>USB</td> </tr> <tr> <td>Sitecom WL168v4</td> <td>RTL8225</td> <td>USB</td> </tr> <tr> <td>SureCom EP-9001-g(2A)</td> <td>RTL8225</td> <td>USB</td> </tr> <tr> <td>TRENDnet TEW-424UB V3.xR</td> <td>RTL8225</td> <td>USB</td> </tr>
</table> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev urtw0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev urtw0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev urtw0 ssid my_net \
	wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-intro/">intro</a>(4), netintro(4), usb(4), wlan(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p>
<p><cite>Realtek, <a href="http://www.realtek.com.tw">http://www.realtek.com.tw</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>urtw</code> device driver first appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>The <code>urtw</code> driver was written by Weongyo Jeong &lt;<a href="mailto:weongyo@FreeBSD.org">weongyo@FreeBSD.org</a>&gt;.</p>
