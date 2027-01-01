---
title: "if_wpi(4)"
name: "if_wpi"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_wpi/"
description: "wpi – Intel 3945ABG Wireless LAN IEEE 802.11 driver"
---

<p><code>wpi</code> – Intel 3945ABG Wireless LAN IEEE 802.11 driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device wpi device wpifw device pci device wlan device wlan_amrr device firmware</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_wpi_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wpi</code> driver provides support for the Intel 3945ABG Wireless network adapter. The driver supports <code>station</code>, <code>adhoc</code>, <code>adhoc-demo</code>, <code>hostap</code>, and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time.</p>
<p>The <code>wpi</code> driver can be configured to use Wired Equivalent Privacy (WEP) or Wi-Fi Protected Access (WPA-PSK and WPA2-PSK). WPA is the de facto encryption standard for wireless networks. It is strongly recommended that WEP not be used as the sole mechanism to secure wireless communication, due to serious weaknesses in it. The <code>wpi</code> driver offloads both encryption and decryption of data frames to the hardware for the CCMP cipher.</p>
<p>This driver requires the firmware built with the <code>wpifw 4</code> module to work.</p>
<p>The <code>wpi</code> driver can be configured at runtime with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/doc/legal/intel_wpi.LICENSE</dt> 
<dd><code>wpi</code> firmware license</dd>
</dl> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan0 create wlandev wpi0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan0 create wlandev wpi0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan0 create wlandev wpi0 ssid my_net \
	wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <p>Create an IBSS network with 128-bit WEP encryption on the channel 4:</p> <pre>ifconfig wlan0 create wlandev wpi0 wlanmode adhoc ssid my_net \
	wepmode on wepkey 0x01020304050607080910111213 weptxkey 1 \
	channel 4</pre> <p>Join/create an 802.11b IBSS network with network name “<code>my_net</code>”:</p> <pre>ifconfig wlan0 create wlandev wpi0 wlanmode adhoc
ifconfig wlan0 inet 192.168.0.22 netmask 0xffffff00 ssid my_net \
	mode 11b</pre> <p>Create an 802.11g host-based access point:</p> <pre>ifconfig wlan0 create wlandev wpi0 wlanmode hostap
ifconfig wlan0 inet 192.168.0.10 netmask 0xffffff00 ssid my_ap \
	mode 11g</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>wpi%d: could not load firmware image '%s'</dt> 
<dd>The driver failed to load the firmware image using the firmware(9) subsystem. Verify the wpifw(4) firmware module is installed.</dd> 
<dt>wpi%d: %s: timeout waiting for adapter to initialize, error %d</dt> 
<dd>The onboard microcontroller failed to initialize in time. This should not happen.</dd> 
<dt>wpi%d: %s: could not load boot firmware</dt> 
<dd>An attempt to upload the boot firmware image to the onboard microcontroller failed. This should not happen.</dd> 
<dt>wpi%d: device timeout</dt> 
<dd>A frame dispatched to the hardware for transmission did not complete in time. The driver will reset the hardware and continue. This should not happen.</dd> 
<dt>wpi%d: scan timeout</dt> 
<dd>Firmware scan command response was not received in time. The driver will reset the hardware and continue. This should not happen.</dd> 
<dt>wpi%d: fatal firmware error</dt> 
<dd>The onboard microcontroller crashed for some reason. The driver will reset the hardware and continue. This should not happen.</dd> 
<dt>wpi%d: RF switch: radio disabled</dt> 
<dd>The hardware switch controlling the radio is currently turned off. Data transmission is not possible in this state.</dd> 
<dt>wpi%d: can't map mem space</dt> 
<dd>The driver was unable to map the device registers into the host address space. This should not happen.</dd> 
<dt>wpi%d: can't map interrupt</dt> 
<dd>The driver was unable to allocate an IRQ for the device interrupt. This should not happen.</dd> 
<dt>wpi%d: can't establish interrupt, error %d</dt> 
<dd>The driver was unable to install the device interrupt handler. This should not happen.</dd> 
<dt>wpi%d: %s: bus_dmamap_load failed, error %d</dt> 
<dd>The driver was unable to map newly allocated mbuf to device visible address space. Contents of currently received frame will be lost. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p>pci(4), wlan(4), wlan_amrr(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), wlan_xauth(4), wpifw(4), <a href="/docs/linux/man/8-hostapd/">hostapd</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>AUTHORS</h2>
<p>The original <code>wpi</code> driver was written for OpenBSD by Damien Bergamini &lt;<a href="mailto:damien.bergamini@free.fr">damien.bergamini@free.fr</a>&gt;. Benjamin Close &lt;<a href="mailto:benjsc@FreeBSD.org">benjsc@FreeBSD.org</a>&gt; ported <code>wpi</code> to FreeBSD.</p> <h2>CAVEATS</h2>
<p>Hostap mode is not directly supported by the device; it is implemented through IBSS mode (as a result, DFS/passive channels are not available in this mode).</p>
<p>Powersave may be unstable on some networks (results in occasional 'wpi%d: device timeout' messages); you can try to disable it to improve device stability.</p>
