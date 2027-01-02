---
title: "openvpn3-config-import(1)"
name: "openvpn3-config-import"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-config-import/"
description: "openvpn3-config-import – OpenVPN 3 Linux - Configuration File Importer"
---

<p>openvpn3-config-import - OpenVPN 3 Linux - Configuration File Importer</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 config-import -c FILE | --config FILE [-n NAME | --name NAME] [-p | --persistent]
openvpn3 config-import -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>Any VPN connection is based on a VPN configuration profile, which are managed by the <b>OpenVPN 3 Configuration Manager</b>. The <b>openvpn3 config-import</b> command enables pre-loading a configuration file into the configuration manager where additional host specific adjustments can be added on top of the imported configuration, in addition to grant access to the profile to other users.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>-c</b><i> FILE,<b></b></i><b><b> --config</b></b><i><b> FILE</b></i></dt> 
<dd>File name of the configuration profile to import</dd> 
<dt><b>-n</b><i> NAME,<b></b></i><b><b> --name</b></b><i><b> NAME</b></i></dt> 
<dd>Each configuration profile carries a human readable name. The default value is the configuration profile file name, but can be amended during import with this option.</dd> 
<dt><b>-p<b>,</b><b> --persistent</b></b></dt> 
<dd>By default, the configuration profile is kept in memory only, and it is wiped when the configuration manager service restarts. When adding this option the profile becomes persistent and will be automatically loaded each time the configuration manager starts.</dd> 
<dt><b>--tag</b><i> TAGNAME</i></dt> 
<dd>Attach a tag label to the imported configuration file. This may be used multiple times to add more tags.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-config-manage</b>(1) <b>openvpn3-config-acl</b>(1) <b>openvpn3-config-remove</b>(1) <b>openvpn3-config-dump</b>(1) <b>openvpn3-configs-list</b>(1) <b>openvpn3-session-start</b>(1)</p>
