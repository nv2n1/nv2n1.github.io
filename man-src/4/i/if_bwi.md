---
title: "if_bwi(4)"
name: "if_bwi"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_bwi/"
description: "bwi – Broadcom BCM43xx IEEE 802.11b/g wireless network driver"
---

<p><code>bwi</code> – Broadcom BCM43xx IEEE 802.11b/g wireless network driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device bwi device wlan device wlan_amrr device firmware</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_bwi_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bwi</code> driver provides support for Broadcom BCM43xx based PCI/CardBus network adapters.</p>
<p>It supports <code>station</code> and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>This driver requires firmware to be loaded before it will work. The ports/net/bwi-firmware-kmod port needs to be installed before <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) will work.</p> <h2>HARDWARE</h2>
<p>The <code>bwi</code> driver supports Broadcom BCM43xx based wireless devices, including:</p>
<table> <tr> <td><i>Card</i></td> <td><i>Chip</i></td> <td><i>Bus</i></td> <td><i>Standard</i></td> </tr> <tr> <td>Apple Airport Extreme</td> <td>BCM4306</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Apple Airport Extreme</td> <td>BCM4318</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>ASUS WL-100g</td> <td>BCM4306</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>ASUS WL-138g</td> <td>BCM4318</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Buffalo WLI-CB-G54S</td> <td>BCM4318</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>Buffalo WLI-PCI-G54S</td> <td>BCM4306</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Compaq R4035 onboard</td> <td>BCM4306</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Dell Wireless 1390</td> <td>BCM4311</td> <td>Mini PCI</td> <td>b/g</td> </tr> <tr> <td>Dell Wireless 1470</td> <td>BCM4318</td> <td>Mini PCI</td> <td>b/g</td> </tr> <tr> <td>Dell Truemobile 1300 r2</td> <td>BCM4306</td> <td>Mini PCI</td> <td>b/g</td> </tr> <tr> <td>Dell Truemobile 1400</td> <td>BCM4309</td> <td>Mini PCI</td> <td>b/g</td> </tr> <tr> <td>HP nx6125</td> <td>BCM4319</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Linksys WPC54G Ver 3</td> <td>BCM4318</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>Linksys WPC54GS Ver 2</td> <td>BCM4318</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>TRENDnet TEW-401PCplus</td> <td>BCM4306</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>US Robotics 5411</td> <td>BCM4318</td> <td>CardBus</td> <td>b/g</td> </tr>
</table>
<p>The <code>bwi</code> driver uses the older v3 version of Broadcom's firmware. While this older firmware does support most BCM43xx parts, the bwn(4) driver works better for the newer chips it supports. You must use the <code>bwi</code> driver if you are using older Broadcom chipsets (BCM4301, BCM4303 and BCM4306 rev 2). The v4 version of the firmware that bwn(4) uses does not support these chips.</p> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev bwi0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev bwi0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev bwi0 ssid my_net \
        wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <h2>SEE ALSO</h2>
<p>arp(4), cardbus(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), pci(4), wlan(4), wlan_amrr(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>bwi</code> driver first appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>The <code>bwi</code> driver was written for DragonFly BSD by Sepherosa Ziehau and subsequently ported to FreeBSD.</p> <h2>BUGS</h2>
<p>Some card based on the BCM4306 and BCM4309 chips do not work properly on channel 1, 2 and 3.</p>
