---
title: "cxl-set-partition(1)"
name: "cxl-set-partition"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-set-partition/"
description: "cxl-set-partition – set the partitioning between volatile and persistent capacity on a CXL memdev"
---

<p>cxl-set-partition – set the partitioning between volatile and persistent capacity on a CXL memdev</p> <h2>SYNOPSIS</h2>
<pre><code>cxl set-partition &lt;mem0&gt; [ [&lt;mem1&gt;..&lt;memN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>CXL devices may support both volatile and persistent memory capacity. The amount of device capacity set aside for each type is typically established at the factory, but some devices also allow for dynamic re-partitioning.</p>
<p>Use this command to partition a device into volatile and persistent capacity. The change in partitioning becomes the “next” configuration, to become active on the next device reset.</p>
<p>Use &quot;cxl list -m &lt;memdev&gt; -I&quot; to examine the partitioning capabilities of a device. A partition_alignment_size value of zero means there is no available capacity and therefore the partitions cannot be changed.</p>
<p>Using this command to change the size of the persistent capacity shall result in the loss of data stored.</p> <h2>OPTIONS</h2>
<p>&lt;memory device(s)&gt;</p>
<p>A <i>memX</i> device name, or a memdev id number. Restrict the operation to the specified memdev(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction.</p>
<p>-S, --serial</p>
<p>Rather an a memdev id number, interpret the &lt;memdev&gt; argument(s) as a list of serial numbers.</p>
<p>-b, --bus=</p>
<p>Restrict the operation to the specified bus.</p>
<p>-t, --type=</p>
<p>Type of partition, <i>pmem</i> or <i>ram</i> (volatile), to modify. Default: <i>pmem</i></p>
<p>-s, --size=</p>
<p>Size of the &lt;type&gt; partition in bytes. Size must align to the devices alignment requirement. Use <i>cxl list -m &lt;memdev&gt; -I</i> to find <i>partition_alignment_size</i>, or, use the --align option. Default: All available capacity is assigned to &lt;type&gt;.</p>
<p>-a, --align</p>
<p>Select this option to allow the automatic alignment of --size to meet device alignment requirements. When using this option, specify the minimum --size of the --type partition needed. When this option is omitted, the command fails if --size is not properly aligned. Use <i>cxl list -m &lt;memdev&gt; -I</i> to examine the partition_alignment_size.</p>
<p>-v</p>
<p>Turn on verbose debug messages in the library (if libcxl was built with logging and debug enabled).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-list(1), CXL-2.0 8.2.9.5.2</p>
