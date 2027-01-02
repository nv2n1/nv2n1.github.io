---
title: "lctl-lfsck-query(8)"
name: "lctl-lfsck-query"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-lfsck-query/"
description: "lctl-lfsck_query – get Lustre File System Check global status"
---

<p>lctl-lfsck_query – get Lustre File System Check global status</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl lfsck_query</code></td> <td>[<b>-M</b>|<b>--device</b> <i>MDT_DEVICE</i>] [<b>-h</b>|<b>--help</b>] [<b>-t</b>|<b>--type</b> <i>LFSCK_TYPE</i>[,<i>LFSCK_TYPE</i>...]] [<b>-w</b>|<b>--wait</b>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Get the LFSCK global status via the specified MDT device. If &quot;-M&quot; option is not specified, it will select the available Lustre device on current server automatically. But if there are multiple devices on current server those belong to different Lustre filesystems, you need to specify the device (see -M option) explicitly.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-M</b>, <b>--device</b> <i>MDT_DEVICE</i></dt> 
<dd>Specify the MDT device on which the LFSCK runs or ever ran.</dd> 
<dt><b>-t</b>, <b>--type</b> <i>LFSCK_TYPE</i>[,<i>LFSCK_TYPE</i>...]</dt> 
<dd>Specify what kind(s) of LFSCK to be checked. If no type is given, the default is to check all types of LFSCK status. Valid types are a comma-separated list of one or more of: namespace, layout, all.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help.</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Do not return until there is no on-going LFSCK scanning on any target associated with this filesystem (MDT or OST).</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl-lfsck-query</b> is part of the <b>lustre</b>(7) filesystem package since release 2.9.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-lfsck-start</b>(8), <b>lctl-lfsck-stop</b>(8)</p>
