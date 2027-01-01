---
title: "if_malo(4)"
name: "if_malo"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_malo/"
description: "malo – Marvell Libertas IEEE 802.11b/g wireless network driver"
---

<p><code>malo</code> – Marvell Libertas IEEE 802.11b/g wireless network driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device malo device pci device wlan device firmware</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_malo_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>malo</code> driver provides support for Marvell Libertas 88W8335 based PCI and Cardbus network adapters. <code>malo</code> supports <code>station</code> and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>This driver requires firmware to be loaded before it will work. The ports/net/malo-firmware-kmod port needs to be installed before <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) will work.</p> <h2>HARDWARE</h2>
<p>The following cards are among those supported by the <code>malo</code> driver:</p>
<table> <tr> <td><i>Card</i></td> <td><i>Chip</i></td> <td><i>Bus</i></td> <td><i>Standard</i></td> </tr> <tr> <td>Netgear WG311v3</td> <td>88W8335</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Tenda TWL542P</td> <td>88W8335</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>U-Khan UW-2054i</td> <td>88W8335</td> <td>PCI</td> <td>b/g</td> </tr>
</table> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev malo0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev malo0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev malo0 ssid my_net \
	wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <h2>SEE ALSO</h2>
<p>cardbus(4), pci(4), wlan(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>malo</code> device driver first appeared in FreeBSD 7.1.</p>
