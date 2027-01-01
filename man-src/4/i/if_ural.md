---
title: "if_ural(4)"
name: "if_ural"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_ural/"
description: "ural – Ralink Technology RT2500USB IEEE 802.11 driver"
---

<p><code>ural</code> – Ralink Technology RT2500USB IEEE 802.11 driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device ural device wlan device wlan_amrr</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ural_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ural</code> driver supports USB 2.0 wireless adapters based on the RT2500USB chipset.</p>
<p>The RT2500USB chipset consists of two integrated chips, a RT2570 MAC/BBP and a radio transceiver (the model of which depends on the card revision).</p>
<p>The RT2522, RT2523, RT2524, RT2525, RT2525e and RT2526 radio transceivers operate in the 2.4GHz band (802.11b/g) whereas the RT5222 is a dual-band radio transceiver that can operate in the 2.4GHz and 5.2GHz bands (802.11a).</p>
<p><code>ural</code> supports <code>station</code>, <code>adhoc</code>, <code>hostap</code>, and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>ural</code> driver supports USB 2.0 wireless adapters based on the Ralink Technology RT2500USB chipset, including:</p>

<table> <tr> <td><i>Card</i></td> <td><i>Bus</i></td> </tr> <tr> <td>AMIT WL532U</td> <td>USB</td> </tr> <tr> <td>ASUS WL-167g</td> <td>USB</td> </tr> <tr> <td>Belkin F5D7050 v2000</td> <td>USB</td> </tr> <tr> <td>Buffalo WLI-U2-KG54-AI</td> <td>USB</td> </tr> <tr> <td>CNet CWD-854</td> <td>USB</td> </tr> <tr> <td>Compex WLU54G 2A1100</td> <td>USB</td> </tr> <tr> <td>Conceptronic C54RU</td> <td>USB</td> </tr> <tr> <td>D-Link DWL-G122 b1</td> <td>USB</td> </tr> <tr> <td>Dynalink WLG25USB</td> <td>USB</td> </tr> <tr> <td>E-Tech WGUS02</td> <td>USB</td> </tr> <tr> <td>Gigabyte GN-WBKG</td> <td>USB</td> </tr> <tr> <td>Hercules HWGUSB2-54</td> <td>USB</td> </tr> <tr> <td>KCORP LifeStyle KLS-685</td> <td>USB</td> </tr> <tr> <td>Linksys WUSB54G v4</td> <td>USB</td> </tr> <tr> <td>Linksys WUSB54GP v4</td> <td>USB</td> </tr> <tr> <td>MSI MS-6861</td> <td>USB</td> </tr> <tr> <td>MSI MS-6865</td> <td>USB</td> </tr> <tr> <td>MSI MS-6869</td> <td>USB</td> </tr> <tr> <td>NovaTech NV-902</td> <td>USB</td> </tr> <tr> <td>OvisLink Evo-W54USB</td> <td>USB</td> </tr> <tr> <td>SerComm UB801R</td> <td>USB</td> </tr> <tr> <td>SparkLAN WL-685R</td> <td>USB</td> </tr> <tr> <td>Surecom EP-9001-g</td> <td>USB</td> </tr> <tr> <td>Sweex LC100060</td> <td>USB</td> </tr> <tr> <td>Tonze UW-6200C</td> <td>USB</td> </tr> <tr> <td>Zinwell ZWX-G261</td> <td>USB</td> </tr> <tr> <td>Zonet ZEW2500P</td> <td>USB</td> </tr>
</table>
<p>An up to date list can be found at http://ralink.rapla.net/.</p> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev ural0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev ural0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev ural0 ssid my_net \
	wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <p>Join a specific BSS network with 128-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev ural0 wlanmode adhoc ssid my_net \
    wepmode on wepkey 0x01020304050607080910111213 weptxkey 1</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>ural%d: device timeout</dt> 
<dd>The driver will reset the hardware. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-intro/">intro</a>(4), netintro(4), usb(4), wlan(4), wlan_amrr(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), wlan_xauth(4), <a href="/docs/linux/man/8-hostapd/">hostapd</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p>
<p><cite>Ralink Technology, <a href="http://www.ralinktech.com/">http://www.ralinktech.com/</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>ural</code> driver first appeared in OpenBSD 3.7.</p> <h2>AUTHORS</h2>
<p>The original <code>ural</code> driver was written by Damien Bergamini &lt;<a href="mailto:damien.bergamini@free.fr">damien.bergamini@free.fr</a>&gt;.</p> <h2>BUGS</h2>
<p>Host AP mode doesn't support client power save. Clients using power save mode will experience packet loss (disabling power saving on the client will fix this).</p>
