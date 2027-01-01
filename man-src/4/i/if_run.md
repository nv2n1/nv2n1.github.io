---
title: "if_run(4)"
name: "if_run"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_run/"
description: "run – Ralink Technology USB IEEE 802.11a/g/n wireless network device"
---

<p><code>run</code> – Ralink Technology USB IEEE 802.11a/g/n wireless network device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device run device wlan device wlan_amrr</p><p>Firmware is also needed, and provided by:</p><p>device runfw</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_run_load="YES"
runfw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>run</code> driver supports USB 2.0 wireless adapters based on the Ralink RT2700U, RT2800U, RT3000U and RT3900E chipsets.</p>
<p>The RT2700U chipset consists of two integrated chips, an RT2770 MAC/BBP and an RT2720 (1T2R) or RT2750 (dual-band 1T2R) radio transceiver.</p>
<p>The RT2800U chipset consists of two integrated chips, an RT2870 MAC/BBP and an RT2820 (2T3R) or RT2850 (dual-band 2T3R) radio transceiver.</p>
<p>The RT3000U is a single-chip solution based on an RT3070 MAC/BBP and an RT3020 (1T1R), RT3021 (1T2R) or RT3022 (2T2R) single-band radio transceiver.</p>
<p>The RT3900E is a single-chip USB 2.0 802.11n solution. The MAC/Baseband Processor can be an RT3593, RT5390, RT5392 or an RT5592. The radio can be an RT3053, RT5370, RT5372 or an RT5572. The RT3053 chip operates in the 2GHz and 5GHz spectra and supports up to 3 transmit paths and 3 receiver paths (3T3R). The RT5370 chip operates in the 2GHz spectrum and supports 1 transmit path and 1 receiver path (1T1R). The RT5372 chip operates in the 2GHz spectrum and supports up to 2 transmit paths and 2 receiver paths (2T2R). The RT5572 chip operates in the 2GHz and 5GHz spectra and supports up to 2 transmit paths and 2 receiver paths (2T2R).</p>
<p>These are the modes the <code>run</code> driver can operate in:</p>
<dl> 
<dt>BSS mode</dt> 
<dd>Also known as <i>infrastructure</i> mode, this is used when associating with an access point, through which all traffic passes. This mode is the default.</dd> 
<dt>Host AP mode</dt> 
<dd>In this mode the driver acts as an access point (base station) for other cards.</dd> 
<dt>monitor mode</dt> 
<dd>In this mode the driver is able to receive packets without associating with an access point. This disables the internal receive filter and enables the card to capture packets from networks which it wouldn't normally have access to, or to scan for access points.</dd>
</dl>
<p>The <code>run</code> driver can be configured to use Wired Equivalent Privacy (WEP) or Wi-Fi Protected Access (WPA-PSK and WPA2-PSK). WPA is the de facto encryption standard for wireless networks. It is strongly recommended that WEP not be used as the sole mechanism to secure wireless communication, due to serious weaknesses in it. The <code>run</code> driver offloads both encryption and decryption of data frames to the hardware for the WEP40, WEP104, TKIP(+MIC) and CCMP ciphers.</p>
<p>The <code>run</code> driver can be configured at runtime with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>run</code> driver supports the following wireless adapters:</p>
 <dl> 
<dt>Airlink101 AWLL6090</dt> <dd style="width: auto;"> </dd> 
<dt>ASUS USB-N11</dt> <dd style="width: auto;"> </dd> 
<dt>ASUS USB-N13 ver. A1</dt> <dd style="width: auto;"> </dd> 
<dt>ASUS USB-N66</dt> <dd style="width: auto;"> </dd> 
<dt>ASUS WL-160N</dt> <dd style="width: auto;"> </dd> 
<dt>Belkin F5D8051 ver 3000</dt> <dd style="width: auto;"> </dd> 
<dt>Belkin F5D8053</dt> <dd style="width: auto;"> </dd> 
<dt>Belkin F5D8055</dt> <dd style="width: auto;"> </dd> 
<dt>Belkin F6D4050 ver 1</dt> <dd style="width: auto;"> </dd> 
<dt>Belkin F9L1103</dt> <dd style="width: auto;"> </dd> 
<dt>Buffalo WLI-UC-AG300N</dt> <dd style="width: auto;"> </dd> 
<dt>Buffalo WLI-UC-G300HP</dt> <dd style="width: auto;"> </dd> 
<dt>Buffalo WLI-UC-G300N</dt> <dd style="width: auto;"> </dd> 
<dt>Buffalo WLI-UC-G301N</dt> <dd style="width: auto;"> </dd> 
<dt>Buffalo WLI-UC-GN</dt> <dd style="width: auto;"> </dd> 
<dt>Buffalo WLI-UC-GNM</dt> <dd style="width: auto;"> </dd> 
<dt>Buffalo WLI-UC-GNM2</dt> <dd style="width: auto;"> </dd> 
<dt>Corega CG-WLUSB2GNL</dt> <dd style="width: auto;"> </dd> 
<dt>Corega CG-WLUSB2GNR</dt> <dd style="width: auto;"> </dd> 
<dt>Corega CG-WLUSB300AGN</dt> <dd style="width: auto;"> </dd> 
<dt>Corega CG-WLUSB300GNM</dt> <dd style="width: auto;"> </dd> 
<dt>D-Link DWA-130 rev B1</dt> <dd style="width: auto;"> </dd> 
<dt>D-Link DWA-140 rev B1, B2, B3, D1</dt> <dd style="width: auto;"> </dd> 
<dt>D-Link DWA-160 rev B2</dt> <dd style="width: auto;"> </dd> 
<dt>D-Link DWA-162</dt> <dd style="width: auto;"> </dd> 
<dt>DrayTek Vigor N61</dt> <dd style="width: auto;"> </dd> 
<dt>Edimax EW-7711UAn</dt> <dd style="width: auto;"> </dd> 
<dt>Edimax EW-7711UTn</dt> <dd style="width: auto;"> </dd> 
<dt>Edimax EW-7717Un</dt> <dd style="width: auto;"> </dd> 
<dt>Edimax EW-7718Un</dt> <dd style="width: auto;"> </dd> 
<dt>Edimax EW-7733UnD</dt> <dd style="width: auto;"> </dd> 
<dt>Gigabyte GN-WB30N</dt> <dd style="width: auto;"> </dd> 
<dt>Gigabyte GN-WB31N</dt> <dd style="width: auto;"> </dd> 
<dt>Gigabyte GN-WB32L</dt> <dd style="width: auto;"> </dd> 
<dt>Hawking HWDN1</dt> <dd style="width: auto;"> </dd> 
<dt>Hawking HWUN1</dt> <dd style="width: auto;"> </dd> 
<dt>Hawking HWUN2</dt> <dd style="width: auto;"> </dd> 
<dt>Hercules HWNU-300</dt> <dd style="width: auto;"> </dd> 
<dt>Linksys WUSB54GC v3</dt> <dd style="width: auto;"> </dd> 
<dt>Linksys WUSB600N</dt> <dd style="width: auto;"> </dd> 
<dt>Logitec LAN-W150N/U2</dt> <dd style="width: auto;"> </dd> 
<dt>Mvix Nubbin MS-811N</dt> <dd style="width: auto;"> </dd> 
<dt>Panda Wireless PAU06</dt> <dd style="width: auto;"> </dd> 
<dt>Planex GW-USMicroN</dt> <dd style="width: auto;"> </dd> 
<dt>Planex GW-US300MiniS</dt> <dd style="width: auto;"> </dd> 
<dt>Sitecom WL-182</dt> <dd style="width: auto;"> </dd> 
<dt>Sitecom WL-188</dt> <dd style="width: auto;"> </dd> 
<dt>Sitecom WL-301</dt> <dd style="width: auto;"> </dd> 
<dt>Sitecom WL-302</dt> <dd style="width: auto;"> </dd> 
<dt>Sitecom WL-315</dt> <dd style="width: auto;"> </dd> 
<dt>SMC SMCWUSBS-N2</dt> <dd style="width: auto;"> </dd> 
<dt>Sweex LW303</dt> <dd style="width: auto;"> </dd> 
<dt>Sweex LW313</dt> <dd style="width: auto;"> </dd> 
<dt>TP-LINK TL-WDN3200</dt> <dd style="width: auto;"> </dd> 
<dt>TP-LINK TL-WN321G v4</dt> <dd style="width: auto;"> </dd> 
<dt>TP-LINK TL-WN727N v3</dt> <dd style="width: auto;"> </dd> 
<dt>Unex DNUR-81</dt> <dd style="width: auto;"> </dd> 
<dt>Unex DNUR-82</dt> <dd style="width: auto;"> </dd> 
<dt>ZyXEL NWD2705</dt> <dd style="width: auto;"> </dd> 
<dt>ZyXEL NWD210N</dt> <dd style="width: auto;"> </dd> 
<dt>ZyXEL NWD270N</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev run0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev run0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev run0 ssid my_net \
	wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <p>Join a specific BSS network with 128-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev run0 wlanmode adhoc ssid my_net \
    wepmode on wepkey 0x01020304050607080910111213 weptxkey 1</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>run%d: faild load firmware of file runfw</dt> 
<dd>For some reason, the driver was unable to read the microcode file from the filesystem. The file might be missing or corrupted.</dd> 
<dt>run%d: could not load 8051 microcode</dt> 
<dd>An error occurred while attempting to upload the microcode to the onboard 8051 microcontroller unit.</dd> 
<dt>run%d: device timeout</dt> 
<dd>A frame dispatched to the hardware for transmission did not complete in time. The driver will reset the hardware. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-intro/">intro</a>(4), netintro(4), runfw(4), usb(4), wlan(4), wlan_amrr(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), wlan_xauth(4), <a href="/docs/linux/man/8-hostapd/">hostapd</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p>
<p>Ralink Technology: http://www.ralinktech.com/</p> <h2>HISTORY</h2>
<p>The <code>run</code> driver first appeared in OpenBSD 4.5.</p> <h2>AUTHORS</h2>
<p>The <code>run</code> driver was written by Damien Bergamini &lt;<a href="mailto:damien@openbsd.org">damien@openbsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>The <code>run</code> driver supports some of the 11n capabilities found in the RT2800, RT3000 and RT3900 chipsets.</p>
