---
title: "rtwn(4)"
name: "rtwn"
section: "4"
letter: "r"
url: "/docs/linux/man/4-rtwn/"
description: "rtwn – Realtek IEEE 802.11 wireless network driver"
---

<p><code>rtwn</code> – Realtek IEEE 802.11 wireless network driver</p> <h2>SYNOPSIS</h2>
<p>options RTWN_DEBUG options RTWN_WITHOUT_UCODE</p><p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device rtwn device rtwnfw device rtwn_usb device rtwn_pci device wlan device firmware</p><p>Alternatively, to load the driver as a module at boot time, place following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_rtwn_pci_load="YES"
if_rtwn_usb_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>rtwn</code> driver provides support for wireless network devices based on the Realtek RTL8192C, RTL8188E, RTL8192E, RTL8812A and RTL8821A programming APIs. These APIs are used by a wide variety of chips; most chips with USB and some with PCI interface are supported.</p>
<p>To enable use for PCI/PCIe systems, see the rtwn_pci(4) driver; for USB devices, use the rtwn_usb(4) driver.</p>
<p>The driver supports <code>station</code>, <code>adhoc</code>, <code>hostap</code> and <code>monitor</code> mode operation. There are no limitations for number of <code>monitor</code> mode virtual interfaces; in addition to any other virtual interface one <code>station</code> interface can be added (Note: RTL8821AU supports two non-monitor mode interfaces at the same time).</p>
<p>All chips have hardware support for WEP, AES-CCM and TKIP encryption.</p>
<p>The <code>rtwn</code> driver can be configured at runtime with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/doc/legal/realtek.LICENSE</dt> 
<dd><code>rtwn</code> firmware license</dd>
</dl>
<p>The driver (if not compiled with <code>options RTWN_WITHOUT_UCODE</code> ) may use following firmware files, which are loaded when an interface is brought up:</p> <dl> 
<dt>/boot/kernel/rtwn-rtl8188eefw.ko</dt> <dd style="width: auto;"> </dd> 
<dt>/boot/kernel/rtwn-rtl8188eufw.ko</dt> <dd style="width: auto;"> </dd> 
<dt>/boot/kernel/rtwn-rtl8192cfwE_B.ko</dt> <dd style="width: auto;"> </dd> 
<dt>/boot/kernel/rtwn-rtl8192cfwE.ko</dt> <dd style="width: auto;"> </dd> 
<dt>/boot/kernel/rtwn-rtl8192cfwT.ko</dt> <dd style="width: auto;"> </dd> 
<dt>/boot/kernel/rtwn-rtl8192cfwU.ko</dt> <dd style="width: auto;"> </dd> 
<dt>/boot/kernel/rtwn-rtl8192eufw.ko</dt> <dd style="width: auto;"> </dd> 
<dt>/boot/kernel/rtwn-rtl8812aufw.ko</dt> <dd style="width: auto;"> </dd> 
<dt>/boot/kernel/rtwn-rtl8821aufw.ko</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Join an existing BSS network (i.e., connect to an access point):</p> <pre>ifconfig wlan create wlandev rtwn0 inet 192.168.0.20 \
    netmask 0xffffff00</pre> <p>Join a specific BSS network with network name “<code>my_net</code>”:</p>

<p><code>ifconfig wlan create wlandev rtwn0 ssid my_net up</code></p>
<p>Join a specific BSS network with 64-bit WEP encryption:</p> <pre>ifconfig wlan create wlandev rtwn0 ssid my_net \
        wepmode on wepkey 0x1234567890 weptxkey 1 up</pre> <p>Create an IBSS network with 128-bit WEP encryption on the channel 4:</p> <pre>ifconfig wlan create wlandev rtwn0 wlanmode adhoc ssid my_net \
	wepmode on wepkey 0x01020304050607080910111213 weptxkey 1 \
	channel 4</pre> <p>Join/create an 802.11b IBSS network with network name “<code>my_net</code>”:</p> <pre>ifconfig wlan0 create wlandev rtwn0 wlanmode adhoc
ifconfig wlan0 inet 192.168.0.22 netmask 0xffffff00 ssid my_net \
	mode 11b</pre> <p>Create a host-based access point:</p> <pre>ifconfig wlan0 create wlandev rtwn0 wlanmode hostap
ifconfig wlan0 inet 192.168.0.10 netmask 0xffffff00 ssid my_ap</pre> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>dev.rtwn.%d.hwcrypto</var></dt> 
<dd>This tunable controls how key slots are assigned: <br/> 0 - disable h/w crypto support. Features that require access to frame contents (e.g., TCP/UDP/IP Rx checksum validation) will not work; <br/> 1 - use h/w crypto support for pairwise keys only; <br/> 2 - use h/w crypto support for all keys; may not work for multi-vap configurations. <br/> By default it is set to 1.</dd> 
<dt><var>dev.rtwn.%d.ratectl</var></dt> 
<dd>This tunable switches between rate control implementations: <br/> 0 - no rate control; <br/> 1 - driver sends 'tx complete' reports to net80211; algorithm is controlled via net80211; <br/> 2 - firmware-based rate control. <br/> By default it is set to 1; however driver may choose another algorithm in case if it is not implemented <br/> Currently selected algorithm is reported via <var>dev.rtwn.%d.ratectl_selected</var> read-only OID.</dd> 
<dt><var>dev.rtwn.%d.rx_buf_size</var></dt> 
<dd>(USB only) Controls size of temporary Rx buffer; smaller buffer size may increase number of interrupts.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>rtwn%d: could not read efuse byte at address 0x%x</dt> 
 
<dt>rtwn%d: %s: cannot read rom, error %d</dt> 
<dd>There was an error while reading ROM; device attach will be aborted. This should not happen.</dd> 
<dt>rtwn%d: failed loadfirmware of file %s</dt> 
<dd>For some reason, the driver was unable to read the microcode file from the filesystem. The file might be missing or corrupted. The driver will disable firmware-dependent features.</dd> 
<dt>rtwn%d: wrong firmware size (%zu)</dt> 
 
<dt>rtwn%d: %s: failed to upload firmware %s (error %d)</dt> 
 
<dt>rtwn%d: timeout waiting for firmware readiness</dt> 
<dd>Firmware upload failed; the file might be corrupted. The driver will disable firmware-dependent features. This should not happen.</dd> 
<dt>rtwn%d: device timeout</dt> 
<dd>A frame dispatched to the hardware for transmission did not complete in time. The driver will reset the hardware. This should not happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-intro/">intro</a>(4), netintro(4), rtwn_pci(4), rtwn_usb(4), rtwnfw(4), wlan(4), wlan_amrr(4), wlan_ccmp(4), wlan_tkip(4), wlan_wep(4), wlan_xauth(4), <a href="/docs/linux/man/8-hostapd/">hostapd</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>urtwn</code> driver first appeared in OpenBSD 4.9 and FreeBSD 10.0; the <code>rtwn</code> driver first appeared in OpenBSD 5.8.</p> <h2>AUTHORS</h2>
<p>The <code>rtwn</code> driver was initially written by Stefan Sperling &lt;<a href="mailto:stsp@openbsd.org">stsp@openbsd.org</a>&gt; and ported by Kevin Lo &lt;<a href="mailto:kevlo@freebsd.org">kevlo@freebsd.org</a>&gt;. It was based on the <code>urtwn</code> driver written by Damien Bergamini &lt;<a href="mailto:damien.bergamini@free.fr">damien.bergamini@free.fr</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>rtwn</code> driver currently does not implement firmware-based rate control.</p>
