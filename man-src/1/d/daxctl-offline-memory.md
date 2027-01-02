---
title: "daxctl-offline-memory(1)"
name: "daxctl-offline-memory"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daxctl-offline-memory/"
description: "daxctl-offline-memory – Offline the memory for a device that is in system-ram mode"
---

<p>daxctl-offline-memory – Offline the memory for a device that is in system-ram mode</p> <h2>SYNOPSIS</h2>
<pre><code>daxctl offline-memory &lt;dax0.0&gt; [&lt;dax1.0&gt;...&lt;daxY.Z&gt;] [&lt;options&gt;]</code></pre><h2>EXAMPLES</h2>
<p>•Reconfigure dax0.0 to system-ram mode</p>
 <pre># daxctl reconfigure-device --mode=system-ram --human dax0.0
{
  &quot;chardev&quot;:&quot;dax0.0&quot;,
  &quot;size&quot;:&quot;7.87 GiB (8.45 GB)&quot;,
  &quot;target_node&quot;:2,
  &quot;mode&quot;:&quot;system-ram&quot;
}</pre> 
<p>•Offline the memory</p>
 <pre># daxctl offline-memory dax0.0
dax0.0: 62 sections offlined
offlined memory for 1 device</pre> <h2>DESCRIPTION</h2>
<p>Offline the memory sections associated with a device that has been converted to the system-ram mode. If one or more blocks are already offline, attempt to offline the remaining blocks. If all blocks were already offline, print a message and return success without actually doing anything.</p>
<p>This is complementary to the <i>daxctl-online-memory</i> command, and may be used when it is wished to offline the memory sections, but not convert the device back to <i>devdax</i> mode.</p> <h2>OPTIONS</h2>
<p>-r, --region=</p>
<p>Restrict the operation to devices belonging to the specified region(s). A device-dax region is a contiguous range of memory that hosts one or more /dev/daxX.Y devices, where X is the region id and Y is the device instance id.</p>
<p>-u, --human</p>
<p>By default the command will output machine-friendly raw-integer data. Instead, with this flag, numbers representing storage size will be formatted as human readable strings with units, other fields are converted to hexadecimal strings.</p>
<p>-v, --verbose</p>
<p>Emit more debug messages</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>daxctl-reconfigure-device(1),daxctl-online-memory[1]</p>
