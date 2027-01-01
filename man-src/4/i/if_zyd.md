---
title: "if_zyd(4)"
name: "if_zyd"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_zyd/"
description: "zyd – ZyDAS ZD1211/ZD1211B USB IEEE 802.11b/g wireless network device"
---

<p><code>zyd</code> – ZyDAS ZD1211/ZD1211B USB IEEE 802.11b/g wireless network device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device zyd device wlan device wlan_amrr</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_zyd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zyd</code> driver provides support for wireless network adapters based around the ZyDAS ZD1211 and ZD1211B USB chips.</p>
<p><code>zyd</code> supports <code>station</code> and <code>monitor</code> mode operation. Only one virtual interface may be configured at any time. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The following devices are known to be supported by the <code>zyd</code> driver:</p>
 <dl> 
<dt>3COM 3CRUSB10075</dt> <dd style="width: auto;"> </dd> 
<dt>Acer WLAN-G-US1</dt> <dd style="width: auto;"> </dd> 
<dt>Airlink+ AWLL3025</dt> <dd style="width: auto;"> </dd> 
<dt>Airlink 101 AWLL3026</dt> <dd style="width: auto;"> </dd> 
<dt>AOpen 802.11g WL54</dt> <dd style="width: auto;"> </dd> 
<dt>Asus A9T integrated wireless</dt> <dd style="width: auto;"> </dd> 
<dt>Asus WL-159g</dt> <dd style="width: auto;"> </dd> 
<dt>Belkin F5D7050 v.4000</dt> <dd style="width: auto;"> </dd> 
<dt>Billion BiPAC 3011G</dt> <dd style="width: auto;"> </dd> 
<dt>Buffalo WLI-U2-KG54L</dt> <dd style="width: auto;"> </dd> 
<dt>CC&amp;C WL-2203B</dt> <dd style="width: auto;"> </dd> 
<dt>DrayTek Vigor 550</dt> <dd style="width: auto;"> </dd> 
<dt>Edimax EW-7317UG</dt> <dd style="width: auto;"> </dd> 
<dt>Edimax EW-7317LDG</dt> <dd style="width: auto;"> </dd> 
<dt>Fiberline Networks WL-43OU</dt> <dd style="width: auto;"> </dd> 
<dt>iNexQ UR055g</dt> <dd style="width: auto;"> </dd> 
<dt>Linksys WUSBF54G</dt> <dd style="width: auto;"> </dd> 
<dt>Longshine LCS-8131G3</dt> <dd style="width: auto;"> </dd> 
<dt>MSI US54SE</dt> <dd style="width: auto;"> </dd> 
<dt>MyTek MWU-201 USB adapter</dt> <dd style="width: auto;"> </dd> 
<dt>Philips SNU5600</dt> <dd style="width: auto;"> </dd> 
<dt>Planet WL-U356</dt> <dd style="width: auto;"> </dd> 
<dt>Planex GW-US54GZ</dt> <dd style="width: auto;"> </dd> 
<dt>Planex GW-US54GZL</dt> <dd style="width: auto;"> </dd> 
<dt>Planex GW-US54Mini</dt> <dd style="width: auto;"> </dd> 
<dt>Safecom SWMULZ-5400</dt> <dd style="width: auto;"> </dd> 
<dt>Sagem XG 760A</dt> <dd style="width: auto;"> </dd> 
<dt>Sagem XG 76NA</dt> <dd style="width: auto;"> </dd> 
<dt>Sandberg Wireless G54 USB</dt> <dd style="width: auto;"> </dd> 
<dt>Sitecom WL-113</dt> <dd style="width: auto;"> </dd> 
<dt>SMC SMCWUSB-G</dt> <dd style="width: auto;"> </dd> 
<dt>Sweex wireless USB 54 Mbps</dt> <dd style="width: auto;"> </dd> 
<dt>Tekram/Siemens USB adapter</dt> <dd style="width: auto;"> </dd> 
<dt>Telegent TG54USB</dt> <dd style="width: auto;"> </dd> 
<dt>Trendnet TEW-424UB rev A</dt> <dd style="width: auto;"> </dd> 
<dt>Trendnet TEW-429UB</dt> <dd style="width: auto;"> </dd> 
<dt>TwinMOS G240</dt> <dd style="width: auto;"> </dd> 
<dt>Unicorn WL-54G</dt> <dd style="width: auto;"> </dd> 
<dt>US Robotics 5423</dt> <dd style="width: auto;"> </dd> 
<dt>X-Micro XWL-11GUZX</dt> <dd style="width: auto;"> </dd> 
<dt>Yakumo QuickWLAN USB</dt> <dd style="width: auto;"> </dd> 
<dt>Zonet ZEW2501</dt> <dd style="width: auto;"> </dd> 
<dt>ZyXEL ZyAIR G-202</dt> <dd style="width: auto;"> </dd> 
<dt>ZyXEL ZyAIR G-220</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example configures zyd0 to join any BSS network using WEP key “0x1deadbeef1”, channel 11:</p> <pre>ifconfig wlan create wlandev zyd0 channel 11 \
    wepmode on wepkey 0x1deadbeef1 weptxkey 1 \
    inet 192.168.1.1 netmask 255.255.255.0</pre> <p>Join an existing BSS network, “my_net”:</p> <pre>ifconfig wlan create wlandev zyd0 192.168.0.2 \
    netmask 0xffffff00 ssid my_net</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>zyd%d: could not load firmware (error=%d)</dt> 
<dd>An error occurred while attempting to upload the firmware to the onboard microcontroller unit.</dd> 
<dt>zyd%d: could not send command (error=%s)</dt> 
<dd>An attempt to send a command to the firmware failed.</dd> 
<dt>zyd%d: sorry, radio %s is not supported yet</dt> 
<dd>Support for the specified radio chip is not yet implemented in the driver. The device will not attach.</dd> 
<dt>zyd%d: device version mismatch: 0x%x (only &gt;= 43.30 supported)</dt> 
<dd>Early revisions of the ZD1211 chipset are not supported by this driver. The device will not attach.</dd> 
<dt>zyd%d: device timeout</dt> 
<dd>A frame dispatched to the hardware for transmission did not complete in time. The driver will reset the hardware. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-intro/">intro</a>(4), netintro(4), usb(4), wlan(4), wlan_amrr(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>AUTHORS</h2>
<p>The original <code>zyd</code> driver was written by Florian Stoehr &lt;<a href="mailto:ich@florian-stoehr.de">ich@florian-stoehr.de</a>&gt;, Damien Bergamini &lt;<a href="mailto:damien@openbsd.org">damien@openbsd.org</a>&gt;, and Jonathan Gray &lt;<a href="mailto:jsg@openbsd.org">jsg@openbsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>The <code>zyd</code> driver does not support a lot of the functionality available in the hardware. More work is required to properly support the IBSS and power management features.</p>
