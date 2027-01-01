---
title: "if_mwl(4)"
name: "if_mwl"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_mwl/"
description: "mwl – Marvell 88W8363 IEEE 802.11n wireless network driver"
---

<p><code>mwl</code> – Marvell 88W8363 IEEE 802.11n wireless network driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device mwl device mwlfw device wlan device firmware</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_mwl_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mwl</code> driver provides support for IEEE 802.11n wireless network adapters based on Marvell 88W8363 parts. PCI and/or CardBus interfaces are supported.</p>
<p>This driver requires the firmware built with the <code>mwlfw</code> module to work. Normally this module is loaded on demand by the driver but it may also be compiled into the kernel.</p>
<p>Supported features include 802.11n, power management, BSS, MBSS, and host-based access point operation modes. All host/device interaction is via DMA.</p>
<p>The <code>mwl</code> driver encapsulates IP and ARP traffic as 802.11 frames, however it can receive either 802.11 or 802.3 frames. Devices support 802.11n, 802.11a, 802.11g, and 802.11b operation with transmit speeds appropriate to each. The actual transmit speed used is dependent on signal quality and the “rate control” algorithm implemented in the firmware. All chips have hardware support for WEP, AES-CCM, TKIP, and Michael cryptographic operations.</p>
<p>The driver supports <code>station</code>, <code>hostap</code>, <code>mesh</code>, and <code>wds</code> mode operation. Multiple <code>hostap</code> virtual interfaces may be configured for simultaneous use. When multiple interfaces are configured each may have a separate mac address that is formed by setting the U/L bits in the mac address assigned to the underlying device. Any number of <code>wds</code> virtual interfaces may be configured together with <code>hostap</code> interfaces. Multiple <code>station</code> interfaces may be operated together with <code>hostap</code> interfaces to construct a wireless repeater device. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>Devices supported by the <code>mwl</code> driver come in either Cardbus or mini-PCI packages. Wireless cards in Cardbus slots may be inserted and ejected on the fly.</p> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (ie: connect to an access point):</p> <pre>ifconfig wlan create wlandev mwl0 inet 192.168.0.20 \
	netmask 0xffffff00&quot;</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p> <pre>ifconfig wlan create wlandev mwl0 inet 192.168.0.20 \
	netmask 0xffffff00 ssid my_net&quot;</pre> <p>Join a specific BSS network with WEP encryption:</p> <pre>ifconfig wlan0 create wlandev mwl0
ifconfig wlan0 inet 192.168.0.20 netmask 0xffffff00 ssid my_net \
	wepmode on wepkey 0x8736639624</pre> <p>Create an 802.11g host-based access point:</p> <pre>ifconfig wlan0 create wlandev mwl0 wlanmode hostap
ifconfig wlan0 inet 192.168.0.10 netmask 0xffffff00 ssid my_ap \
	mode 11g</pre> <p>Create an 802.11a mesh station:</p> <pre>ifconfig wlan0 create wlandev mwl0 wlanmode mesh
ifconfig wlan0 meshid my_mesh mode 11a inet 192.168.0.10/24</pre> <p>Create two virtual 802.11a host-based access points, one with WEP enabled and one with no security, and bridge them to the fxp0 (wired) device:</p> <pre>ifconfig wlan0 create wlandev mwl0 wlanmode hostap \
	ssid paying-customers wepmode on wepkey 0x1234567890 \
	mode 11a up
ifconfig wlan1 create wlandev mwl0 wlanmode hostap bssid \
	ssid freeloaders up
ifconfig bridge0 create addm wlan0 addm wlan1 addm fxp0 up</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>mwl%d: unable to setup builtin firmware</dt> 
<dd>There was a problem downloading and/or setting up the firmware. The device is not usable.</dd> 
<dt>mwl%d: failed to setup descriptors: %d</dt> 
<dd>There was a problem setting up the DMA data structures. This typically is caused by not being able to allocate contiguous memory.</dd> 
<dt>mwl%d: transmit timeout</dt> 
<dd>A frame dispatched to the hardware for transmission did not complete in time. This should not happen.</dd> 
<dt>mwl%d: device not present</dt> 
<dd>A cardbus device was ejected while active; the request to the firmware was not completed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cardbus(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), mwlfw(4), pci(4), wlan(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), wlan_xauth(4), <a href="/docs/linux/man/8-hostapd/">hostapd</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>mwl</code> device driver first appeared in FreeBSD 8.0.</p> <h2>BUGS</h2>
<p>The driver does not support power-save operation in station mode; consequently power use is suboptimal (e.g. on a laptop).</p>
