---
title: "openvpn3-config-acl(1)"
name: "openvpn3-config-acl"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-config-acl/"
description: "openvpn3-config-acl – OpenVPN 3 Linux Management - Configuration Access Control"
---

<p>openvpn3-config-acl - OpenVPN 3 Linux Management - Configuration Access Control</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 config-acl -o DBUS-PATH | --path DBUS-PATH | --config CONFIG-NAME [OPTIONS]
openvpn3 config-acl -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>Each configuration profile has its own Access Control List associated with it. This enables a configuration profile to be shared by more users in a more controlled way, where specific or all users can be granted access to start new VPN sessions of pre-loaded configurations. It can also be used to restrict users from viewing the contents of the configuration profile while still being able to start VPN sessions.</p>
<p>All options below can be used together. If the <b>--show</b> option is used, it will list the current Access Control List after any changes has been performed.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>-o</b><i> DBUS-PATH,<b></b></i><b><b> --path</b></b><i><b> DBUS-PATH</b></i></dt> 
<dd>D-Bus configuration path to the configuration to manage the ACL. This can be found in <b>openvpn3 configs-list</b>.</dd> 
<dt><b>--config-path</b><i> DBUS-PATH</i></dt> 
<dd>Alias for <b>--path</b>.</dd> 
<dt><b>-c</b><i> CONFIG-NAME,<b></b></i><b><b> --config</b></b><i><b> CONFIG-NAME</b></i></dt> 
<dd>Can be used instead of <b>--path</b> where the configuration profile name is given instead. Available configuration names can be found via <i>openvpn3 configs-list`</i>.</dd> 
<dt><b>-s<i>,</i><b> --show</b></b></dt> 
<dd>Show the currently active ACL.</dd> 
<dt><b>-G</b><i> USER,<b></b></i><b><b> --grant</b></b><i><b> USER</b></i></dt> 
<dd>Grant the given user read-only access to this configuration profile. The USER argument can be either UID or username belonging to the system.</dd> 
<dt><b>-R</b><i> USER,<b></b></i><b><b> --revoke</b></b><i><b> USER</b></i></dt> 
<dd>Revoke access on this configuration profile for the given user. The USER argument can be either UID or username belonging to the system.</dd> 
<dt><b>--public-access</b><i> BOOL</i></dt> 
<dd>Grant all users on the system read-only access to this configuration profile. This effectively disables the more fine-grained access control provided via <b>--grant</b>. Valid argument values: <b>true</b>, <b>false</b></dd> 
<dt><b>-T</b><i> BOOL,<b></b></i><b><b> --transfer-owner-session</b></b><i><b> BOOL</b></i></dt> 
<dd>If another user is granted access to the configuration profile, that user will be the owner of the VPN session when started. Setting this flag to true will transfer the ownership back to the profile owner while granting the user starting the session rights to also manage the session. See <b>openvpn3-session-acl</b>(1) for details on the session ACLs.</dd> 
<dt><b>--lock-down</b><i> BOOL</i></dt> 
<dd>Locks down the configuration profile so it can only be used to start new VPN sessions by users granted access. Only the configuration profile owner can now show the profile contents via <b>openvpn3 config-dump</b>. Valid argument values: <b>true</b>, <b>false</b></dd> 
<dt><b>-S<b>,</b><b> --seal</b></b></dt> 
<dd>This seals the configuration profile for everyone, making the configuration profile effectively read-only, even for the owner. A configuration profile <i>cannot</i> be unsealed.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-config-import</b>(1) <b>openvpn3-config-manage</b>(1) <b>openvpn3-config-dump</b>(1) <b>openvpn3-configs-list</b>(1) <b>openvpn3-session-acl</b>(1)</p>
