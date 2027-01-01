---
title: "ndctl-update-firmware(1)"
name: "ndctl-update-firmware"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-update-firmware/"
description: "ndctl-update-firmware – update the firmware the given device"
---

<p>ndctl-update-firmware – update the firmware the given device</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl update-firmware &lt;dimm&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Provide a generic interface for updating NVDIMM firmware. The use of this depends on support for the NVDIMM &quot;family&quot; in libndctl, the kernel needs to enable that command set, and the device itself needs to implement the command. Use &quot;ndctl list -DF&quot; to interrogate if firmware update is enabled. For example:</p>

<pre>ndctl list -DFu -d nmem1
{
  &quot;dev&quot;:&quot;nmem1&quot;,
  &quot;id&quot;:&quot;cdab-0a-07e0-ffffffff&quot;,
  &quot;handle&quot;:&quot;0&quot;,
  &quot;phys_id&quot;:&quot;0&quot;,
  &quot;security&quot;:&quot;disabled&quot;,
  &quot;firmware&quot;:{
    &quot;current_version&quot;:&quot;0&quot;,
    &quot;can_update&quot;:true
  }
}</pre> <h2>OPTIONS</h2>
<p>&lt;dimm&gt;</p>
<p>A <i>nmemX</i> device name, or a dimm id number. Restrict the operation to the specified dimm(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --dimm option at all.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p>
<p>-f, --firmware</p>
<p>firmware file used to perform the update</p>
<p>-i, --force</p>
<p>Ignore in-progress Address Range Scrub and try to submit the firmware update, or ignore firmware activate arm overflows and force-arm devices.</p>
<p>-A, --arm</p>
<p>Arm a device for firmware activation. This is enabled by default when a firmware image is specified. Specify --no-arm to disable this default. Otherwise, without a firmware image, this option can be used to manually arm a device for firmware activate. When a device transitions from unarmed to armed the platform recalculates the firmware activation time and compares it against the maximum platform supported time. If the activation time would exceed the platform maximum the arm attempt is aborted:</p>

<pre>ndctl update-firmware --arm --bus=nfit_test.0 all
  Error: update firmware: nmem4: arm aborted, tripped overflow
[
  {
    &quot;dev&quot;:&quot;nmem1&quot;,
    &quot;id&quot;:&quot;cdab-0a-07e0-ffffffff&quot;,
    &quot;handle&quot;:&quot;0&quot;,
    &quot;phys_id&quot;:&quot;0&quot;,
    &quot;security&quot;:&quot;disabled&quot;,
    &quot;firmware&quot;:{
      &quot;current_version&quot;:&quot;0&quot;,
      &quot;can_update&quot;:true
    }
  },
  {
    &quot;dev&quot;:&quot;nmem3&quot;,
    &quot;id&quot;:&quot;cdab-0a-07e0-fffeffff&quot;,
    &quot;handle&quot;:&quot;0x100&quot;,
    &quot;phys_id&quot;:&quot;0x2&quot;,
    &quot;security&quot;:&quot;disabled&quot;,
    &quot;firmware&quot;:{
      &quot;current_version&quot;:&quot;0&quot;,
      &quot;can_update&quot;:true
    }
  },
  {
    &quot;dev&quot;:&quot;nmem2&quot;,
    &quot;id&quot;:&quot;cdab-0a-07e0-feffffff&quot;,
    &quot;handle&quot;:&quot;0x1&quot;,
    &quot;phys_id&quot;:&quot;0x1&quot;,
    &quot;security&quot;:&quot;disabled&quot;,
    &quot;firmware&quot;:{
      &quot;current_version&quot;:&quot;0&quot;,
      &quot;can_update&quot;:true
    }
  }
]
updated 3 nmems.</pre>
 <pre>It is possible, but not recommended, to ignore timeout overflows
with the --force option. At any point to view the 'armed' state of the
bus do:</pre> 
<pre>ndctl list -BF -b nfit_test.0
[
  {
    &quot;provider&quot;:&quot;nfit_test.0&quot;,
    &quot;dev&quot;:&quot;ndbus2&quot;,
    &quot;scrub_state&quot;:&quot;idle&quot;,
    &quot;firmware&quot;:{
      &quot;activate_method&quot;:&quot;suspend&quot;,
      &quot;activate_state&quot;:&quot;overflow&quot;
    }
  }
]</pre>
<p>-D, --disarm</p>
<p>Disarm devices after uploading the firmware file, or manually disarm devices when a firmware image is not specified. --no-disarm is not accepted.</p>
<p>-v, --verbose</p>
<p>Emit debug messages for the namespace check process.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
