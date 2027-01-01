---
title: "cxl-update-firmware(1)"
name: "cxl-update-firmware"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-update-firmware/"
description: "cxl-update-firmware – update the firmware on a CXL memdev"
---

<p>cxl-update-firmware – update the firmware on a CXL memdev</p> <h2>SYNOPSIS</h2>
<pre><code>cxl update-firmware &lt;mem0&gt; [&lt;mem1&gt;..&lt;memN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Update the firmware on one or more CXL mem devices. The mem devices must support the set of firmware related mailbox commands.</p>
<p>This command doesn’t directly issue the transfer / activate firmware mailbox commands. Instead, the kernel’s firmware loader facility is used to provide the kernel with the data, and the kernel handles performing the actual update while also managing time slicing the transfer w.r.t. other background commands.</p> <h2>EXAMPLE</h2> <pre># cxl update-firmware mem0 -F firmware.bin -w
[
  {
    &quot;memdev&quot;:&quot;mem0&quot;,
    &quot;pmem_size&quot;:1073741824,
    &quot;ram_size&quot;:1073741824,
    &quot;serial&quot;:0,
    &quot;numa_node&quot;:0,
    &quot;host&quot;:&quot;cxl_mem.0&quot;,
    &quot;firmware&quot;:{
      &quot;num_slots&quot;:3,
      &quot;active_slot&quot;:2,
      &quot;online_activate_capable&quot;:false,
      &quot;slot_1_version&quot;:&quot;cxl_test_fw_001&quot;,
      &quot;slot_2_version&quot;:&quot;cxl_test_fw_002&quot;,
      &quot;slot_3_version&quot;:&quot;cxl_test_new_fw&quot;,
      &quot;fw_update_in_progress&quot;:false
    }
  }
]
firmware update completed on 1 mem device</pre> <h2>OPTIONS</h2>
<p>-b, --bus=</p>
<p>Restrict the operation to the specified bus.</p>
<p>-F, --firmware-file</p>
<p>Firmware image file to use for the update.</p>
<p>-c, --cancel</p>
<p>Attempt to abort an in-progress firmware update. This may fail depending on what stage the update process is in.</p>
<p>-w, --wait</p>
<p>By default, the update-firmware command only initiates the firmware update, and returns, while the update operation happens asynchronously in the background. This option makes the firmware update command synchronous by waiting for it to complete before returning.</p> <pre>If --wait is passed in without an accompanying firmware-file,
it will initiate a wait on any current in-progress firmware
updates, and then return.</pre> <p>-v, --verbose</p>
<p>Emit more debug messages</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-list(1),</p>
