---
title: "openvpn3-config-dump(1)"
name: "openvpn3-config-dump"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-config-dump/"
description: "openvpn3-config-dump – OpenVPN 3 Linux - Configuration Dump"
---

<p>openvpn3-config-dump - OpenVPN 3 Linux - Configuration Dump</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 config-dump -o DBUS-PATH | --path DBUS-PATH | --config CONFIG-NAME [--json]
openvpn3 config-dump -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This will dump the contents of the OpenVPN configuration profile which was imported to the terminal. It will not carry any information added via <b>openvpn3 config-manage</b>.</p>
<p>If the configuration profile has been locked down via <b>openvpn3 config-acl</b> users granted access to this configuration profile will not be able to see the contents of the configuration profile.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>-o</b><i> DBUS-PATH,<b></b></i><b><b> --path</b></b><i><b> DBUS-PATH</b></i></dt> 
<dd>D-Bus configuration path to the configuration to show. This can be found in <b>openvpn3 configs-list</b>.</dd> 
<dt><b>--config-path</b><i> DBUS-PATH</i></dt> 
<dd>Alias for <b>--path</b>.</dd> 
<dt><b>-c</b><i> CONFIG-NAME,<b></b></i><b><b> --config</b></b><i><b> CONFIG-NAME</b></i></dt> 
<dd>Can be used instead of <b>--path</b> where the configuration profile name is given instead. Available configuration names can be found via <b>openvpn3 configs-list</b>.</dd> 
<dt><b>--json</b></dt> 
<dd>Use JSON formatting of the output instead of text/plain.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-config-acl</b>(1) <b>openvpn3-config-import</b>(1) <b>openvpn3-configs-list</b>(1)</p>
