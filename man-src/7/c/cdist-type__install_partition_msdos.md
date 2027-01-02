---
title: "cdist-type__install_partition_msdos(7)"
name: "cdist-type__install_partition_msdos"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_partition_msdos/"
description: "cdist-type__install_partition_msdos – creates msdos partitions"
---

<p>cdist-type__install_partition_msdos – creates msdos partitions</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to create msdos paritions.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>type</b></dt> 
<dd>the partition type used in fdisk (such as 82 or 83) or &quot;extended&quot;</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>device</b></dt> 
<dd>the device we're working on. Defaults to the string prefix of --partition</dd> 
<dt><b>minor</b></dt> 
<dd>the partition number we're working on. Defaults to the numeric suffix of --partition</dd> 
<dt><b>partition</b></dt> 
<dd>defaults to object_id</dd> 
<dt><b>bootable</b></dt> 
<dd>mark partition as bootable, true or false, defaults to false</dd> 
<dt><b>size</b></dt> 
<dd>the size of the partition (such as 32M or 15G, whole numbers only), '+' for remaining space, or 'n%' for percentage of remaining (these should only be used after all specific partition sizes are specified). Defaults to +.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># 128MB, linux, bootable
__install_partition_msdos /dev/sda1 --type 83 --size 128M --bootable true
# 512MB, swap
__install_partition_msdos /dev/sda2 --type 82 --size 512M
# 100GB, extended
__install_partition_msdos /dev/sda3 --type extended --size 100G
# 10GB, linux
__install_partition_msdos /dev/sda5 --type 83 --size 10G
# 50% of the free space of the extended partition, linux
__install_partition_msdos /dev/sda6 --type 83 --size 50%
# rest of the extended partition, linux
__install_partition_msdos /dev/sda7 --type 83 --size +
# nvm device partition 2
__install_partition_msdos /dev/nvme0n1p2 --device /dev/nvme0n1 --minor 2 --type 83 --size 128M --bootable true
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011-2017 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
