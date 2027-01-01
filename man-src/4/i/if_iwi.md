---
title: "if_iwi(4)"
name: "if_iwi"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_iwi/"
description: "iwi – Intel PRO/Wireless 2200BG/2225BG/2915ABG IEEE 802.11 driver"
---

<p><code>iwi</code> – Intel PRO/Wireless 2200BG/2225BG/2915ABG IEEE 802.11 driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, include the following lines in your kernel configuration file:</p><p>device iwi device iwifw device pci device wlan device firmware</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_iwi_load="YES"</code></pre><p>In both cases, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) to acknowledge the firmware license (see below):</p><pre><code>legal.intel_iwi.license_ack=1</code></pre><h2>DESCRIPTION</h2>
<p>The <code>iwi</code> driver provides support for Intel PRO/Wireless 2200BG/2915ABG MiniPCI and 2225BG PCI network adapters. <code>iwi</code> supports <code>station</code>, <code>adhoc</code>, and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>This driver requires the firmware built with the <code>iwifw</code> module to work. For the loaded firmware to be enabled for use the license at /usr/share/doc/legal/intel_iwi.LICENSE must be agreed by adding the following line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p>

<p><code>legal.intel_iwi.license_ack=1</code></p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/doc/legal/intel_iwi.LICENSE</dt> 
<dd><code>iwi</code> firmware license</dd>
</dl> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev iwi0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev iwi0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev iwi0 ssid my_net \
	wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <p>Join a specific BSS network with 128-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev iwi0 wlanmode adhoc ssid my_net \
    wepmode on wepkey 0x01020304050607080910111213 weptxkey 1</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>iwi%d: device timeout</dt> 
<dd>The driver will reset the hardware. This should not happen.</dd> 
<dt>iwi%d: firmware error</dt> 
<dd>The onboard microcontroller crashed for some reason. The driver will reset the hardware. This should not happen.</dd> 
<dt>iwi%d: timeout waiting for firmware initialization to complete</dt> 
<dd>The onboard microcontroller failed to initialize in time. This should not happen.</dd> 
<dt>iwi%d: could not load firmware image '%s'</dt> 
<dd>The driver failed to load the firmware image using the firmware(9) subsystem. Verify the iwifw(4) firmware module is installed and the license agreement loader(8) tunable has been set.</dd> 
<dt>iwi%d: could not load boot firmware</dt> 
<dd>An attempt to upload the boot firmware image to the onboard microcontroller failed. This should not happen.</dd> 
<dt>iwi%d: could not load microcode</dt> 
<dd>An attempt to upload the microcode image to the onboard microcontroller failed. This should not happen.</dd> 
<dt>iwi%d: could not load main firmware</dt> 
<dd>An attempt to upload the main firmware image to the onboard microcontroller failed. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p>iwifw(4), pci(4), wlan(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>AUTHORS</h2>
<p>The original <code>iwi</code> driver was written by Damien Bergamini &lt;<a href="mailto:damien.bergamini@free.fr">damien.bergamini@free.fr</a>&gt;.</p>
