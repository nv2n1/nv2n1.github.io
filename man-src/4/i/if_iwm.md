---
title: "if_iwm(4)"
name: "if_iwm"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_iwm/"
description: "iwm – Intel IEEE 802.11ac wireless network driver"
---

<p><code>iwm</code> – Intel IEEE 802.11ac wireless network driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, include the following lines in your kernel configuration file:</p><p>device iwm device pci device wlan device firmware</p><p>You also need to select a firmware for your device. Choose one from:</p><p>device iwm3160fw device iwm3168fw device iwm7260fw device iwm7265fw device iwm8000Cfw device iwm8265fw device iwm9000fw device iwm9260fw</p><p>Or you can use</p><p>device iwmfw</p><p>to include them all.</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_iwm_load="YES"
iwm3160fw_load="YES"
iwm3168fw_load="YES"
iwm7260fw_load="YES"
iwm7265fw_load="YES"
iwm8000Cfw_load="YES"
iwm8265fw_load="YES"
iwm9000fw_load="YES"
iwm9260fw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>iwm</code> driver provides support for:</p>
 <dl> 
<dt>Intel Dual Band Wireless AC 3160</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Dual Band Wireless AC 3165</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Dual Band Wireless AC 3168</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Dual Band Wireless AC 7260</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Dual Band Wireless AC 7265</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Dual Band Wireless AC 8260</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Dual Band Wireless AC 8265</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Dual Band Wireless AC 9260</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Dual Band Wireless AC 9270</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Dual Band Wireless AC 946X</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Dual Band Wireless AC 9560</dt> <dd style="width: auto;"> </dd>
</dl> <p><code>iwm</code> supports <code>station</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>This driver requires the firmware built with the <code>iwmfw</code> module to work.</p>
<p>Currently, <code>iwm</code> only supports 802.11b and 802.11g modes. It will not associate to access points that are configured to operate only in 802.11n or 802.11ac modes.</p> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev iwm0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev iwm0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev iwm0 ssid my_net \
	wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <p>Join a specific BSS network with 128-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev iwm0 wlanmode adhoc ssid my_net \
    wepmode on wepkey 0x01020304050607080910111213 weptxkey 1</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>iwm%d: device timeout</dt> 
<dd>The driver will reset the hardware. This should not happen.</dd> 
<dt>iwm%d: firmware error</dt> 
<dd>The onboard microcontroller crashed for some reason. The driver will reset the hardware. This should not happen.</dd> 
<dt>iwm%d: timeout waiting for firmware initialization to complete</dt> 
<dd>The onboard microcontroller failed to initialize in time. This should not happen.</dd> 
<dt>iwm%d: could not load firmware image '%s'</dt> 
<dd>The driver failed to load the firmware image using the firmware(9) subsystem. Verify the iwmfw(4) firmware module is present.</dd> 
<dt>iwm%d: could not load boot firmware</dt> 
<dd>An attempt to upload the boot firmware image to the onboard microcontroller failed. This should not happen.</dd> 
<dt>iwm%d: could not load microcode</dt> 
<dd>An attempt to upload the microcode image to the onboard microcontroller failed. This should not happen.</dd> 
<dt>iwm%d: could not load main firmware</dt> 
<dd>An attempt to upload the main firmware image to the onboard microcontroller failed. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p>iwmfw(4), pci(4), wlan(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p>
