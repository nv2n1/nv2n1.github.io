---
title: "semanage-node(8)"
name: "semanage-node"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-node/"
description: "semanage-node – SELinux Policy Management node mapping tool"
---

<p><code>semanage-node -- SELinux Policy Management node mapping tool</code></p>
<h2>Synopsis</h2>
<p><code>semanage node [-h] [-n] [-N] [-S STORE] [ --add -M NETMASK -p PROTOCOL -t TYPE -r RANGE node | --delete -M NETMASK -p PROTOCOL node | --deleteall | --extract | --list [-C] | --modify -M NETMASK -p PROTOCOL -t TYPE -r RANGE node ]</code> </p>
<h2>Description</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. semanage controls the ipaddress to node type definitions. </p>
<h2>Options</h2>
<dl>
<dt><i>-h, --help</i></dt>
<dd>show this help message and exit</dd>
<dt><i>-n, --noheading</i></dt>
<dd>Do not print heading when listing the specified object type</dd>
<dt><i>-N, --noreload</i></dt>
<dd>Do not reload policy after commit</dd>
<dt><i>-S STORE, --store STORE</i></dt>
<dd>Select an alternate SELinux Policy Store to manage</dd>
<dt><i>-C, --locallist</i></dt>
<dd>List local customizations</dd>
<dt><i>-a, --add</i></dt>
<dd>Add a record of the specified object type</dd>
<dt><i>-d, --delete</i></dt>
<dd>Delete a record of the specified object type</dd>
<dt><i>-m, --modify</i></dt>
<dd>Modify a record of the specified object type</dd>
<dt><i>-l, --list</i></dt>
<dd>List records of the specified object type</dd>
<dt><i>-E, --extract</i></dt>
<dd>Extract customizable commands, for use within a transaction</dd>
<dt><i>-D, --deleteall</i></dt>
<dd>Remove all local customizations</dd>
<dt><i>-M NETMASK, --netmask NETMASK</i></dt>
<dd>Network Mask</dd>
<dt><i>-t TYPE, --type TYPE</i></dt>
<dd>SELinux type for the object</dd>
<dt><i>-r RANGE, --range RANGE</i></dt>
<dd>MLS/MCS Security Range (MLS/MCS Systems only) SELinux Range for SELinux login mapping defaults to the SELinux user record range. SELinux Range for SELinux user defaults to s0.</dd>
<dt><i>-p PROTO, --proto PROTO</i></dt>
<dd>Protocol for the specified port (tcp|udp) or internet protocol version for the specified node (ipv4|ipv6). </dd>
</dl>
