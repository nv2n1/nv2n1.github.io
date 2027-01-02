---
title: "comitup(8)"
name: "comitup"
section: "8"
letter: "c"
url: "/docs/linux/man/8-comitup/"
description: "comitup – Manage wifi connections on headless, unconnected systems"
---

<p>comitup – Manage wifi connections on headless, unconnected systems</p> <h3>SYNOPSIS</h3>
<p>comitup [options]</p> <h3>DESCRIPTION</h3>
<p>The <b>comitup</b> service provides a means to establish a connection between a computer and a wifi access point, in the case where wifi is the only means available to access the computer.</p>
<p>On startup, the service will attempt to connect to wifi using established <a href="/docs/linux/man/8-networkmanager/">networkmanager</a>(8) connections. If this is not successful, <b>comitup</b> will establish a wifi hotspot with the name <i>comitup-&lt;nnn&gt;</i>, where &lt;nnn&gt; is a persistent number.</p>
<p>While the hotspot is active, a comitup-web(8) service is available to manage connecting to an access point. A captive portal environment is established to aid in discovery of the web service.</p>
<p>If two wifi interfaces are available, the hotspot will remain active on the first interface, and the internet connection will be made on the second. Otherwise, the hotspot will be replaced with the internet connection.</p>
<p>In all states, <a href="/docs/linux/man/8-avahi-daemon/">avahi-daemon</a>(8) is used to publish the mdns host name <i>comitup-&lt;nnn&gt;.local</i>, making the web service accessible as e.g. <i>http://comitup-123.local</i>, for systems supporting Zeroconf. For other systems, a <i>comitup</i> Workstation entry is published which is visible to Zeroconf browsing applications, allowing the IP address to be manually determined. The web service address is <i>http://10.41.0.1</i>.</p>
<p><b>comitup</b> logs to <i>/var/log/comitup.log</i>.</p> <h3>Options</h3>
<ul> <li><i>-h</i>, <i>–help</i> - Print help and exit</li> <li><i>-c</i>, <i>–check</i> - Check the wifi device configuration and exit</li> <li><i>-i</i>, <i>–info</i> - Print info about the current configuration, and exit</li> <li><i>-v</i>, <i>–verbose</i> - Increase logging to <i>/var/log/comitup.log</i></li>
</ul> <h3>D-Bus Interface</h3>
<p><b>Comitup</b> provides a D-Bus object which claims the name <i>com.github.davesteele.comitup</i> on the path <i>/com/github/davesteele/comitup</i>, supporting the interface <i>com.github.davesteele.comitup</i>. The interface includes the following methods.</p>
<dl> 
<dt>•</dt> 
<dd><i>get_info()</i></dd>
</dl> <p>Input: None</p>
<p>Output: <i>DICT_ENTRY</i></p>
<p>Return information about the current <b>Comitup</b> service. The keys are as follows:</p>
<ul> <li><i>version</i> - The package version.</li> <li><i>apname</i> - The currently configured AP hotspot name.</li> <li><i>hostnames</i> - A list of host names that are published for the service IP address.</li> <li><i>imode</i> - The current interface mode for comitup. This returns the string `single' or `router'. In `single' mode, the hotspot is terminated when <b>CONNECTED</b>. In `router' mode, the hotspot is retained, the upstream connection is made with the other wifi device, and traffic is routed between them. The web service is terminated when <b>CONNECTED</b>.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><i>access_points()</i></dd>
</dl> <p>Input: None</p>
<p>Output: Array of <i>DICT_ENTRY</i></p>
<p>Return a list of visible access points. This is represented as an array of D-Bus <i>DICT_ENTRY</i>. Each <i>DICT_ENTRY</i> contains strings associated with the following keys, <i>ssid</i>, <i>strength</i> (0 to 100) and <i>security</i> (<i>encrypted</i> or <i>unencrypted</i>).</p> <dl> 
<dt>•</dt> 
<dd><i>state()</i></dd>
</dl> <p>Input: None</p>
<p>Output: <i>state</i>, <i>connection</i></p>
<p>This returns strings for the current <b>comitup</b> state (either <b>HOTSPOT</b>, <b>CONNECTING</b>, or <b>CONNECTED</b>) and the <i>ssid</i> name for the current connection on the wifi device.</p> <dl> 
<dt>•</dt> 
<dd><i>connect()</i></dd>
</dl> <p>Input: <i>ssid</i>, <i>password</i></p>
<p>Output: None</p>
<p>Delete any existing connection for <i>ssid</i>, create a new connection, and attempt to connect to it. The password may be a zero length string if not needed.</p> <dl> 
<dt>•</dt> 
<dd><i>delete_connection()</i></dd>
</dl> <p>Input: <i>ssid</i></p>
<p>Output: None</p>
<p>Delete the connection for <i>ssid</i>. The system will not be able to reconnect using this connection.</p> <dl> 
<dt>•</dt> 
<dd><i>nuke()</i></dd>
</dl> <p>Input: None</p>
<p>Output: None</p>
<p>Perform a factory reset of Comitup information on the device, which consists of removing all WiFi connections, and restarting the service. Note that <i>enable_nuke</i> must be enabled in comitup.conf for this to succeed.</p> <h3>COPYRIGHT</h3>
<p>Comitup is Copyright (C) 2016-2019 David Steele &lt;steele@debian.org&gt;.</p> <h3>SEE ALSO</h3>
<p>comitup-conf(5), comitup-cli(1), comitup-web(8), comitup-watch(1)</p>
