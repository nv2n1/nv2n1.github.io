---
title: "if_otus(4)"
name: "if_otus"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_otus/"
description: "otus – Atheros AR9170 USB IEEE 802.11a/b/g/n wireless network device"
---

<p><code>otus</code> – Atheros AR9170 USB IEEE 802.11a/b/g/n wireless network device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device otus device wlan</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_otus_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>otus</code> driver supports USB 2.0 wireless network devices based on the Atheros AR9170 chipset.</p>
<p>The Atheros AR9170 is a draft-802.11n adapter that uses an external radio to operate in either 2.4GHz only or 2.4GHz and 5GHz.</p>
<p>The AR9101 radio supports 1T1R operation in 2GHz only.</p>
<p>The AR9102 radio supports 2T2R operation in 2GHz only.</p>
<p>The AR9104 radio supports 2T2R operation both 2GHz and 5GHz.</p>
<p>These are the modes the <code>otus</code> driver can operate in:</p>
<dl> 
<dt>BSS mode</dt> 
<dd>Also known as <i>infrastructure</i> mode, this is used when associating with an access point, through which all traffic passes. This mode is the default.</dd>
</dl>
<p>The <code>otus</code> driver can be configured to use Wired Equivalent Privacy (WEP) or Wi-Fi Protected Access (WPA-PSK and WPA2-PSK). WPA is the de facto encryption standard for wireless networks. It is strongly recommended that WEP not be used as the sole mechanism to secure wireless communication, due to serious weaknesses in it.</p>
<p>The <code>otus</code> driver can be configured at runtime with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>FILES</h2>
<p>The driver needs at least version 1.0 of the following firmware files, which is loaded when an interface is attached:</p>
 <dl> 
<dt>/boot/kernel/otusfw-init.ko</dt> <dd style="width: auto;"> </dd> 
<dt>/boot/kernel/otusfw-main.ko</dt> <dd style="width: auto;"> </dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>otus</code> driver provices support for Atheros AR9170 USB IEEE 802.11b/g/n wireless network adapters, including:</p>
 <dl> 
<dt>3Com 3CRUSBN275</dt> <dd style="width: auto;"> </dd> 
<dt>Arcadyan WN7512</dt> <dd style="width: auto;"> </dd> 
<dt>CACE AirPcap Nx</dt> <dd style="width: auto;"> </dd> 
<dt>D-Link DWA-130 rev D1</dt> <dd style="width: auto;"> </dd> 
<dt>D-Link DWA-160 rev A1</dt> <dd style="width: auto;"> </dd> 
<dt>D-Link DWA-160 rev A2</dt> <dd style="width: auto;"> </dd> 
<dt>IO-Data WN-GDN/US2</dt> <dd style="width: auto;"> </dd> 
<dt>NEC Aterm WL300NU-G</dt> <dd style="width: auto;"> </dd> 
<dt>Netgear WNDA3100</dt> <dd style="width: auto;"> </dd> 
<dt>Netgear WN111 v2</dt> <dd style="width: auto;"> </dd> 
<dt>Planex GW-US300</dt> <dd style="width: auto;"> </dd> 
<dt>SMC Networks SMCWUSB-N2</dt> <dd style="width: auto;"> </dd> 
<dt>TP-Link TL-WN821N v1, v2</dt> <dd style="width: auto;"> </dd> 
<dt>Ubiquiti SR71 USB</dt> <dd style="width: auto;"> </dd> 
<dt>Unex DNUA-81</dt> <dd style="width: auto;"> </dd> 
<dt>Z-Com UB81</dt> <dd style="width: auto;"> </dd> 
<dt>Z-Com UB82</dt> <dd style="width: auto;"> </dd> 
<dt>ZyXEL NWD-271N</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev otus0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev otus0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev otus0 ssid my_net \
        wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>%s: failed load firmware of file otusfw-main</dt> 
<dd>For some reason, the driver was unable to read the microcode file from the filesystem. The file might be missing or corrupted.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-intro/">intro</a>(1), netintro(4), otusfw(4), usb(4), wlan(4), <a href="/docs/linux/man/8-arp/">arp</a>(8), <a href="/docs/linux/man/8-hostapd/">hostapd</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>otus</code> driver first appeared in OpenBSD 4.6.</p> <h2>AUTHORS</h2>
<p>The <code>otus</code> driver was written by Damien Bergamini &lt;<a href="mailto:damien@openbsd.org">damien@openbsd.org</a>&gt; and ported by Adrian Chadd &lt;<a href="mailto:adrian@freebsd.org">adrian@freebsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>The <code>otus</code> driver only supports 802.11a/b/g operations. 802.11n operation is not supported at this time.</p>
