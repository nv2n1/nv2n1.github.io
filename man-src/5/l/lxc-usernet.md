---
title: "lxc-usernet(5)"
name: "lxc-usernet"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lxc-usernet/"
description: "lxc-usernet – unprivileged user network administration file."
---

<p>lxc-usernet – unprivileged user network administration file.</p> <h2>DESCRIPTION</h2>
<p><i>/etc/lxc/lxc-usernet</i> controls the limits which the program <b>lxc-user-nic</b> places on network interfaces which an unprivileged user may create.</p> <h3>CONFIGURATION</h3>
<p>This file consists of multiple entries, one per line, of the form:</p>
<p><b>user</b> <b>type</b> <b>bridge</b> <b>number</b></p>
<p>or</p>
<p><b>@group</b> <b>type</b> <b>bridge</b> <b>number</b></p>
<p>Where</p>
<dl> 
<dt><b>user</b></dt> 
<dd>is the username to whom this entry applies.</dd> 
<dt><b>@group</b></dt> 
<dd>is the groupname to which this entry applies.</dd> 
<dt><b>type</b></dt> 
<dd>is the type of network interface being allowed. Only veth is currently supported.</dd> 
<dt><b>bridge</b></dt> 
<dd>is the bridge to which the network interfaces may be attached, for instance <i>lxcbr0</i>.</dd> 
<dt><b>number</b></dt> 
<dd>is the number or quota of network interfaces of the given type which the given user or group may attach to the given bridge, for instance <i>2</i>.</dd>
</dl>
<p>Since a user can be specified both by username as well as one or more usergroups, it is possible that several configuration lines enable that user to create network interfaces. In such cases, any interfaces create are counted towards the quotas of the user or group in the order in which they appear in the file. If the quota of one line is full, the rest will be parsed until one is found or the end of the file.</p> <h2>SEE ALSO</h2>
<p><b>lxc</b>(1), <b><a href="/docs/linux/man/1-lxc-user-nic/">lxc-user-nic</a></b>(1)</p>
