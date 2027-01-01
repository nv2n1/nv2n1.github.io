---
title: "if_rsu(4)"
name: "if_rsu"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_rsu/"
description: "rsu – Realtek RTL8188SU/RTL8192SU USB IEEE 802.11b/g/n wireless network device"
---

<p><code>rsu</code> – Realtek RTL8188SU/RTL8192SU USB IEEE 802.11b/g/n wireless network device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device rsu device rsufw device wlan</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_rsu_load="YES"
rsu-rtl8712fw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>rsu</code> driver supports USB 2.0 wireless network devices based on Realtek RTL8188SU, RTL8191SU and RTL8192SU chipsets.</p>
<p>The RTL8188SU is a highly integrated 802.11n adapter that combines a MAC, a 1T1R capable baseband and an RF in a single chip. It operates in the 2GHz spectrum only.</p>
<p>The RTL8191SU is a highly integrated multiple-in, single-out (MISO) 802.11n adapter that combines a MAC, a 1T2R capable baseband and an RF in a single chip. It operates in the 2GHz spectrum only.</p>
<p>The RTL8192SU is a highly integrated multiple-in, multiple-out (MIMO) 802.11n adapter that combines a MAC, a 2T2R capable baseband and an RF in a single chip. It operates in the 2GHz spectrum only.</p>
<p>These are the modes the <code>rsu</code> driver can operate in:</p>
<dl> 
<dt>BSS mode</dt> 
<dd>Also known as <i>infrastructure</i> mode, this is used when associating with an access point, through which all traffic passes. This mode is the default.</dd> 
<dt>monitor mode</dt> 
<dd>In this mode the driver is able to receive packets without associating with an access point. This disables the internal receive filter and enables the card to capture packets from networks which it wouldn't normally have access to, or to scan for access points.</dd>
</dl>
<p>The <code>rsu</code> driver can be configured to use Wired Equivalent Privacy (WEP) or Wi-Fi Protected Access (WPA-PSK and WPA2-PSK). WPA is the de facto encryption standard for wireless networks. It is strongly recommended that WEP not be used as the sole mechanism to secure wireless communication, due to serious weaknesses in it.</p>
<p>The <code>rsu</code> driver can be configured at runtime with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/doc/legal/realtek.LICENSE</dt> 
<dd><code>rsu</code> firmware license</dd>
</dl>
<p>The driver needs at least version 1.2 of the following firmware file, which is loaded when an interface is attached:</p>
 <dl> 
<dt>/boot/kernel/rsu-rtl8712fw.ko</dt> <dd style="width: auto;"> </dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>rsu</code> driver provices support for Realtek RTL8188SU/RTL8192SU USB IEEE 802.11b/g/n wireless network adapters, including:</p>
 <dl> 
<dt>ASUS USB-N10</dt> <dd style="width: auto;"> </dd> 
<dt>Belkin F7D1101 v1</dt> <dd style="width: auto;"> </dd> 
<dt>D-Link DWA-131 A1</dt> <dd style="width: auto;"> </dd> 
<dt>EDUP EP-MS150N(W)</dt> <dd style="width: auto;"> </dd> 
<dt>Edimax EW-7622UMN</dt> <dd style="width: auto;"> </dd> 
<dt>Hercules HWGUn-54</dt> <dd style="width: auto;"> </dd> 
<dt>Hercules HWNUm-300</dt> <dd style="width: auto;"> </dd> 
<dt>Planex GW-USNano</dt> <dd style="width: auto;"> </dd> 
<dt>Sitecom WL-349 v1</dt> <dd style="width: auto;"> </dd> 
<dt>Sitecom WL-353</dt> <dd style="width: auto;"> </dd> 
<dt>Sweex LW154</dt> <dd style="width: auto;"> </dd> 
<dt>TRENDnet TEW-646UBH</dt> <dd style="width: auto;"> </dd> 
<dt>TRENDnet TEW-648UB</dt> <dd style="width: auto;"> </dd> 
<dt>TRENDnet TEW-649UB</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev rsu0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev rsu0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev rsu0 ssid my_net \
        wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>%s: failed load firmware of file rsu-rtl8712fw</dt> 
<dd>For some reason, the driver was unable to read the microcode file from the filesystem. The file might be missing or corrupted.</dd> 
<dt>device timeout</dt> 
<dd>A frame dispatched to the hardware for transmission did not complete in time. The driver will reset the hardware. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-intro/">intro</a>(1), netintro(4), rsufw(4), usb(4), wlan(4), <a href="/docs/linux/man/8-arp/">arp</a>(8), <a href="/docs/linux/man/8-hostapd/">hostapd</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>rsu</code> driver first appeared in OpenBSD 4.9 and FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>rsu</code> driver was written by Damien Bergamini &lt;<a href="mailto:damien@openbsd.org">damien@openbsd.org</a>&gt; and ported by Rui Paulo &lt;<a href="mailto:rpaulo@freebsd.org">rpaulo@freebsd.org</a>&gt;. The 802.11n support was added by Adrian Chadd &lt;<a href="mailto:adrian@freebsd.org">adrian@freebsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>The <code>rsu</code> driver currently does not support 802.11n transmit aggregation, either A-MSDU or A-MPDU.</p>
<p>The <code>rsu</code> driver does not capture management frames in non-monitor modes; without this limitation some firmware functions (e.g., 'join bss') will not work properly.</p>
