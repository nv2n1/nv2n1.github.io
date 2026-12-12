---

title: "reaver(1)"
name: "reaver"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reaver/"
description: "Reaver – WPS Cracker"
---

<p> <code>Reaver</code> &#8211; WPS Cracker</p>
<h2>SYNOPSIS</h2>
<p> <code>reaver -i &lt;interface&gt; -b &lt;target bssid&gt; -vv</code></p>
<h2>DESCRIPTION</h2>
<p> Reaver implements a brute force attack against WiFi Protected Setup which can crack the WPS pin of an access point in a matter of hours and subsequently recover the WPA/WPA2 passphrase. </p>
<p> Specifically, Reaver targets the registrar functionality of WPS, which is flawed in that it only takes 11,000 attempts to guess the correct WPS pin in order to become a WPS registrar. Once registred as a registrar with the access point, the access point will give you the WPA passphrase.</p>
<h2>OPTIONS</h2>
<dl>
<dd> <code>-m, --mac=&lt;mac&gt;</code></dd>
<dl>
<dd> MAC of the host system (should be resolved automatically)</dd></dl>
</dl>
<dl>
<dd> <code>-e, --essid=&lt;ssid&gt;</code></dd>
<dl>
<dd> ESSID of the target AP. Unless cloaked, this will be resolved automatically.</dd></dl>
</dl>
<dl>
<dd> <code>-c, --channel=&lt;channel&gt;</code></dd>
<dl>
<dd> Set the 802.11 channel for the interface (implies -f)</dd></dl>
</dl>
<dl>
<dd> <code>-o, --out-file=&lt;file&gt;</code></dd>
<dl>
<dd> Send output to a log file [default: stdout]</dd></dl>
</dl>
<dl>
<dd> <code>-f, --fixed</code></dd>
<dl>
<dd> Disable channel hopping</dd></dl>
</dl>
<dl>
<dd> <code>-5, --5ghz</code></dd>
<dl>
<dd> Use 5GHz 802.11 channels</dd></dl>
</dl>
<dl>
<dd> <code>-v, --verbose</code></dd>
<dl>
<dd> Display non-critical warnings (-vv for more)</dd></dl>
</dl>
<dl>
<dd> <code>-q, --quiet</code></dd>
<dl>
<dd> Only display critical messages</dd></dl>
</dl>
<dl>
<dd> <code>-i, --interface=&lt;wlan&gt;</code></dd>
<dl>
<dd> Name of the monitor-mode interface to use</dd></dl>
</dl>
<dl>
<dd> <code>-b, --bssid=&lt;mac&gt;</code></dd>
<dl>
<dd> BSSID of the target AP</dd></dl>
</dl>
<dl>
<dd> <code>-p, --pin=&lt;wps pin&gt;</code></dd>
<dl>
<dd> Use the specified WPS pin</dd></dl>
</dl>
<dl>
<dd> <code>-h, --help</code></dd>
<dl>
<dd> Show help</dd></dl>
</dl>
<h2>AUTHOR</h2>
<p> This manual page was written by Craig Heffner &lt;cheffner [at] tacnetsol.com&gt;, Tactical Network Solutions. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL. </p>
