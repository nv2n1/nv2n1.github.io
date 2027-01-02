---
title: "lctl-lfsck_stop(8)"
name: "lctl-lfsck_stop"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-lfsck_stop/"
description: "lctl-lfsck_stop – stop the online Lustre File System Check"
---

<p>lctl-lfsck_stop – stop the online Lustre File System Check</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl lfsck_stop</code></td> <td>[<b>-M</b>|<b>--device</b> {<i>MDT</i>,<i>OST</i>}<i>_DEVICE</i>] [<b>-A</b>|<b>--all</b>] [<b>-h</b>|<b>--help</b>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Stop LFSCK on the specified MDT or OST device.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-M</b>, <b>--device</b> {<b><i>MDT</i>,<i>OST</i>}<i>_DEVICE</i></b></dt> 
<dd>The MDT or OST device to stop LFSCK/scrub on. If -M option is not specified, it will select the available Lustre device on current server automatically. But under the following cases you need to specify the device (see &quot;-M&quot; option) explicitly: if there are multiple devices on current server those belong to different Lustre filesystems, or if -A option is not specified and there are multiple devices on current server.</dd> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Stop LFSCK on all available devices in the system by single LFSCK command. Such LFSCK command can be executed on any MDT device in the system.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl-lfsck-stop</b> is part of the <b>lustre</b>(7) filesystem package since release 2.3.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-lfsck-query</b>(8), <b>lctl-lfsck-start</b>(8)</p>
