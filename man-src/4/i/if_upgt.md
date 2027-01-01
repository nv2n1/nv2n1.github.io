---
title: "if_upgt(4)"
name: "if_upgt"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_upgt/"
description: "upgt – Conexant/Intersil PrismGT SoftMAC USB IEEE 802.11b/g wireless network device"
---

<p><code>upgt</code> – Conexant/Intersil PrismGT SoftMAC USB IEEE 802.11b/g wireless network device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device upgt device wlan</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_upgt_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>upgt</code> driver supports the USB 2.0 Conexant/Intersil PrismGT series wireless adapters based on the GW3887 chipset.</p>
<p>These are the modes the <code>upgt</code> driver can operate in:</p>
<dl> 
<dt>BSS mode</dt> 
<dd>Also known as <i>infrastructure</i> mode, this is used when associating with an access point, through which all traffic passes. This mode is the default.</dd> 
<dt>monitor mode</dt> 
<dd>In this mode the driver is able to receive packets without associating with an access point. This disables the internal receive filter and enables the card to capture packets from networks which it wouldn't normally have access to, or to scan for access points.</dd>
</dl>
<p><code>upgt</code> supports software WEP. Wired Equivalent Privacy (WEP) is the de facto encryption standard for wireless networks. It can be typically configured in one of three modes: no encryption; 40-bit encryption; or 104-bit encryption. Unfortunately, due to serious weaknesses in WEP protocol it is strongly recommended that it not be used as the sole mechanism to secure wireless communication. WEP is not enabled by default.</p>
<p>The <code>upgt</code> driver can be configured at runtime with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>FILES</h2>
<p>This driver requires the <code>upgtfw</code> firmware to be installed before it will work. The firmware files are not publicly available. A package of the firmware which can be installed via pkg_add(1) is available:</p> <pre>http://weongyo.org/project/upgt/upgt-firmware-2.13.1.0.tar.gz</pre> <h2>HARDWARE</h2>
<p>The <code>upgt</code> driver supports USB 2.0 Conexant/Intersil PrismGT series wireless adapters based on the GW3887 chipset, among them:</p>

<ul> <li>Belkin F5D7050 (version 1000)</li> <li>Cohiba Proto Board</li> <li>D-Link DWL-G120 Cohiba</li> <li>FSC Connect2Air E-5400 USB D1700</li> <li>Gigaset USB Adapter 54</li> <li>Inventel UR045G</li> <li>Netgear WG111v1 (rev2)</li> <li>SMC EZ ConnectG SMC2862W-G</li> <li>Sagem XG703A</li> <li>Spinnaker DUT</li> <li>Spinnaker Proto Board</li>
</ul> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev upgt0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev upgt0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev upgt0 ssid my_net \
        wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <h2>SEE ALSO</h2>
<p>arp(4), netintro(4), usb(4), wlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>upgt</code> driver first appeared in OpenBSD 4.3.</p> <h2>AUTHORS</h2>
<p>The <code>upgt</code> driver was written by Marcus Glocker &lt;<a href="mailto:mglocker@openbsd.org">mglocker@openbsd.org</a>&gt;.</p>
<p>The hardware specification was reverse engineered by the people at http://www.prism54.org.</p> <h2>CAVEATS</h2>
<p>The <code>upgt</code> driver just supports the USB 2.0 devices (GW3887 chipset) but not the USB 1.0 devices containing the NET2280, ISL3880, and ISL3886 chipsets. Some further efforts would be necessary to add USB 1.0 support to the driver.</p>
