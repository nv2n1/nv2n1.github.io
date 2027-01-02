---
title: "lctl-device_list(8)"
name: "lctl-device_list"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-device_list/"
description: "lctl-device_list – show all local Lustre Object Based Devices"
---

<p>lctl-device_list – show all local Lustre Object Based Devices</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl device_list</code></td> <td>[<b>--target</b>|<b>-t</b>] [<b>--yaml</b>|<b>-y</b>]</td> </tr>
</table><table> <tr> <td><code>lctl dl</code></td> <td>is the same command.</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lctl device_list</b> reports details about the local Lustre OBDs. The information reported for the OBD are the type, name, and UUID. Also reported are the device number, status and reference count of the OBD device. The device number is needed for lctl --device argument.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--target</b></dt> 
<dd>Retrieve the servers' export NID that communicates with the local OBD.</dd> 
<dt><b>-y</b>, <b>--yaml</b></dt> 
<dd>An option provided so that the OBD information can be provided in YAML format</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lctl --device_list -t -y</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl device_list</b> and <b>lctl dl</b> are subcommands of <b>lctl</b>(8) and are distributed as part of the <b>lustre</b>(7) filesystem package. <b>lctl device_list</b> was added in release 0.6.0 <b>lctl dl</b> was added in release 0.5.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl</b>(8)</p>
