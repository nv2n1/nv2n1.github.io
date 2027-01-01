---
title: "geom_map(4)"
name: "geom_map"
section: "4"
letter: "g"
url: "/docs/linux/man/4-geom_map/"
description: "geom_map – GEOM module that maps defined items as separate partitions"
---

<p><code>geom_map</code> – GEOM module that maps defined items as separate partitions</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>options geom_map</p><h2>DESCRIPTION</h2>
<p>The <code>geom_map</code> framework provides support for mapping defined parts of the media. Basically it is helpful for embedded devices where in the one continuous flash are loader, kernel and rootfs parts. <code>geom_map</code> allows making them available as separate parts and protects the loader from being overwritten.</p>
<p>At boot time <code>geom_map</code> partitions are listed (only with bootverbose) as:</p> <pre>MAP: 0x30000, data=0x30000 &quot;/dev/map/bootloader&quot;
MAP: 30000x10000, data=0x10000 &quot;/dev/map/factory&quot;
MAP: 40000x7a0000, data=0x7a0000 &quot;/dev/map/upgrade&quot;
MAP: search key &quot;.!/bin/sh&quot; from 0x100000, step 0x10000
MAP: 40000x110000, data=0x110000 &quot;/dev/map/kernel&quot;
MAP: search key &quot;.!/bin/sh&quot; from 0x100000, step 0x10000
MAP: 150000x690000, data=0x690000 &quot;/dev/map/rootfs&quot;
MAP: 7e0000x20000, data=0x20000 &quot;/dev/map/config&quot;</pre> <p>The current <code>geom_map</code> configuration can be accessed with the following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) nodes: <var>kern.geom.conftxt</var>, <var>kern.geom.confxml</var>, and <var>kern.geom.confdot</var> or by using “<code>geom map list</code>”.</p> <pre># sysctl -n kern.geom.conftxt
0 MD md0 10485760 512 u 0 s 512 f 0 fs 0 l 10485760 t malloc
0 DISK cfid0 8388608 4 hd 0 sc 0
1 MAP map/config 131072 4 i 5 o 8257536 entry 0 dsize 131072
1 MAP map/rootfs 6881280 4 i 4 o 1376256 entry 0 dsize 6881280
2 UZIP map/rootfs.uzip 18677760 512
1 MAP map/kernel 1114112 4 i 3 o 262144 entry 0 dsize 1114112
1 MAP map/upgrade 7995392 4 i 2 o 262144 entry 0 dsize 7995392
1 MAP map/factory 65536 4 i 1 o 196608 entry 0 dsize 65536
1 MAP map/bootloader 196608 4 i 0 o 0 entry 0 dsize 196608</pre> <p>Driver configuration can be done in device.hints(5). List of used parameters:</p>
<dl> 
<dt><var>at</var></dt> 
<dd>select media to attach</dd> 
<dt><var>name</var></dt> 
<dd>name of partition (will create device /dev/map/<var>that_name</var>)</dd> 
<dt><var>start</var></dt> 
<dd>offset from the beginning of the parent media to start of the mapped partition. This field can also have a special value &quot;<code>search:</code><var>searchstart</var>:<var>searchstep</var>:<var>searchkey</var>&quot;, where: <dl> 
<dt><var>searchstart</var></dt> 
<dd>offset from the beginning of the parent media where search will be started</dd> 
<dt><var>searchstep</var></dt> 
<dd>value of the increment used while searching for the partition boundary markers</dd> 
<dt><var>searchkey</var></dt> 
<dd>key which will be used to find partition boundary markers. The wildcard ‘<code>.</code>’ can be used to match any character on that position</dd> </dl> </dd> 
<dt><var>end</var></dt> 
<dd>offset from the beginning of the parent media to the end of the mapped partition. This field can also have the special value &quot;<code>search:</code><var>searchstart</var>:<var>searchstep</var>:<var>searchkey</var>&quot;, as described above.</dd> 
<dt><var>offset</var></dt> 
<dd>offset where the data of the mapped partition begins</dd>
</dl>
<p>Each record contains the start address (in bytes) from the media begin, size (in bytes), offset where the data of mapped partition begins, and the name of new device.</p> <pre>MAP: 150000x690000, data=0x690000 &quot;/dev/map/rootfs&quot;</pre> <pre>00150000 - start address
00690000 - size
00000000 - data begin from zero offset
00690000 - data size
&quot;map/rootfs&quot; - new media will be accessible via /dev/map/rootfs dev.</pre> <h2>EXAMPLES</h2>
<p>If we need to implement layout shown above, we need to define the following hints:</p> <pre>hint.map.0.at=&quot;cfid0&quot;
hint.map.0.start=0x00000000
hint.map.0.end=0x00030000
hint.map.0.name=&quot;bootloader&quot;
hint.map.0.readonly=1</pre> <p>This defines /dev/map/bootloader at disk cfid0 starting at <code>0x00000000</code> and ending at <code>0x00030000</code>, it is also marked as readonly.</p> <pre>hint.map.1.at=&quot;cfid0&quot;
hint.map.1.start=0x00030000
hint.map.1.end=0x00040000
hint.map.1.name=&quot;factory&quot;

hint.map.2.at=&quot;cfid0&quot;
hint.map.2.start=0x00040000
hint.map.2.end=0x007e0000
hint.map.2.name=&quot;upgrade&quot;

hint.map.3.at=&quot;cfid0&quot;
hint.map.3.name=&quot;kernel&quot;
hint.map.3.start=0x00040000
hint.map.3.end=&quot;search:0x00100000:0x10000:.!/bin/sh&quot;</pre> <p>This defines /dev/map/kernel at disk cfid0 starting at <code>0x00040000</code>, but the end position must be searched by finding the key “<code>.!/bin/sh</code>”, from offset <code>0x00100000</code> to the end of media with step <code>0x10000</code>. The real marker in this case is “<code>#!/bin/sh</code>”, but ‘<code>#</code>’ terminates the line when the hints file is parsed, so we need to use wildcard ‘<code>.</code>’ instead of ‘<code>#</code>’.</p> <pre>hint.map.4.at=&quot;cfid0&quot;
hint.map.4.name=&quot;rootfs&quot;
hint.map.4.start=&quot;search:0x00100000:0x10000:.!/bin/sh&quot;
hint.map.4.end=0x007e0000

hint.map.5.at=&quot;cfid0&quot;
hint.map.5.start=0x007e0000
hint.map.5.end=0x00800000
hint.map.5.name=&quot;config&quot;</pre> <h2>SEE ALSO</h2>
<p>geom(4), geom(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>geom_map</code> driver was written by Aleksandr Rybalko &lt;<a href="mailto:ray@ddteam.net">ray@ddteam.net</a>&gt;.</p>
