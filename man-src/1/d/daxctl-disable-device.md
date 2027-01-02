---
title: "daxctl-disable-device(1)"
name: "daxctl-disable-device"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daxctl-disable-device/"
description: "daxctl-disable-device – Disables a devdax device"
---

<p>daxctl-disable-device – Disables a devdax device</p> <h2>SYNOPSIS</h2>
<pre><code>daxctl disable-device [&lt;options&gt;]</code></pre><h2>EXAMPLES</h2>
<p>•Disables dax0.1</p>
 <pre># daxctl disable-device dax0.1</pre> 
<p>•Disables all devices in region id 0</p>
 <pre># daxctl disable-device -r 0 all
disabled 3 devices</pre> <h2>DESCRIPTION</h2>
<p>Disables a dax device in <i>devdax</i> mode.</p> <h2>OPTIONS</h2>
<p>-r, --region=</p>
<p>Restrict the operation to devices belonging to the specified region(s). A device-dax region is a contiguous range of memory that hosts one or more /dev/daxX.Y devices, where X is the region id and Y is the device instance id.</p>
<p>-u, --human</p>
<p>By default the command will output machine-friendly raw-integer data. Instead, with this flag, numbers representing storage size will be formatted as human readable strings with units, other fields are converted to hexadecimal strings.</p>
<p>-v, --verbose</p>
<p>Emit more debug messages</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>daxctl-list(1),daxctl-reconfigure-device[1],daxctl-create-device[1]</p>
