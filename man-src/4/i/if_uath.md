---
title: "if_uath(4)"
name: "if_uath"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_uath/"
description: "uath – Atheros USB IEEE 802.11a/b/g wireless network device"
---

<p><code>uath</code> – Atheros USB IEEE 802.11a/b/g wireless network device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device uath device wlan</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_uath_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uath</code> driver supports USB 2.0 wireless network devices based on Atheros Communications fifth generation AR5005UG and AR5005UX chipsets.</p>
<p>The AR5005UG chipset is made of an AR5523 multiprotocol MAC/baseband processor and an AR2112 Radio-on-a-Chip that can operate between 2300 and 2500 MHz (802.11b/g).</p>
<p>The AR5005UX chipset is made of an AR5523 multiprotocol MAC/baseband processor and an AR5112 dual band Radio-on-a-Chip that can operate between 2300 and 2500 MHz (802.11b/g) or 4900 and 5850 MHz (802.11a).</p>
<p>The AR5005UG and AR5005UX chipsets both have an integrated 32-bit MIPS R4000-class processor that runs a firmware and manages, among other things, the automatic control of the transmit rate and the calibration of the radio.</p>
<p><code>uath</code> supports <code>station</code>, and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>FIRMWARE</h2>
<p><code>uath</code> requires firmware that is downloaded to the device. This is normally done by the uathload(8) utility that is launched by devd(8) when the device is inserted. uathload includes the firmware in the binary program. This firmware is licensed for general use and is included in the base system.</p> <h2>HARDWARE</h2>
<p>The <code>uath</code> driver should work with the following adapters:</p>
<table> <tr> <td><i>Adapter</i></td> <td><i>Chipset</i></td> </tr> <tr> <td><code>Compex WLU108AG</code></td> <td>AR5005UX</td> </tr> <tr> <td><code>Compex WLU108G</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>D-Link DWL-G132</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>IODATA WN-G54/US</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>MELCO WLI-U2-KAMG54</code></td> <td>AR5005UX</td> </tr> <tr> <td><code>Netgear WG111T</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>Netgear WG111U</code></td> <td>AR5005UX</td> </tr> <tr> <td><code>Netgear WPN111</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>Olitec 000544</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>PLANET WDL-U357</code></td> <td>AR5005UX</td> </tr> <tr> <td><code>Siemens Gigaset 108</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>SMC SMCWUSBT-G</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>SMC SMCWUSBT-G2</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>SparkLAN WL-785A</code></td> <td>AR5005UX</td> </tr> <tr> <td><code>TP-Link TL-WN620G</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>TRENDware International TEW-444UB</code></td> <td>AR5005UG</td> </tr> <tr> <td><code>TRENDware International TEW-504UB</code></td> <td>AR5005UX</td> </tr> <tr> <td><code>Unex Technology UR054ag</code></td> <td>AR5005UX</td> </tr> <tr> <td><code>ZyXEL XtremeMIMO M-202</code></td> <td>AR5005UX</td> </tr>
</table>
<p>An up to date list can be found at http://customerproducts.atheros.com/customerproducts/default.asp.</p> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev uath0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev uath0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev uath0 ssid my_net \
	wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <p>Join a specific BSS network with 128-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev uath0 wlanmode adhoc ssid my_net \
    wepmode on wepkey 0x01020304050607080910111213 weptxkey 1</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>uath%d: could not send command (error=%s)</dt> 
<dd>An attempt to send a command to the firmware failed.</dd> 
<dt>uath%d: timeout waiting for command reply</dt> 
<dd>A read command was sent to the firmware but the firmware failed to reply in time.</dd> 
<dt>uath%d: device timeout</dt> 
<dd>A frame dispatched to the hardware for transmission did not complete in time. The driver will reset the hardware. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p>netintro(4), usb(4), wlan(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), devd(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), uathload(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>uath</code> driver first appeared in OpenBSD 4.0.</p> <h2>AUTHORS</h2>
<p>The <code>uath</code> driver was written by Weongyo Jeong &lt;<a href="mailto:weongyo@FreeBSD.org">weongyo@FreeBSD.org</a>&gt; and Sam Leffler &lt;<a href="mailto:sam@FreeBSD.org">sam@FreeBSD.org</a>&gt;. It is distantly related to a driver written by Damien Bergamini &lt;<a href="mailto:damien@openbsd.org">damien@openbsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>Atheros proprietary 108 Mbps mode (aka Super AG mode) is not supported.</p>
<p>Dual-band adapters are presently not working; to workaround, restriction operation to 2.4GHz channels.</p>
