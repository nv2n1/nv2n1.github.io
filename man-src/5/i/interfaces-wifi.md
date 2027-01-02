---
title: "interfaces-wifi(5)"
name: "interfaces-wifi"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-wifi/"
description: "interfaces-wifi – WiFi vocabulary for the interfaces(5) file format"
---

<p><b>interfaces-wifi</b> - WiFi vocabulary for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>Wi-Fi (the IEEE 802.11 family of protocols) is a commonly used wireless networking standard. The following options allow for configuration of Wi-Fi client interfaces.</p>
<p>WPA-secured networks are managed using <b><a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a></b>(8), while insecure networks are managed directly with <b><a href="/docs/linux/man/8-iwconfig/">iwconfig</a></b>(8).</p> <h2>WIFI-RELATED OPTIONS</h2>
<p><b>wifi-config-path</b> <i>path</i></p>
<p>Denotes the absolute <i>path</i> to a <b>wpa_supplicant</b> configuration file. If no path is given, <i>/run/wpa_supplicant.&lt;interface&gt;.conf</i> will be used for a temporary configuration file. This option may not be used with other configuration options.</p>
<p><b>wifi-ssid</b> <i>ssid</i></p>
<p>The SSID the Wi-Fi client should connect to.</p>
<p><b>wifi-psk</b> <i>psk</i></p>
<p>The passphrase for connecting to the Wi-Fi network. If unset, the client will connect without WPA2 encryption.</p> <h2>EXAMPLES</h2>
<p>A typical setup may involve connecting to a home and work network. To achieve this, we can define a pair of virtual interfaces called <b>wifi-home</b> and <b>wifi-work</b>, which connect to their respective wifi networks:</p>
 <pre>iface wifi-home
	use dhcp
	wifi-ssid HomeNetwork
	wifi-psk ExamplePassphrase
iface wifi-work
	use dhcp
	wifi-config-path /etc/network/wpa-work.conf</pre> <p>The virtual interfaces can be used with <b>ifup</b> and <b>ifdown</b>:</p>
 <pre># ifup wlan0=wifi-home
# ifdown wlan0
# ifup wlan0=wifi-work</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iwconfig/">iwconfig</a></b>(8) <br/> <b><a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Ariadne Conill &lt;ariadne@dereferenced.org&gt;</p>
