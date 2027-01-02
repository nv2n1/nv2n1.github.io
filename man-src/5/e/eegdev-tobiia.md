---
title: "eegdev-tobiia(5)"
name: "eegdev-tobiia"
section: "5"
letter: "e"
url: "/docs/linux/man/5-eegdev-tobiia/"
description: "eegdev-tobiia – eegdev backend for Tobi Interface A"
---

<p>eegdev-tobiia – eegdev backend for Tobi Interface A</p> <h2>DESCRIPTION</h2>
<p>The <b>tobiia</b> plugin implements the backend for the eegdev library for reading from a Tobi Interface A device.</p> <h2>CONFIGURATION</h2>
<p>This plugin supports several options. The default value will be used if none of the configuration files nor the configuration string (see <b>egd_open</b>(3)) specify the option.</p>
<dl> 
<dt><b>host</b></dt> 
<dd>Indicates the URI of the server. The format should follow the following (standard) format &quot;server[:port]&quot;. The server part can be either an IPv4 address (XX.XX.XX.XX), an IPv6 address or an hostname. If an IPv6 address is used with port number, the address must be enclosed in square brackets (for example &quot;[2001:660:3003:2:a00:20ff:fe18:964c]:38500&quot;). The default value is &quot;localhost&quot;.</dd> 
<dt><b>port</b></dt> 
<dd>Indicates the port number to use to connect to the server if the host URI does not specify one. The default value is &quot;38500&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/eegdev/eegdev.conf</dt> 
<dd>Shared configuration file.</dd> 
<dt>/etc/eegdev/tobiia.conf</dt> 
<dd>Configuration file loaded when the <b>tobiia</b> plugin is used. The settings specified here overrides the settings in the shared configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>egd_open</b>(3), <b>eegdev-options</b>(5)</p>
