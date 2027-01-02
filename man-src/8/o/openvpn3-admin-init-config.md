---
title: "openvpn3-admin-init-config(8)"
name: "openvpn3-admin-init-config"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openvpn3-admin-init-config/"
description: "openvpn3-admin-journal – OpenVPN 3 Linux Administration - journal log reader"
---

<p>openvpn3-admin-journal - OpenVPN 3 Linux Administration - journal log reader</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3-admin init-config [OPTIONS]
openvpn3-admin init-config -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This is a configuration helper command, which will attempt to auto-detect features on the running system and configure OpenVPN 3 Linux accordingly.</p>
<p>The state directory used by the OpenVPN 3 Linux services will also have the ownership and access adjusted to match the requirements.</p>
<p>For systems with SELinux available, it will also ensure the SELinux file contexts of directories needed by OpenVPN 3 Linux services are correctly labelled.</p>
<p>By default, this command will not write any configuration files to disk. Only the state directory will be created if missing in addition to file and directory access being properly setup.</p>
<p>When this command is instructed to write configuration files, it will only do this if no configuration files are present. If this command is forced to write configuration files, it will only change settings needed to be modified. All other changes should be preserved.</p>
<p><i>NOTE</i> This command must be run as <i>root</i>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>--write-configs</b></dt> 
<dd>Write configuration files to disk with settings found needed. It will not overwrite any existing configuration files by default.</dd> 
<dt><b>--force</b></dt> 
<dd>Force this command to modify existing configuration files.</dd> 
<dt><b>--state-dir</b><i> DIRNAME</i></dt> 
<dd>Set the directory where OpenVPN 3 Linux will store the state and configuration files. By default this directory is <i>/var/lib/openvpn3</i>.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3-admin-log-service</b>(8) <b>openvpn3-admin-netcfg-service</b>(8) <b>openvpn3-service-log</b>(8)</p>
