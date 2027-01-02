---
title: "btrfs-space-calculator(1)"
name: "btrfs-space-calculator"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btrfs-space-calculator/"
description: "btrfs-space-calculator – calculate usable and wasted space"
---

<p>btrfs-space-calculator – calculate usable and wasted space</p>
 <h2>SYNOPSIS</h2>
<pre><code>btrfs-space-calculator [args] sizes</code></pre><h2>DESCRIPTION</h2>
<p>The btrfs-space-calculator program shows the amount of allocatable space on btrfs physical and virtual level, and the amount of unallocatable space resulting from having differently sized block devices added to the filesystem.</p>
<p>In a btrfs filesystem, raw storage is shared by data of different <i>types</i> (System, MetaData and Data) and <i>profiles</i> (e.g. single, DUP, RAID1). Also, a filesystem can have multiple block devices of different sizes attached.</p>
<p>An example:</p>
<p> <br/> -$ btrfs-space-calculator -m raid1 -d raid1 2TB 500G 1TB <br/> Target metadata profile: RAID1 <br/> Target data profile: RAID1 <br/> Mixed block groups: False <br/> Total raw filesystem size: 3.18TiB <br/> Device sizes: <br/> Device 1: 1.82TiB <br/> Device 2: 465.66GiB <br/> Device 3: 931.32GiB <br/> Metadata to data ratio: 1:200 <br/> Estimated virtual space to use for metadata: 7.00GiB <br/> Estimated virtual space to use for data: 1.36TiB <br/> Total unallocatable raw amount: 465.66GiB <br/> Unallocatable raw bytes per device: <br/> Device 1: 465.66GiB <br/> Device 2: 0.00B <br/> Device 3: 0.00B</p>
<p>Note that most physical disk vendors specify their sizes in GB or TB, while partitions created in your average partition table or with lvm2 etc... are usually using MiB, GiB and TiB.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the built-in help message and exit.</dd> 
<dt><b>-m</b>, <b>--metadata </b><i>PROFILE</i></dt> 
<dd>Metadata profile, values like for data profile.</dd> 
<dt><b>-d</b>, <b>--data </b><i>PROFILE</i></dt> 
<dd>Data profile, raid0, raid1, raid5, raid6, raid10, dup or single.</dd> 
<dt><b>-M</b>, <b>--mixed </b></dt> 
<dd>Use mixed block groups (data and metadata profile must match).</dd> 
<dt><b>-r</b>, <b>--ratio </b><i>RATIO</i></dt> 
<dd>Data to metadata ratio, e.g. 200 (the default), which means allocate 0.5% for metadata. Setting this ratio only makes sense for non-mixed filesystems. When using this option in combination with -M, it will be ignored.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>This program is an example of what can be done using the python-btrfs library.</p>
<p>Source and documentation on github: https://github.com/knorrie/python-btrfs</p>
