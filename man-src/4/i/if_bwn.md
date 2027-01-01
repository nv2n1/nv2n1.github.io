---
title: "if_bwn(4)"
name: "if_bwn"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_bwn/"
description: "bwn – Broadcom BCM43xx SoftMAC IEEE 802.11 wireless network driver"
---

<p><code>bwn</code> – Broadcom BCM43xx SoftMAC IEEE 802.11 wireless network driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, add the following lines to the kernel configuration file:</p><p>device bwn device bhnd device bhndb device bhndb_pci device bcma device siba device gpio device wlan device wlan_amrr device firmware</p><p>To load the driver as a module at boot, add the following lines to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_bwn_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bwn</code> driver provides support for Broadcom BCM43xx based PCI/CardBus network adapters.</p>
<p>It supports <code>station</code> and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>This driver requires firmware to be loaded before it will work. The ports/net/bwn-firmware-kmod port needs to be installed before <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) will work. In most cases the bwn_v4_ucode kernel module from the port should be used. However, if an LP (low power) PHY is being used, the bwn_v4_lp_ucode module should be used.</p> <h2>HARDWARE</h2>
<p>The <code>bwn</code> driver supports Broadcom BCM43xx based wireless devices, including:</p>
<table> <tr> <td><i>Card</i></td> <td><i>Chip</i></td> <td><i>Bus</i></td> <td><i>Standard</i></td> </tr> <tr> <td>Apple Airport Extreme</td> <td>BCM4318</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>ASUS WL-138g</td> <td>BCM4318</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Buffalo WLI-CB-G54S</td> <td>BCM4318</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>Dell Wireless 1390</td> <td>BCM4311</td> <td>Mini PCI</td> <td>b/g</td> </tr> <tr> <td>Dell Wireless 1470</td> <td>BCM4318</td> <td>Mini PCI</td> <td>b/g</td> </tr> <tr> <td>Dell Truemobile 1400</td> <td>BCM4309</td> <td>Mini PCI</td> <td>b/g</td> </tr> <tr> <td>HP Compaq 6715b</td> <td>BCM4312</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>HP nx6125</td> <td>BCM4319</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Linksys WPC54G Ver 3</td> <td>BCM4318</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>Linksys WPC54GS Ver 2</td> <td>BCM4318</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>US Robotics 5411</td> <td>BCM4318</td> <td>CardBus</td> <td>b/g</td> </tr>
</table>
<p>Users of older Broadcom chipsets (BCM4301, BCM4303 and BCM4306 rev 2) must use bwi(4) because the v4 version of the firmware does not support these chips. The newer firmware is too big to fit into these old chips.</p> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev bwn0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev bwn0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev bwn0 ssid my_net \
        wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.bwn.usedma</var></dt> 
<dd>This tunable enables DMA operations on the hardware. If the value is 0, PIO mode would be used. The default value is 1.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), bcma(4), bhnd(4), bhndb(4), bwi(4), cardbus(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), pci(4), siba(4), wlan(4), wlan_amrr(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>bwn</code> driver first appeared in FreeBSD 8.1. The driver was updated to support the common Broadcom bhnd(4) bus interface in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>bwn</code> driver was written by Weongyo Jeong &lt;<a href="mailto:weongyo@FreeBSD.org">weongyo@FreeBSD.org</a>&gt;. Support for bhnd(4) was added by Landon Fuller &lt;<a href="mailto:landonf@FreeBSD.org">landonf@FreeBSD.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>Some LP PHY devices have DMA operation problems that in that case try to use PIO mode.</p>
