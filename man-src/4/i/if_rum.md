---
title: "if_rum(4)"
name: "if_rum"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_rum/"
description: "rum – Ralink Technology USB IEEE 802.11a/b/g wireless network device"
---

<p><code>rum</code> – Ralink Technology USB IEEE 802.11a/b/g wireless network device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device rum device wlan device wlan_amrr</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_rum_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>rum</code> driver supports USB 2.0 and PCI Express Mini Card wireless adapters based on the Ralink RT2501USB and RT2601USB chipsets.</p>
<p>Ralink PCI Express Mini Card adapters show up as normal USB 2.0 devices and are thus handled by the <code>rum</code> driver.</p>
<p>The RT2501USB chipset is the second generation of 802.11a/b/g adapters from Ralink. It consists of two integrated chips, an RT2571W MAC/BBP and an RT2528 or RT5226 radio transceiver.</p>
<p>The RT2601USB chipset consists of two integrated chips, an RT2671 MAC/BBP and an RT2527 or RT5225 radio transceiver. This chipset uses the MIMO (multiple-input multiple-output) technology with multiple antennas to extend the operating range of the adapter and to achieve higher throughput.</p>
<p>All chips have hardware support for WEP, AES-CCM, TKIP, and Michael cryptographic operations.</p>
<p><code>rum</code> supports <code>station</code>, <code>adhoc</code>, <code>adhoc-demo</code>, <code>hostap</code>, and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>rum</code> driver supports USB 2.0 wireless adapters based on the Ralink RT2501USB and RT2601USB chipsets, including:</p>

<table> <tr> <td><i>Card</i></td> <td><i>Bus</i></td> </tr> <tr> <td>3Com Aolynk WUB320g</td> <td>USB</td> </tr> <tr> <td>Abocom WUG2700 Ta</td> <td>USB</td> </tr> <tr> <td>Airlink101 AWLL5025</td> <td>USB</td> </tr> <tr> <td>ASUS WL-167g ver 2</td> <td>USB</td> </tr> <tr> <td>Belkin F5D7050 ver 3</td> <td>USB</td> </tr> <tr> <td>Belkin F5D9050 ver 3</td> <td>USB</td> </tr> <tr> <td>Buffalo WLI-U2-SG54HP</td> <td>USB</td> </tr> <tr> <td>Buffalo WLI-U2-SG54HG</td> <td>USB</td> </tr> <tr> <td>Buffalo WLI-U2-G54HP</td> <td>USB</td> </tr> <tr> <td>Buffalo WLI-UC-G</td> <td>USB</td> </tr> <tr> <td>CNet CWD-854 ver F</td> <td>USB</td> </tr> <tr> <td>Conceptronic C54RU ver 2</td> <td>USB</td> </tr> <tr> <td>Corega CG-WLUSB2GO</td> <td>USB</td> </tr> <tr> <td>D-Link DWA-110</td> <td>USB</td> </tr> <tr> <td>D-Link DWA-111</td> <td>USB</td> </tr> <tr> <td>D-Link DWL-G122 rev C1</td> <td>USB</td> </tr> <tr> <td>D-Link WUA-1340</td> <td>USB</td> </tr> <tr> <td>Digitus DN-7003GR</td> <td>USB</td> </tr> <tr> <td>Edimax EW-7318USG</td> <td>USB</td> </tr> <tr> <td>Gigabyte GN-WB01GS</td> <td>USB</td> </tr> <tr> <td>Gigabyte GN-WI05GS</td> <td>USB</td> </tr> <tr> <td>Hawking HWUG1</td> <td>USB</td> </tr> <tr> <td>Hawking HWU54DM</td> <td>USB</td> </tr> <tr> <td>Hercules HWGUSB2-54-LB</td> <td>USB</td> </tr> <tr> <td>Hercules HWGUSB2-54V2-AP</td> <td>USB</td> </tr> <tr> <td>LevelOne WNC-0301USB v3</td> <td>USB</td> </tr> <tr> <td>Linksys WUSB54G rev C</td> <td>USB</td> </tr> <tr> <td>Linksys WUSB54GR</td> <td>USB</td> </tr> <tr> <td>Planex GW-US54HP</td> <td>USB</td> </tr> <tr> <td>Planex GW-US54Mini2</td> <td>USB</td> </tr> <tr> <td>Planex GW-USMM</td> <td>USB</td> </tr> <tr> <td>Senao NUB-3701</td> <td>USB</td> </tr> <tr> <td>Sitecom WL-113 ver 2</td> <td>USB</td> </tr> <tr> <td>Sitecom WL-172</td> <td>USB</td> </tr> <tr> <td>Sweex LW053</td> <td>USB</td> </tr> <tr> <td>TP-LINK TL-WN321G v1/v2/v3</td> <td>USB</td> </tr>
</table> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev rum0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev rum0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev rum0 ssid my_net \
	wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <p>Join a specific BSS network with 128-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev rum0 wlanmode adhoc ssid my_net \
    wepmode on wepkey 0x01020304050607080910111213 weptxkey 1</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>rum%d: could not load 8051 microcode</dt> 
<dd>An error occurred while attempting to upload the microcode to the onboard 8051 microcontroller unit. The driver will reset the hardware. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-intro/">intro</a>(4), netintro(4), usb(4), wlan(4), wlan_amrr(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), wlan_xauth(4), <a href="/docs/linux/man/8-hostapd/">hostapd</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8).</p>
<p><cite>Ralink Technology, <a href="http://www.ralinktech.com/">http://www.ralinktech.com/</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>rum</code> driver first appeared in OpenBSD 4.0.</p> <h2>AUTHORS</h2>
<p>The original <code>rum</code> driver was written by Niall O'Higgins &lt;<a href="mailto:niallo@openbsd.org">niallo@openbsd.org</a>&gt; and Damien Bergamini &lt;<a href="mailto:damien@openbsd.org">damien@openbsd.org</a>&gt;.</p>
