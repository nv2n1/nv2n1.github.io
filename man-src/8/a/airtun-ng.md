---
title: "airtun-ng(8)"
name: "airtun-ng"
section: "8"
letter: "a"
url: "/docs/linux/man/8-airtun-ng/"
description: "airtun-ng – a virtual tunnel interface creator for aircrack-ng"
---

<p>airtun-ng – a virtual tunnel interface creator for aircrack-ng</p> <h2>SYNOPSIS</h2>
<pre><code>airtun-ng [options] &lt;interface name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>airtun-ng</b> creates a virtual tunnel interface (atX) for sending arbitrary IP packets by using raw ieee802.11 packet injection.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-H, --help</i></dt> 
<dd>Shows the help screen.</dd> 
<dt><i>-x &lt;pps&gt;</i></dt> 
<dd>Sets maximum number of packets per second.</dd> 
<dt><i>-a &lt;BSSID&gt;</i></dt> 
<dd>Specifies the BSSID for the iee802.11 header. In WDS Mode this sets the Receiver.</dd> 
<dt><i>-h &lt;SMAC&gt;</i></dt> 
<dd>Specifies the source MAC for the iee802.11 header.</dd> 
<dt><i>-i &lt;iface&gt;</i></dt> 
<dd>Sets the capture interface.</dd> 
<dt><i>-r &lt;file&gt;</i></dt> 
<dd>Specifies a file to read 802.11 frames.</dd> 
<dt><i>-y &lt;PRGA-file&gt;</i></dt> 
<dd>Is the name of the file, which provides the keystream for WEP encoding. (No receiving, just transmitting of IP packets.)</dd> 
<dt><i>-w &lt;WEP-key&gt;</i></dt> 
<dd>This is the WEP key to en-/decrypt all traffic going through the tunnel.</dd> 
<dt><i>-e &lt;ESSID&gt;</i></dt> 
<dd>Sets the target network SSID (use with -p).</dd> 
<dt><i>-p &lt;passphrase&gt;</i></dt> 
<dd>Use this WPA passphrase to decrypt packets (use with -a and -e).</dd> 
<dt><i>-t &lt;tods&gt;</i></dt> 
<dd>Defines the ToDS and FromDS bit in the ieee802.11 header. For tods=1, the ToDS bit is set to 1 and FromDS to 0, while tods=0 sets them the other way around. If set to 2, it will be tunneled in a WDS/bridge.</dd> 
<dt><i>-m &lt;netmask&gt;, --netmask &lt;netmask&gt;</i></dt> 
<dd>Filters networks based on bssid ^ netmask combination. Needs -d, used in replay mode.</dd> 
<dt><i>-d &lt;BSSID&gt;, --bssid &lt;BSSID&gt;</i></dt> 
<dd>Filters networks based on the &lt;BSSID&gt;. Used in replay mode.</dd> 
<dt><i>-f, --repeat</i></dt> 
<dd>Enables replay mode. All read frames, filtered by bssid and netmask (if specified), will be replayed.</dd> 
<dt><i>-s &lt;transmitter&gt;</i></dt> 
<dd>Set Transmitter MAC address for WDS Mode.</dd> 
<dt><i>-b</i></dt> 
<dd>Bidirectional mode. This enables communication in Transmitter's AND Receiver's networks. Works only if you can see both stations.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>airtun-ng</b> -a 00:14:22:56:F3:4E -t 0 -y keystream.xor wlan0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-airbase-ng/">airbase-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-aireplay-ng/">aireplay-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airmon-ng/">airmon-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng/">airodump-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng-oui-update/">airodump-ng-oui-update</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airserv-ng/">airserv-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-besside-ng/">besside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-easside-ng/">easside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-tkiptun-ng/">tkiptun-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-wesside-ng/">wesside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/1-aircrack-ng/">aircrack-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecap-ng/">airdecap-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecloak-ng/">airdecloak-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airolib-ng/">airolib-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-besside-ng-crawler/">besside-ng-crawler</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-buddy-ng/">buddy-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-ivstools/">ivstools</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-kstats/">kstats</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-makeivs-ng/">makeivs-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-packetforge-ng/">packetforge-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-wpaclean/">wpaclean</a>(1)</b> <br/> <b>airventriloquist(8)</b></p>
