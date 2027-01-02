---
title: "openvpn3-config-remove(1)"
name: "openvpn3-config-remove"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-config-remove/"
description: "openvpn3-config-remove – OpenVPN 3 Linux - Delete Configuration Profile"
---

<p>openvpn3-config-remove - OpenVPN 3 Linux - Delete Configuration Profile</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 config-remove -o DBUS-PATH | --path DBUS-PATH | --config CONFIG-NAME [--force]
openvpn3 config-remove -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This will delete an imported configuration profile from the configuration manager.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>-o</b><i> DBUS-PATH,<b></b></i><b><b> --path</b></b><i><b> DBUS-PATH</b></i></dt> 
<dd>D-Bus configuration path to the configuration to delete. This can be found in <b>openvpn3 configs-list</b>.</dd> 
<dt><b>--config-path</b><i> DBUS-PATH</i></dt> 
<dd>Alias for <b>--path</b>.</dd> 
<dt><b>-c</b><i> CONFIG-NAME,<b></b></i><b><b> --config</b></b><i><b> CONFIG-NAME</b></i></dt> 
<dd>Can be used instead of <b>--path</b> where the configuration profile name is given instead. Available configuration names can be found via <b>openvpn3 configs-list</b>.</dd> 
<dt><b>--force</b></dt> 
<dd>By default, the user must type in a confirmation before the configuration is deleted. By adding this option, the configuration will be deleted instantly without any user interaction.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-config-import</b>(1) <b>openvpn3-configs-list</b>(1)</p>
