---
title: "daxctl-online-memory(1)"
name: "daxctl-online-memory"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daxctl-online-memory/"
description: "daxctl-online-memory – Online the memory for a device that is in system-ram mode"
---

<p>daxctl-online-memory – Online the memory for a device that is in system-ram mode</p> <h2>SYNOPSIS</h2>
<pre><code>daxctl online-memory &lt;dax0.0&gt; [&lt;dax1.0&gt;...&lt;daxY.Z&gt;] [&lt;options&gt;]</code></pre><h2>EXAMPLES</h2>
<p>•Reconfigure dax0.0 to system-ram mode, don’t online the memory</p>
 <pre># daxctl reconfigure-device --mode=system-ram --no-online --human dax0.0
{
  &quot;chardev&quot;:&quot;dax0.0&quot;,
  &quot;size&quot;:&quot;7.87 GiB (8.45 GB)&quot;,
  &quot;target_node&quot;:2,
  &quot;mode&quot;:&quot;system-ram&quot;
}</pre> 
<p>•Online the memory separately</p>
 <pre># daxctl online-memory dax0.0
dax0.0: 62 new sections onlined
onlined memory for 1 device</pre> 
<p>•Onlining memory when some sections were already online</p>
 <pre># daxctl online-memory dax0.0
dax0.0: 1 section already online
dax0.0: 61 new sections onlined
onlined memory for 1 device</pre> <h2>DESCRIPTION</h2>
<p>Online the memory sections associated with a device that has been converted to the system-ram mode. If one or more blocks are already online, print a message about them, and attempt to online the remaining blocks.</p>
<p>This is complementary to the <i>daxctl-reconfigure-device</i> command, when used with the <i>--no-online</i> option to skip onlining memory sections immediately after the reconfigure. In these scenarios, the memory can be onlined at a later time using <i>daxctl-online-memory</i>.</p> <h2>OPTIONS</h2>
<p>-r, --region=</p>
<p>Restrict the operation to devices belonging to the specified region(s). A device-dax region is a contiguous range of memory that hosts one or more /dev/daxX.Y devices, where X is the region id and Y is the device instance id.</p>
<p>--no-movable</p>
<p><i>--movable</i> is the default. This can be overridden to online new memory such that it is not <i>movable</i>. This allows any allocation to potentially be served from this memory. This may preclude subsequent removal. With the <i>--movable</i> behavior (which is default), kernel allocations will not consider this memory, and it will be reserved for application use.</p>
<p>-u, --human</p>
<p>By default the command will output machine-friendly raw-integer data. Instead, with this flag, numbers representing storage size will be formatted as human readable strings with units, other fields are converted to hexadecimal strings.</p>
<p>-v, --verbose</p>
<p>Emit more debug messages</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>daxctl-reconfigure-device(1),daxctl-offline-memory[1]</p>
