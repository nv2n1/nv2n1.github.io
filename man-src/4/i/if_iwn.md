---
title: "if_iwn(4)"
name: "if_iwn"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_iwn/"
description: "iwn – Intel IEEE 802.11n wireless network driver"
---

<p><code>iwn</code> – Intel IEEE 802.11n wireless network driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, include the following lines in your kernel configuration file:</p><p>device iwn device pci device wlan device firmware</p><p>You also need to select a firmware for your device. Choose one from:</p><p>device iwn1000fw device iwn100fw device iwn105fw device iwn135fw device iwn2000fw device iwn2030fw device iwn4965fw device iwn5000fw device iwn5150fw device iwn6000fw device iwn6000g2afw device iwn6000g2bfw device iwn6050fw</p><p>Or you can use</p><p>device iwnfw</p><p>to include them all.</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_iwn_load="YES"
iwn1000fw_load="YES"
iwn100fw_load="YES"
iwn105fw_load="YES"
iwn135fw_load="YES"
iwn2000fw_load="YES"
iwn2030fw_load="YES"
iwn4965fw_load="YES"
iwn5000fw_load="YES"
iwn5150fw_load="YES"
iwn6000fw_load="YES"
iwn6000g2afw_load="YES"
iwn6000g2bfw_load="YES"
iwn6050fw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>iwn</code> driver provides support for:</p>
 <dl> 
<dt>Intel Centrino Advanced-N 6200</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Advanced-N 6205</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Advanced-N 6230</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Advanced-N 6235</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Advanced-N + WiMAX 6250</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Ultimate-N 6300</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 100</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 105</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 130</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 135</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 1000</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 1030</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 2200</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 2230</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 4965</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 5100</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 6150</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 6200</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 6250</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N 6250</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Centrino Wireless-N + WiMAX 6150</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Ultimate N WiFi Link 5300</dt> <dd style="width: auto;"> </dd> 
<dt>Intel Wireless WiFi Link 4965</dt> <dd style="width: auto;"> </dd> 
<dt>Intel WiFi Link 5100</dt> <dd style="width: auto;"> </dd> 
<dt>Intel WiMAX/WiFi Link 5150</dt> <dd style="width: auto;"> </dd> 
<dt>Intel WiMAX/WiFi Link 5350</dt> <dd style="width: auto;"> </dd>
</dl> <p><code>iwn</code> supports <code>station</code> and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>This driver requires the firmware built with the <code>iwnfw</code> module to work.</p> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev iwn0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev iwn0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev iwn0 ssid my_net \
	wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <p>Join a specific BSS network with 128-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev iwn0 wlanmode adhoc ssid my_net \
    wepmode on wepkey 0x01020304050607080910111213 weptxkey 1</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>iwn%d: device timeout</dt> 
<dd>The driver will reset the hardware. This should not happen.</dd> 
<dt>iwn%d: firmware error</dt> 
<dd>The onboard microcontroller crashed for some reason. The driver will reset the hardware. This should not happen.</dd> 
<dt>iwn%d: timeout waiting for firmware initialization to complete</dt> 
<dd>The onboard microcontroller failed to initialize in time. This should not happen.</dd> 
<dt>iwn%d: could not load firmware image '%s'</dt> 
<dd>The driver failed to load the firmware image using the firmware(9) subsystem. Verify the iwnfw(4) firmware module is present.</dd> 
<dt>iwn%d: could not load boot firmware</dt> 
<dd>An attempt to upload the boot firmware image to the onboard microcontroller failed. This should not happen.</dd> 
<dt>iwn%d: could not load microcode</dt> 
<dd>An attempt to upload the microcode image to the onboard microcontroller failed. This should not happen.</dd> 
<dt>iwn%d: could not load main firmware</dt> 
<dd>An attempt to upload the main firmware image to the onboard microcontroller failed. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p>iwnfw(4), pci(4), wlan(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>AUTHORS</h2>
<p>The original <code>iwn</code> driver was written by Damien Bergamini &lt;<a href="mailto:damien.bergamini@free.fr">damien.bergamini@free.fr</a>&gt;.</p>
