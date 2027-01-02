---
title: "openvpn3-configs-list(1)"
name: "openvpn3-configs-list"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-configs-list/"
description: "openvpn3-configs-list – OpenVPN 3 Linux - List Configuration Profiles"
---

<p>openvpn3-configs-list - OpenVPN 3 Linux - List Configuration Profiles</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 configs-list -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>Lists all imported VPN configuration profiles, including configuration names and D-Bus configuration paths. It will only enlist configuration profiles which a user has been granted access to or owns.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>--count</b></dt> 
<dd>Instead of listing all configuration profiles, only report the number of configuration profiles found. This will also consider any filters used.</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Provide more details about each configuration profile available.</dd> 
<dt><b>--json</b></dt> 
<dd>Format the output as machine-readable JSON</dd> 
<dt><b>--filter-config</b><i> NAME-PREFIX</i></dt> 
<dd>Filter the list of configuration profiles to only consider profiles starting with the given prefix value.</dd> 
<dt><b>--filter-tag</b><i> TAG-VALUE</i></dt> 
<dd>Filter the list of configuration profiles to only consider profiles assigned with the given tag value.</dd> 
<dt><b>--filter-owner</b><i> OWNER</i></dt> 
<dd>Filter the list of configuration profiles to only consider profiles owned by the given user. Only profiles accessible by the calling user will be listed.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-config-import</b>(1)</p>
