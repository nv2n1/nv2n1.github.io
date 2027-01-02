---
title: "daxctl-create-device(1)"
name: "daxctl-create-device"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daxctl-create-device/"
description: "daxctl-create-device – Create a devdax device"
---

<p>daxctl-create-device – Create a devdax device</p> <h2>SYNOPSIS</h2>
<pre><code>daxctl create-device [&lt;options&gt;]</code></pre><h2>EXAMPLES</h2>
<p>•Creates dax0.1 with 4G of size</p>
 <pre># daxctl create-device -s 4G
[
  {
    &quot;chardev&quot;:&quot;dax0.1&quot;,
    &quot;size&quot;:4294967296,
    &quot;target_node&quot;:0,
    &quot;mode&quot;:&quot;devdax&quot;
  }
]</pre> 
<p>•Creates devices with fully available size on all regions</p>
 <pre># daxctl create-device -u
[
  {
    &quot;chardev&quot;:&quot;dax0.1&quot;,
    &quot;size&quot;:&quot;15.63 GiB (16.78 GB)&quot;,
    &quot;target_node&quot;:0,
    &quot;mode&quot;:&quot;devdax&quot;
  },
  {
    &quot;chardev&quot;:&quot;dax1.1&quot;,
    &quot;size&quot;:&quot;15.63 GiB (16.78 GB)&quot;,
    &quot;target_node&quot;:1,
    &quot;mode&quot;:&quot;devdax&quot;
  }
]</pre> 
<p>•Creates dax0.1 with fully available size on region id 0</p>
 <pre># daxctl create-device -r 0 -u
{
  &quot;chardev&quot;:&quot;dax0.1&quot;,
  &quot;size&quot;:&quot;15.63 GiB (16.78 GB)&quot;,
  &quot;target_node&quot;:0,
  &quot;mode&quot;:&quot;devdax&quot;
}</pre> <h2>DESCRIPTION</h2>
<p>Creates dax device in <i>devdax</i> mode in dynamic regions. The resultant can also be convereted to the <i>system-ram</i> mode which arranges for the dax range to be hot-plugged into the system as regular memory.</p>
<p><i>daxctl create-device</i> expects that the BIOS or kernel defines a range in the EFI memory map with EFI_MEMORY_SP. The resultant ranges mean that it’s 100% capacity is reserved for applications.</p> <h2>OPTIONS</h2>
<p>-r, --region=</p>
<p>Restrict the operation to devices belonging to the specified region(s). A device-dax region is a contiguous range of memory that hosts one or more /dev/daxX.Y devices, where X is the region id and Y is the device instance id.</p>
<p>-s, --size=</p>
<p>For regions that support dax device cretion, set the device size in bytes. Otherwise it defaults to the maximum size specified by region. This option supports the suffixes &quot;k&quot; or &quot;K&quot; for KiB, &quot;m&quot; or &quot;M&quot; for MiB, &quot;g&quot; or &quot;G&quot; for GiB and &quot;t&quot; or &quot;T&quot; for TiB.</p> <pre>The size must be a multiple of the region alignment.</pre> <p>-a, --align</p>
<p>Applications that want to establish dax memory mappings with page table entries greater than system base page size (4K on x86) need a device that is sufficiently aligned. This defaults to 2M. Note that &quot;devdax&quot; mode enforces all mappings to be aligned to this value, i.e. it fails unaligned mapping attempts.</p>
<p>--input</p>
<p>Applications that want to select ranges assigned to a device-dax instance, or wanting to establish previously created devices, can pass an input JSON file. The file option lets a user pass a JSON object similar to the one listed with &quot;daxctl list&quot;.</p> <pre>The device name is not re-created, but if a &quot;chardev&quot; is passed in
the JSON file, it will use that to get the region id.</pre>  <pre>Note that the JSON content in the file cannot be an array of
JSON objects but rather a single JSON object i.e. without the
array enclosing brackets.</pre> <p>-u, --human</p>
<p>By default the command will output machine-friendly raw-integer data. Instead, with this flag, numbers representing storage size will be formatted as human readable strings with units, other fields are converted to hexadecimal strings.</p>
<p>-v, --verbose</p>
<p>Emit more debug messages</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>daxctl-list(1),daxctl-reconfigure-device[1],daxctl-destroy-device[1]</p>
