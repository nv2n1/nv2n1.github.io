---
title: "comitup-conf(5)"
name: "comitup-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-comitup-conf/"
description: "comitup.conf – Comitup configuration file format"
---

<p>comitup.conf – Comitup configuration file format</p> <h3>DESCRIPTION</h3>
<p>The <i>comitup.conf</i> file configures the wifi management service comitup(8). It is located in the <i>/etc/</i> directory.</p> <h3>PARAMETERS</h3>
<dl> 
<dt>•</dt> 
<dd><i>ap_name</i>: By default, comitup will create a hotspot named <b>comitup-&lt;nnn&gt;</b>, publish an <a href="/docs/linux/man/8-avahi-daemon/">avahi-daemon</a>(8) host entry for <b>comitup-&lt;nnn&gt;</b>, and establish an mdns identity for <b>comitup-&lt;nnn&gt;.local</b>. Setting this parameter will change the <b>comitup</b> string with one of the users choosing. If the configuration variable contains an &lt;nnn&gt; string, with between one and four “n’s”, it will be replaced with a persistent, random number. Similarly, the string &lt;hostname&gt; is replaced with the computer’s hostname.</dd>
</dl> <p>For the Avahi Service Discovery publication to work correctly, the name should be ASCII, with no special characters or white space.</p> <ul> <li><i>ap_password</i>: If this parameter is defined in the configuration file, then the comitup hotspot will require that any connection to the hotspot be authenticated, using this password.</li> <li><i>web_service</i>: This defines a user web service to be controlled by <b>comitup</b>. This service will be disabled in the <b>HOTSPOT</b> state in preference of the comitup web service, and will be enabled in the <b>CONNECTED</b> state. This should be the name of the systemd web service, such as <i>apache2.service</i> or <i>nginx.service</i>. This defaults to a null string, meaning no service is controlled.</li> <li><i>service_name</i>: This defines the mdns service name advertised by <b>comitup</b>. This defaults to “comitup”, and will be advertised as “_comitup._tcp”.</li> <li><i>enable_appliance_mode</i>: By default, comitup will use multiple wifi interfaces, if available, to connect to the local hotspot and to the internet simultaneously. Setting this to something other than “true” will limit comitup to the first wifi interface.</li>
</ul> <p>This is experimental.</p> <dl> 
<dt>•</dt> 
<dd><i>external_callback</i>:</dd>
</dl> <p>The path to an external script that is called on comitup state changes. It will include a single argument, either `HOTSPOT', `CONNECTING', or `CONNECTED'. The script will run as the owning user and group.</p> <dl> 
<dt>•</dt> 
<dd><i>primary_wifi_device</i>;</dd>
</dl> <p>Override the default choice for the primary WiFi device to use.</p> <dl> 
<dt>•</dt> 
<dd><i>verbose</i>:</dd>
</dl> <p>Set to `1' (or `yes' or `true') to enable more verbose logging.</p> <dl> 
<dt>•</dt> 
<dd><i>enable_nuke</i>:</dd>
</dl> <p>Set to `1' (or `yes' or `true') to enable a hardware-based factory reset function. This will cause all WiFi connection settings to be deleted. On a Raspberry Pi, short out pins 39 and 40 on the GPIO header for three seconds to invoke. The green LED will flash three times to indicate success.</p>
<p>This capability is also availble via <i>comitup-cli</i> and the D-BUS interface.</p> <dl> 
<dt>•</dt> 
<dd><i>ipv6_link_local</i>;</dd>
</dl> <p>Set to `1' to force Comitup to create only “link-local” IPv6 addresses for the upstream WiFi connection, affording a higher level of protection for that link. “link-local” addresses cannot route to the Internet. Delete existing connections after changing the value of this parameter.</p> <h3>COPYRIGHT</h3>
<p>Comitup is Copyright (C) 2016-2021 David Steele &lt;steele@debian.org&gt;</p> <h3>SEE ALSO</h3>
<p>comitup(8), comitup-cli(1), comitup-web(8)</p>
