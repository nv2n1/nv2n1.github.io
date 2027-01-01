---

title: "reaver(1)"
name: "reaver"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reaver/"
description: "Reaver – WPS Cracker"
---

<p><b>Reaver</b> - WPS Cracker</p> <h2>SYNOPSIS</h2>
<pre><code>reaver -i &lt;interface&gt; -b &lt;target bssid&gt; -vv</code></pre><h2>DESCRIPTION</h2>
<p>Reaver implements a brute force attack against WiFi Protected Setup which can crack the WPS pin of an access point in a matter of hours and subsequently recover the WPA/WPA2 passphrase.</p>
<p>Specifically, Reaver targets the registrar functionality of WPS, which is flawed in that it only takes 11,000 attempts to guess the correct WPS pin in order to become a WPS registrar. Once registred as a registrar with the access point, the access point will give you the WPA passphrase.</p> <h2>OPTIONS</h2>
<p><b>-m, --mac=&lt;mac&gt;</b></p><p>MAC of the host system (should be resolved automatically)</p> 
<p><b>-e, --essid=&lt;ssid&gt;</b></p><p>ESSID of the target AP. Unless cloaked, this will be resolved automatically.</p> 
<p><b>-c, --channel=&lt;channel&gt;</b></p><p>Set the 802.11 channel for the interface (implies -f)</p> 
<p><b>-o, --out-file=&lt;file&gt;</b></p><p>Send output to a log file [default: stdout]</p> 
<p><b>-f, --fixed</b></p><p>Disable channel hopping</p> 
<p><b>-5, --5ghz</b></p><p>Use 5GHz 802.11 channels</p> 
<p><b>-v, --verbose</b></p><p>Display non-critical warnings (-vv for more)</p> 
<p><b>-q, --quiet</b></p><p>Only display critical messages</p> 
<p><b>-i, --interface=&lt;wlan&gt;</b></p><p>Name of the monitor-mode interface to use</p> 
<p><b>-b, --bssid=&lt;mac&gt;</b></p><p>BSSID of the target AP</p> 
<p><b>-p, --pin=&lt;wps pin&gt;</b></p><p>Use the specified WPS pin</p> 
<p><b>-h, --help</b></p><p>Show help</p> <h2>AUTHOR</h2>
<p>This manual page was written by Craig Heffner &lt;cheffner@tacnetsol.com&gt;, Tactical Network Solutions. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
