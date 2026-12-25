---
title: "lvmthin(7)"
name: "lvmthin"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lvmthin/"
description: "lvmthin – LVM thin provisioning"
---

<p>lvmthin – LVM thin provisioning</p> <h2>DESCRIPTION</h2>
<p>Blocks in a standard <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) Logical Volume (LV) are allocated when the LV is created, but blocks in a thin provisioned LV are allocated as they are written. Because of this, a thin provisioned LV has a virtual size that can be much larger than the available physical storage. The amount of physical storage provided for thin provisioned LVs can be increased later as the need arises.</p>
<p>Blocks in a standard LV are allocated (during creation) from the Volume Group (VG), but blocks in a thin LV are allocated (during use) from a &quot;thin pool&quot;. The thin pool contains blocks of physical storage, and thin LV blocks reference blocks in the thin pool.</p>
<p>A special &quot;thin pool LV&quot; must be created before thin LVs can be created within it. A thin pool LV is created by combining two standard LVs: a data LV that will hold blocks for thin LVs, and a metadata LV that will hold metadata. Thin pool metadata is created and used by the dm-thin kernel module to track the data blocks used by thin LVs.</p>
<p>Snapshots of thin LVs are efficient because the data blocks common to a thin LV and any of its snapshots are shared. Snapshots may be taken of thin LVs or of other thin snapshots. Blocks common to recursive snapshots are also shared in the thin pool. There is no limit to or degradation from sequences of snapshots.</p>
<p>As thin LVs or snapshot LVs are written to, they consume data blocks in the thin pool. As free data blocks in the pool decrease, more physical space may need to be added to the pool. This is done by extending the thin pool with additional physical space from the VG. Removing thin LVs or snapshots from the thin pool can also make more space available. However, removing thin LVs is not always an effective way of freeing space in a thin pool because blocks may be shared by snapshots, and free blocks may be too fragmented to make available.</p>
<p>On-demand block allocation can cause thin LV blocks to be fragmented in the thin pool, which can cause reduced performance compared to standard fully provisioned LV.</p> <h2>DEFINITIONS</h2>
<p>Thin LV <br/> A thin LV is an LVM logical volume for which storage is allocated on demand. As a thin LV is written, blocks are allocated from a thin pool to hold the data. A thin LV has a virtual size that can be larger than the physical space in the thin pool.</p>
<p>Thin Pool <br/> A thin pool is a special LV containing physical extents from which thin LVs are allocated. The thin pool LV is not used as a block device, but the thin pool name is referenced when creating thin LVs. The thin pool LV must be extended with additional physical extents before it runs out of space. A thin pool has two hidden component LVs: one for holding thin data and another for holding thin metadata.</p>
<p>Thin Pool Data LV <br/> A component of a thin pool that holds thin LV data. The data LV is a hidden LV with a _tdata suffix, and is not used directly. The physical size of the data LV is displayed as the thin pool size.</p>
<p>Thin Pool Metadata LV <br/> A component of a thin pool that holds metadata for the dm-thin kernel module. dm-thin generates and uses this metadata to track data blocks used by thin LVs. The metadata LV is a hidden LV with a _tmeta suffix, and is not used directly.</p>
<p>Thin Snapshot <br/> A thin snapshot is a thin LV that is created in reference to an existing thin LV or other thin snapshot. The thin snapshot initially refers to the same blocks as the existing thin LV. It acts as a point in time copy of the thin LV it referenced.</p>
<p>External Origin <br/> A read-only LV that is used as a snapshot origin for thin LVs. Unwritten portions of the thin LVs are read from the external origin.</p> <h2>USAGE</h2> <h3>Thin Pool Creation</h3>
<p>A thin pool can be created with the lvcreate command. The data and metadata component LVs are each allocated from the VG, and combined into a thin pool. The lvcreate -L|--size will be the size of the thin pool data LV, and the size of the metadata LV will be calculated automatically (or, can be optionally specified with --poolmetadatasize.)</p>
<pre>$ lvcreate --type thin-pool -n ThinPool -L Size VG</pre> <h3>Thin Pool Conversion</h3>
<p>For a customized thin pool layout, data and metadata LVs can be created separately, and then combined into a thin pool with lvconvert. This allows specific LV types, or specific devices, to be used for data/metadata LVs. Combining the data and metadata LVs into a thin pool erases the content of both LVs. The resulting thin pool takes the name and size of the data LV. (If a metadata LV is not specified, lvconvert will automatically create one to use in the thin pool.)</p>

<pre>$ lvcreate -n DataLV -L Size VG DataDevices
$ lvcreate -n MetadataLV -L MetadataSize VG MetadataDevices
$ lvconvert --type thin-pool --poolmetadata MetadataLV VG/DataLV</pre>
<p>(DataLV would now be referred to as ThinPool, and can be used for creating thin LVs.)</p> <h3>Thin LV Creation</h3>
<p>Thin LVs are created in a thin pool, and are created with a virtual size using the option -V|--virtualsize. The virtual size may be larger than the physical space available in the thin pool.</p>

<pre>$ lvcreate --type thin -n ThinLV -V VirtualSize --thinpool ThinPool VG</pre> <h3>Thin Snapshot Creation</h3>
<p>Snapshots of thin LVs are thin LVs themselves, but the snapshot LV initially refers to the same blocks as the origin thin LV. The origin thin LV and its snapshot thin LVs will diverge as either are written. The origin thin LV can be removed without affecting snapshots that reference it. Snapshots can be taken of thin LVs that were themselves created as snapshots. (A size option must not be used when creating a thin snapshot, otherwise a COW snapshot will be created.)</p>

<pre>$ lvcreate --snapshot -n SnapLV VG/ThinLV</pre> <h3>Thin Pool Data Percent and Metadata Percent</h3>
<p>For active thin pool LVs, the 'lvs' command displays &quot;Data%&quot; (-o data_percent) and &quot;Meta%&quot; (-o metadata_percent). Data percent is the percent of space in the data LV that is currently used by thin LVs. Metadata percent is the percent of space in the metadata LV that is currently used by the dm-thin module. The thin pool should be extended before either of these values reach 100%.</p>

<pre>$ lvs -o data_percent VG/ThinPool
$ lvs -o metadata_percent VG/ThinPool</pre> <h3>Thin Pool Extension</h3>
<p>When lvextend is run on a thin pool, it will extend the internal data LV by the specified amount, and the internal metadata LV will also be extended, if needed, relative to the new data size.</p>

<pre>$ lvextend --size Size VG/ThinPool</pre>
<p>A new metadata size can be requested when extending the thin pool data.</p>

<pre>$ lvextend --size Size --poolmetadatasize MetadataSize VG/ThinPool</pre>
<p>The metadata size can be extended without extending the data size.</p>

<pre>$ lvextend --poolmetadatasize MetadataSize VG/ThinPool</pre>
<p>The internal data or metadata LV can be extended by name.</p>

<pre>$ lvextend -L Size VG/ThinPool_tdata
$ lvextend -L MetadataSize VG/ThinPool_tmeta</pre> <h3>Thin Pool Automatic Extension</h3>
<p>It is important to extend a thin pool before it runs out of space, otherwise it may be damaged, and difficult or impossible to repair. LVM can be configured so that dmeventd automatically extends thin pools when they run low on space. Free extents must be available in the VG to use for extending the thin pools.</p>
<p>dmeventd is usually started by the lvm2-monitor service. dmeventd receives notifications from the kernel indicating when thin pool data or metadata are becoming full. In response, dmeventd runs the command &quot;lvextend --use-policies VG/ThinPool&quot;, which compares the current usage of data and metadata with the autoextend threshold. The data LV and/or metadata LV may be extended in response. System messages will show when these extensions have happened.</p>
<p>To enable thin pool automatic extension, set lvm.conf:</p>
<dl> 
<dt>•</dt> 
<dd><b>thin_pool_autoextend_threshold</b> <br/> Extend the thin pool when the current usage reaches this percentage. The chosen value should depend on the rate at which new data may be written. If space is consumed more quickly, then a lower threshold will provide dmeventd and lvextend more time to react and extend the pool. The minimum is 50. Setting to 100 disables autoextend.</dd> 
<dt>•</dt> 
<dd><b>thin_pool_autoextend_percent</b> <br/> A thin pool is extended by this percent of its current size.</dd>
</dl>
<p>The thin pool itself must be monitored by dmeventd to be automatically extended. When activating a thin pool, lvm normally requests monitoring by dmeventd. To verify this, run:</p>

<pre>$ lvs -o+seg_monitor VG/ThinPool</pre>
<p>To begin monitoring a thin pool in dmeventd:</p>

<pre>$ lvchange --monitor y VG/ThinPool</pre> <h3>Thin LV Activation</h3>
<p>A thin LV that is created as a snapshot is given the &quot;skip activation&quot; property. It is reported with lvs -o skip_activation, or 'k' in the tenth lv_attr. This property causes vgchange -ay and lvchange -ay commands to skip activating the thin LV unless the -K|--ignoreactivationskip option is also set.</p>

<pre>$ lvchange -ay -K VG/SnapLV</pre>
<p>The skip activation property on a thin LV can be cleared, so that -K is not required to activate it (or enabled so -K is required.)</p>

<pre>$ lvchange --setactivationskip y|n VG/SnapLV</pre>
<p>To configure the &quot;skip activation&quot; setting that lvcreate applies to new snapshots, set lvm.conf: <br/> <b>auto_set_activation_skip</b></p> <h3>Thick LV to Thin LV Conversion</h3>
<p>A thick LV (e.g. linear, striped) can be converted to a thin LV in a new thin pool. The new thin pool is created using the existing thick LV as thin pool data. New thin pool metadata is generated and written to a new metadata LV. The new thin LV references the original thick data now located in the thin pool data LV. Note: This conversion cannot be reversed; the thin volume cannot be reverted back to the thick LV.</p>

<pre>$ lvconvert --type thin VG/ThickLV</pre>
<p>(ThickLV would now be referred to as ThinLV, and a new thin pool will exist named ThinLV_tpool0.)</p>
<p>After the conversion, the resulting thin LV and thin pool will look somewhat different from ordinary thin LVs/pools: the new thin LV will be fully provisioned in the thin pool, and the thin pool data usage will be 100%. The thin pool will require extension before new thin LVs or snapshots are used.</p> <h3>Thin Pool on LVM RAID</h3>
<p>Thin pool data or metadata component LVs can use LVM RAID by first creating RAID LVs for data and/or metadata component LVs, and then converting these RAID LVs into a thin pool.</p>

<pre>$ lvcreate --type raidN -n DataLV -L Size VG DataDevices
$ lvcreate --type raidN -n MetadataLV -L MetadataSize VG MetadataDevices
$ lvconvert --type thin-pool --poolmetadata MetadataLV VG/DataLV</pre>
<p>(DataLV would now be referred to as ThinPool, and can be used for creating thin LVs.)</p>
<p>To use MD RAID instead of LVM RAID, create linear data/metadata LVs on MD devices, and refer to the MD devices for DataDevices/MetadataDevices.</p> <h3>Thin Pool on LVM VDO</h3>
<p>Thin pool data can be compressed and deduplicated using VDO. Data for all thin LVs in the thin pool will be compressed and deduplicated using the dm-vdo module.</p>

<pre>$ lvcreate --type thin-pool -n ThinPool -L Size --pooldatavdo y VG</pre>
<p>Or, convert an existing LV (e.g. linear, striped) into a thin-pool that uses VDO compression/deduplication for thin data. Existing content on the LV will be erased.</p>

<pre>$ lvconvert --type thin-pool --pooldatavdo y VG/LV</pre>
<p>(LV would now be referred to as ThinPool, and can be used for creating thin LVs.)</p> <h3>Thin Pool and Thin LV Combined Creation</h3>
<p>One command can be used to create a new thin pool with a new thin LV.</p>

<pre>$ lvcreate --type thin -n ThinLV -V VirtualSize \
	--thinpool ThinPool -L ThinPoolSize VG</pre>
<p>First, a new thin pool is created: <br/> Thin Pool name is from --thinpool ThinPool <br/> Thin Pool size is from -L|--size ThinPoolSize</p>
<p>Second, a new thin LV is created: <br/> Thin LV name is from -n|--name ThinLV <br/> Thin LV size is from -V|--virtualsize VirtualSize</p>
<p>Other thin LVs can then be created in the thin pool using standard lvcreate commands for thin LVs.</p> <h3>Thin Snapshot Creation of an External Origin</h3>
<p>Thin snapshots are typically taken of other thin LVs within the same thin pool. But, it is also possible to create a thin snapshot of an external LV (e.g. linear, striped, thin LV in another thin pool.) The external LV must be read-only (lvchange --permission r) and inactive to be used as a thin external origin. Writes to the thin snapshot LV are stored in its thin pool, and unwritten parts are read from the external origin. One external origin LV can be used for multiple thin snapshots.</p>

<pre>$ lvcreate --snapshot -n SnapLV --thinpool ThinPool VG/ExternalOrigin</pre> <h3>Thin Snapshot and External Origin Conversion</h3>
<p>In this case, an existing, non-thin LV is converted to a read-only external origin, and a new thin LV is created as a snapshot of that external origin. The new thin LV is given the name of the existing LV, and the existing LV is given a new name from --originname.</p>
<p>Unwritten portions of the new thin LV are read from the external origin. If the thin LV is removed, the external origin LV can be used again in read/write mode. Thus, the thin LV can be seen as a snapshot of the original volume.</p>

<pre>$ lvconvert --type thin --thinpool ThinPool --originname ExtOrigin VG/LV</pre>
<p>The existing LV argument is renamed ExtOrigin, and the new thin LV has the name of the existing LV.</p> <h3>Thin Snapshot Merge</h3>
<p>A thin snapshot can be merged into its origin thin LV. The result of a snapshot merge is that the origin thin LV takes the content of the snapshot LV, and the snapshot LV is removed. Any content that was unique to the origin thin LV is lost after the merge.</p>
<p>Because a merge changes the content of an LV, it cannot be done while the LVs are open, e.g. mounted. If a merge is initiated while the LVs are open, the effect of the merge is delayed until the origin thin LV is next activated.</p>

<pre>$ lvconvert --merge VG/SnapLV</pre> <h2>EXAMPLES</h2> <h3>Thin Pool Creation</h3>
<pre># lvcreate --type thin-pool -n pool0 -L 500M vg
# lvs -a vg
  LV              VG Attr       LSize   Data%  Meta%
  [lvol0_pmspare] vg ewi-------   4.00m
  pool0           vg twi-a-tz-- 500.00m 0.00   10.84
  [pool0_tdata]   vg Twi-ao---- 500.00m
  [pool0_tmeta]   vg ewi-ao----   4.00m</pre> <h3>Thin Pool Conversion</h3>
<pre># lvcreate -n pool0 -L 500M vg
# lvcreate -n pool0_meta -L 100M vg
# lvconvert --type thin-pool --poolmetadata pool0_meta vg/pool0
# lvs -a vg
  LV              VG Attr       LSize   Data%  Meta%
  [lvol0_pmspare] vg ewi------- 100.00m
  pool0           vg twi-a-tz-- 500.00m 0.00   10.04
  [pool0_tdata]   vg Twi-ao---- 500.00m
  [pool0_tmeta]   vg ewi-ao---- 100.00m</pre> <h3>Thin LV Creation</h3>
<pre># lvcreate --type thin-pool -n pool0 -L 500M vg
# lvcreate --type thin -n vol -V 1G --thinpool pool0 vg
# lvs -a vg
  LV              VG Attr       LSize   Pool  Data%  Meta%
  [lvol0_pmspare] vg ewi-------   4.00m
  pool0           vg twi-aotz-- 500.00m       0.00   10.94
  [pool0_tdata]   vg Twi-ao---- 500.00m
  [pool0_tmeta]   vg ewi-ao----   4.00m
  vol             vg Vwi-a-tz--   1.00g pool0 0.00</pre> <h3>Thin Snapshot Creation</h3>
<pre># lvcreate --type thin-pool -n pool0 -L 500M vg
# lvcreate --type thin -n vol -V 1G --thinpool pool0 vg
# lvcreate --snapshot -n snap1 vg/vol
# lvcreate --snapshot -n snap2 vg/snap1
# lvs -a vg
  LV              VG Attr       LSize   Pool  Origin Data%  Meta%
  [lvol0_pmspare] vg ewi-------   4.00m
  pool0           vg twi-aotz-- 500.00m              0.00   10.94
  [pool0_tdata]   vg Twi-ao---- 500.00m
  [pool0_tmeta]   vg ewi-ao----   4.00m
  snap1           vg Vwi---tz-k   1.00g pool0 vol
  snap2           vg Vwi---tz-k   1.00g pool0 snap1
  vol             vg Vwi-a-tz--   1.00g pool0        0.00</pre> <h3>Thin Pool Extension</h3>
<pre># lvcreate --type thin-pool -n pool0 -L 500M vg
# lvextend -L+100M vg/pool0
# lvs -a vg
  LV              VG Attr       LSize   Data%  Meta%
  [lvol0_pmspare] vg ewi-------   4.00m
  pool0           vg twi-a-tz-- 600.00m 0.00   10.84
  [pool0_tdata]   vg Twi-ao---- 600.00m
  [pool0_tmeta]   vg ewi-ao----   4.00m
# lvextend -L+100M --poolmetadatasize 8M vg/pool0
# lvs -a vg
  LV              VG Attr       LSize   Data%  Meta%
  [lvol0_pmspare] vg ewi-------   8.00m
  pool0           vg twi-a-tz-- 700.00m 0.00   10.40
  [pool0_tdata]   vg Twi-ao---- 700.00m
  [pool0_tmeta]   vg ewi-ao----   8.00m</pre> <h3>Thick LV to Thin LV Conversion</h3>
<pre># lvcreate -n vol -L500M vg
# lvconvert --type thin vg/vol
# lvs -a vg
  LV                 VG Attr       LSize   Pool       Data%  Meta%
  [lvol0_pmspare]    vg ewi-------   4.00m
  vol                vg Vwi-a-tz-- 500.00m vol_tpool0 100.00
  vol_tpool0         vg twi-aotz-- 500.00m            100.00 14.06
  [vol_tpool0_tdata] vg Twi-ao---- 500.00m
  [vol_tpool0_tmeta] vg ewi-ao----   4.00m
# lvextend -L1G vg/vol
# lvs -a vg
  LV                 VG Attr       LSize    Pool       Data%  Meta%
  [lvol0_pmspare]    vg ewi-------    4.00m
  vol                vg Vwi-a-tz--    1.00g vol_tpool0 48.83
  vol_tpool0         vg twi-aotz-- 1000.00m            50.00  14.06
  [vol_tpool0_tdata] vg Twi-ao---- 1000.00m
  [vol_tpool0_tmeta] vg ewi-ao----    4.00m</pre>
<p>(Extending the virtual size of the thin LV triggered autoextend of the thin pool.)</p> <h3>Thin Pool on LVM RAID</h3>
<pre># lvcreate --type raid1 -n pool0 -m1 -L500M vg
# lvcreate --type raid1 -n pool0_meta -m1 -L8M vg
# lvs -a vg
  LV                    VG Attr       LSize   Cpy%Sync
  pool0                 vg rwi-a-r--- 500.00m 100.00
  pool0_meta            vg rwi-a-r---   8.00m 100.00
  [pool0_meta_rimage_0] vg iwi-aor---   8.00m
  [pool0_meta_rimage_1] vg iwi-aor---   8.00m
  [pool0_meta_rmeta_0]  vg ewi-aor---   4.00m
  [pool0_meta_rmeta_1]  vg ewi-aor---   4.00m
  [pool0_rimage_0]      vg iwi-aor--- 500.00m
  [pool0_rimage_1]      vg iwi-aor--- 500.00m
  [pool0_rmeta_0]       vg ewi-aor---   4.00m
  [pool0_rmeta_1]       vg ewi-aor---   4.00m
# lvconvert --type thin-pool --poolmetadata pool0_meta vg/pool0
# lvs -a vg
  LV                     VG Attr       LSize   Data%  Meta%  Cpy%Sync
  [lvol0_pmspare]        vg ewi-------   8.00m
  pool0                  vg twi-a-tz-- 500.00m 0.00   10.40
  [pool0_tdata]          vg rwi-aor--- 500.00m               100.00
  [pool0_tdata_rimage_0] vg iwi-aor--- 500.00m
  [pool0_tdata_rimage_1] vg iwi-aor--- 500.00m
  [pool0_tdata_rmeta_0]  vg ewi-aor---   4.00m
  [pool0_tdata_rmeta_1]  vg ewi-aor---   4.00m
  [pool0_tmeta]          vg ewi-aor---   8.00m               100.00
  [pool0_tmeta_rimage_0] vg iwi-aor---   8.00m
  [pool0_tmeta_rimage_1] vg iwi-aor---   8.00m
  [pool0_tmeta_rmeta_0]  vg ewi-aor---   4.00m
  [pool0_tmeta_rmeta_1]  vg ewi-aor---   4.00m</pre> <h3>Thin Pool on LVM VDO Creation</h3>
<pre># lvcreate --type thin-pool -n pool0 -L5G --pooldatavdo y vg
# lvs -a vg
  LV                   VG Attr       LSize Pool         Data%  Meta%
  [lvol0_pmspare]      vg ewi------- 8.00m
  pool0                vg twi-a-tz-- 5.00g              0.00   10.64
  [pool0_tdata]        vg vwi-aov--- 5.00g pool0_vpool0 0.00
  [pool0_tmeta]        vg ewi-ao---- 8.00m
  pool0_vpool0         vg dwi------- 5.00g              60.03
  [pool0_vpool0_vdata] vg Dwi-ao---- 5.00g</pre> <h3>Thin Pool on LVM VDO Conversion</h3>
<pre># lvcreate -n pool0 -L5G vg
# lvconvert --type thin-pool --pooldatavdo y vg/pool0
# lvs -a vg
  LV                   VG Attr       LSize Pool         Data%  Meta%
  [lvol0_pmspare]      vg ewi------- 8.00m
  pool0                vg twi-a-tz-- 5.00g              0.00   10.64
  [pool0_tdata]        vg vwi-aov--- 5.00g pool0_vpool0 0.00
  [pool0_tmeta]        vg ewi-ao---- 8.00m
  pool0_vpool0         vg dwi------- 5.00g              60.03
  [pool0_vpool0_vdata] vg Dwi-ao---- 5.00g</pre> <h3>Thin Snapshot Creation of an External Origin</h3>
<pre># lvcreate -n vol -L 500M vg
# lvchange --permission r vg/vol
# lvchange -an vg/vol
# lvcreate --type thin-pool -n pool0 -L 500M vg
# lvcreate --snapshot -n snap --thinpool pool0 vg/vol
# lvs -a vg
  LV              VG Attr       LSize   Pool  Origin Data%  Meta%
  [lvol0_pmspare] vg ewi-------   4.00m
  pool0           vg twi-aotz-- 500.00m              0.00   10.94
  [pool0_tdata]   vg Twi-ao---- 500.00m
  [pool0_tmeta]   vg ewi-ao----   4.00m
  snap            vg Vwi-a-tz-- 500.00m pool0 vol    0.00
  vol             vg ori------- 500.00m</pre> <h3>Thin Pool and Thin LV Combined Creation</h3>
<pre># lvcreate --type thin -n vol -V 1G --thinpool pool0 -L500M vg
# lvs -a vg
  LV              VG Attr       LSize   Pool  Data%  Meta%
  [lvol0_pmspare] vg ewi-------   4.00m
  pool0           vg twi-aotz-- 500.00m       0.00   10.94
  [pool0_tdata]   vg Twi-ao---- 500.00m
  [pool0_tmeta]   vg ewi-ao----   4.00m
  vol             vg Vwi-a-tz--   1.00g pool0 0.00</pre> <h3>Thin Snapshot Merge</h3>
<pre># lvcreate --type thin-pool -n pool0 -L500M vg
# lvcreate --type thin -n vol -V 1G --thinpool pool0 vg
# lvcreate --snapshot -n snap vg/vol
# lvs -a vg
  LV              VG Attr       LSize   Pool  Origin Data%  Meta%
  [lvol0_pmspare] vg ewi-------   4.00m
  pool0           vg twi-aotz-- 500.00m              0.00   10.94
  [pool0_tdata]   vg Twi-ao---- 500.00m
  [pool0_tmeta]   vg ewi-ao----   4.00m
  snap            vg Vwi---tz-k   1.00g pool0 vol
  vol             vg Vwi-a-tz--   1.00g pool0        0.00
# lvconvert --merge vg/snap
# lvs -a vg
  LV              VG Attr       LSize   Pool  Data%  Meta%
  [lvol0_pmspare] vg ewi-------   4.00m
  pool0           vg twi-aotz-- 500.00m       0.00   10.94
  [pool0_tdata]   vg Twi-ao---- 500.00m
  [pool0_tmeta]   vg ewi-ao----   4.00m
  vol             vg Vwi-a-tz--   1.00g pool0 0.00</pre> <h3>Thin Snapshot Merge Delayed</h3>
<pre># lvcreate --type thin-pool -n pool0 -L500M vg
# lvcreate --type thin -n vol -V 1G --thinpool pool0 vg
# mkfs.xfs /dev/vg/vol
# mount /dev/vg/vol /mnt
# touch /mnt/file1 /mnt/file2 /mnt/file3
# lvcreate --snapshot -n snap vg/vol
# mount /dev/vg/snap /snap -o nouuid
# touch /snap/file4 /snap/file5 /snap/file6
# ls /snap
file1  file2  file3  file4  file5  file6
# ls /mnt
file1  file2  file3
# lvconvert --merge vg/snap
  Logical volume vg/snap contains a filesystem in use.
  Delaying merge since snapshot is open.
  Merging of thin snapshot vg/snap will occur on next activation of vg/vol.
# umount /snap
# umount /mnt
# lvchange -an vg/vol
# lvs -a vg
  LV              VG Attr       LSize   Pool  Origin Data%  Meta%
  [lvol0_pmspare] vg ewi-------   4.00m
  pool0           vg twi-aotz-- 500.00m              13.36  11.62
  [pool0_tdata]   vg Twi-ao---- 500.00m
  [pool0_tmeta]   vg ewi-ao----   4.00m
  [snap]          vg Swi---tz-k   1.00g pool0 vol
  vol             vg Owi---tz--   1.00g pool0
# lvchange -ay vg/vol
# lvs -a vg
  LV              VG Attr       LSize   Pool  Data%  Meta%
  [lvol0_pmspare] vg ewi-------   4.00m
  pool0           vg twi-aotz-- 500.00m       12.94  11.43
  [pool0_tdata]   vg Twi-ao---- 500.00m
  [pool0_tmeta]   vg ewi-ao----   4.00m
  vol             vg Vwi-a-tz--   1.00g pool0 6.32
# mount /dev/vg/vol /mnt
# ls /mnt
file1  file2  file3  file4  file5  file6</pre> <h2>SPECIAL TOPICS</h2> <h3>Physical Devices for Thin Pool Data and Metadata</h3>
<p>Placing the thin pool data LV and metadata LV on separate physical devices will improve performance. Faster, redundant devices for metadata is also recommended. To best customize the data and metadata LVs, create them separately and then combine them into a thin pool with lvconvert.</p>
<p>To configure lvcreate behavior to place thin pool data and metadata on separate devices, set lvm.conf: <br/> <b>thin_pool_metadata_require_separate_pvs</b></p> <h3>Spare Metadata LV</h3>
<p>The first time a thin pool LV is created, lvm will create a spare metadata LV in the VG. This behavior can be controlled with the option --poolmetadataspare y|n. To create the pmspare (&quot;pool metadata spare&quot;) LV, lvm first creates an LV with a default name, e.g. lvol0, and then converts this LV to a hidden LV with the _pmspare suffix, e.g. lvol0_pmspare.</p>
<p>One pmspare LV is kept in a VG to be used for any thin pool.</p>
<p>The pmspare LV cannot be created explicitly, but may be removed explicitly.</p>
<p>The &quot;Thin Pool Metadata check and repair&quot; section describes the use of the pmspare LV.</p> <h3>Thin Pool Metadata check and repair</h3>
<p>If thin pool metadata is damaged, it may be repairable. Checking and repairing thin pool metadata is analogous to running fsck/repair on a file system. Thin pool metadata is compact, so even small areas of damage or corruption can result in significant data loss. Resilient storage for thin pool metadata can have extra value.</p>
<p>When a thin pool LV is activated, lvm runs the <b><a href="/docs/linux/man/8-thin_check/">thin_check</a></b>(8) command to check the correctness of the metadata on the pool metadata LV. To configure thin_check use, location or options used by lvm, set lvm.conf:</p>
<p><b>thin_check_executable</b> <br/> The location of the program. Setting to an empty string (&quot;&quot;) disables running thin_check by lvm. This is not recommended.</p>
<p><b>thin_check_options</b> <br/> Controls the command options that lvm will use when running thin_check.</p>
<p>If thin_check finds a problem with the metadata, the thin pool LV is not activated, and the thin pool metadata needs to be repaired.</p>
<p>Simple repair commands are not always successful. Advanced repair may require editing thin pool metadata and lvm metadata. Newer versions of the kernel and lvm tools may be more successful at repair. Report the details of damaged thin metadata to get the best advice on recovery.</p>
<p>Command to repair a thin pool: <br/>
</p>
<pre>$ lvconvert --repair VG/ThinPool</pre>
<p>Repair performs the following steps:</p>
<dl> 
<dt>1</dt> 
<dd>Creates a new, repaired copy of the metadata. <br/> lvconvert runs the <b><a href="/docs/linux/man/8-thin_repair/">thin_repair</a></b>(8) command to read damaged metadata from the existing pool metadata LV, and writes a new repaired copy to the VG's pmspare LV.</dd> 
<dt>2</dt> 
<dd>Replaces the thin pool metadata LV. <br/> If step 1 is successful, the thin pool metadata LV is replaced with the pmspare LV containing the corrected metadata. The previous thin pool metadata LV, containing the damaged metadata, becomes visible with the new name ThinPool_metaN (where N is 0,1,...).</dd>
</dl>
<p>If the repair works, the thin pool LV and its thin LVs can be activated. The user should verify that each thin LV in the thin pool can be successfully activated, and then verify the integrity of the file system on each thin LV (e.g. using fsck or other tools.) Once the thin pool is considered fully recovered, the ThinPool_metaN LV containing the original, damaged metadata can be manually removed to recovery the space.</p>
<p>If the repair fails, the original, unmodified ThinPool_metaN LV should be preserved for support, or more advanced recovery methods. Data from thin LVs may ultimately be unrecoverable.</p>
<p>If metadata is manually restored with thin_repair directly, the pool metadata LV can be manually swapped with another LV containing new metadata:</p>

<pre>$ lvconvert --thinpool VG/ThinPool --poolmetadata VG/NewMetadataLV</pre> <h3>Removing thin pool LVs, thin LVs and snapshots</h3>
<p>Removing a thin LV and its related snapshots returns the blocks they used to the thin pool. These blocks will be reused for other thin LVs and snapshots.</p>
<p>Removing a thin pool LV removes both the data LV and metadata LV and returns the space to the VG.</p>
<p>lvremove of thin pool LVs, thin LVs and snapshots cannot be reversed with vgcfgrestore.</p>
<p>vgcfgbackup does not back up thin pool metadata.</p> <h3>Using fstrim to increase free space in a thin pool</h3>
<p>Removing files in a file system on a thin LV does not generally return free space to the thin pool, because file systems are not usually mounted with the discard mount option (due to the performance penalty.)</p>
<p>Manually running the fstrim command can return space from a thin LV back to the thin pool that had been used by removed files. This is only effective for entire thin pool chunks that have become unused (unused file system areas may not cover an entire chunk.) Thin snapshots also keep thin pool chunks from being freed. fstrim uses discards and will have no effect if the thin pool is configured to ignore discards.</p>
<p><i>Example</i> <br/> A thin pool has 10G of physical data space, and a thin LV has a virtual size of 100G. Writing a 1G file to the file system reduces the free space in the thin pool by 10% and increases the virtual usage of the file system by 1%. Removing the 1G file restores the virtual 1% to the file system, but does not restore the physical 10% to the thin pool. The fstrim command restores the physical space to the thin pool.</p>

<pre># lvs -a -oname,attr,size,pool_lv,origin,data_percent,metadata_percent vg
  LV            Attr       LSize   Pool  Origin Data%  Meta%
  pool0         twi-a-tz--  10.00g              47.01  21.03
  thin1         Vwi-aotz-- 100.00g pool0         2.70</pre>
<pre># df -h /mnt/X
Filesystem            Size  Used Avail Use% Mounted on
/dev/mapper/vg-thin1   99G  1.1G   93G   2% /mnt/X</pre>
<pre># dd if=/dev/zero of=/mnt/X/1Gfile bs=4096 count=262144; sync</pre>
<pre># lvs
  pool0         vg   twi-a-tz--  10.00g         57.01  25.26
  thin1         vg   Vwi-aotz-- 100.00g pool0    3.70</pre>
<pre># df -h /mnt/X
/dev/mapper/vg-thin1   99G  2.1G   92G   3% /mnt/X</pre>
<pre># rm /mnt/X/1Gfile</pre>
<pre># lvs
  pool0         vg   twi-a-tz--  10.00g         57.01  25.26
  thin1         vg   Vwi-aotz-- 100.00g pool0    3.70</pre>
<pre># df -h /mnt/X
/dev/mapper/vg-thin1   99G  1.1G   93G   2% /mnt/X</pre>
<pre># fstrim -v /mnt/X</pre>
<pre># lvs
  pool0         vg   twi-a-tz--  10.00g         47.01  21.03
  thin1         vg   Vwi-aotz-- 100.00g pool0    2.70</pre> <h3>Thin Pool Data Exhaustion</h3>
<p>When properly managed, thin pool data space should be extended before it is all used (see sections on extending a thin pool automatically and manually.)</p>
<p>However, if a thin pool does run out of space, the behavior of the full thin pool can be configured with the &quot;when full&quot; property, reported with lvs -o whenfull. The &quot;when full&quot; property can be set to &quot;error&quot; or &quot;queue&quot;. When set to &quot;error&quot;, a full thin pool will immediately return errors for writes. When set to &quot;queue&quot;, writes are queued for a period of time.</p>
<p>Display the current &quot;when full&quot; setting:</p>
<pre>$ lvs -o whenfull VG/ThinPool</pre>
<p>Set the &quot;when full&quot; property to &quot;error&quot;:</p>
<pre>$ lvchange --errorwhenfull y VG/ThinPool</pre>
<p>Set the &quot;when full&quot; property to &quot;queue&quot;:</p>
<pre>$ lvchange --errorwhenfull n VG/ThinPool</pre>
<p>To configure the value that will be assigned to new thin pools, set lvm.conf: <br/> <b>error_when_full</b></p>
<p>The whenfull setting does not effect the monitoring and autoextend settings, and the monitoring/autoextend settings do not effect the whenfull setting. It is only when monitoring/autoextend are not effective that the thin pool becomes full and the whenfull setting is applied.</p>
<p>— queue when full —</p>
<p>The default is to queue writes for a period of time when the thin pool becomes full. Writes to thin LVs are accepted and queued, with the expectation that pool data space will be extended soon. Once data space is extended, the queued writes will be processed, and the thin pool will return to normal operation.</p>
<p>While waiting to be extended, the thin pool will queue writes for up to 60 seconds (the default). If data space has not been extended after this time, the queued writes will return an error to the caller, e.g. the file system. This can result in file system damage that requires repair. When a thin pool returns errors for writes to a thin LV, any file system is subject to losing unsynced user data.</p>
<p>The 60 second timeout can be changed or disabled with the dm-thin-pool kernel module option <b>no_space_timeout.</b> This option sets the number of seconds that thin pools will queue writes. If set to 0, writes will not time out. Disabling timeouts can result in the system running out of resources, memory exhaustion, hung tasks, and deadlocks. (The timeout applies to all thin pools on the system.)</p>
<p>— error when full —</p>
<p>Writes to thin LVs immediately return an error, and no writes are queued. This can result in file system damage that requires repair.</p>
<p>— data percent —</p>
<p>When data space is exhausted, the lvs command displays 100 under Data% for the thin pool LV:</p>

<pre># lvs -o name,data_percent vg/pool0
  LV     Data%
  pool0  100.00</pre>
<p>— causes —</p>
<p>A thin pool may run out of data space for any of the following reasons:</p>
<dl> 
<dt>•</dt> 
<dd>Automatic extension of the thin pool is disabled, and the thin pool is not manually extended. (Disabling automatic extension is not recommended.)</dd> 
<dt>•</dt> 
<dd>The dmeventd daemon is not running and the thin pool is not manually extended. (Disabling dmeventd is not recommended.)</dd> 
<dt>•</dt> 
<dd>Automatic extension of the thin pool is too slow given the rate of writes to thin LVs in the pool. (This can be addressed by tuning the thin_pool_autoextend_threshold and thin_pool_autoextend_percent.)</dd> 
<dt>•</dt> 
<dd>The VG does not have enough free blocks to extend the thin pool.</dd>
</dl> <h3>Thin Pool Metadata Exhaustion</h3>
<p>If thin pool metadata space is exhausted (or a thin pool metadata operation fails), errors will be returned for IO operations on thin LVs.</p>
<p>When metadata space is exhausted, the lvs command displays 100 under Meta% for the thin pool LV:</p>

<pre># lvs -o name,metadata_percent vg/pool0
  LV    Meta%
  pool0 100.00</pre>
<p>The same reasons for thin pool data space exhaustion apply to thin pool metadata space.</p>
<p>Metadata space exhaustion can lead to inconsistent thin pool metadata and inconsistent file systems, so the response requires offline checking and repair.</p>
<dl> 
<dt>1.</dt> 
<dd>Deactivate the thin pool LV, or reboot the system if this is not possible.</dd> 
<dt>2.</dt> 
<dd>Repair thin pool with lvconvert --repair. <br/> See &quot;Thin Pool Metadata check and repair&quot;.</dd> 
<dt>3.</dt> 
<dd>Extend pool metadata space with lvextend --poolmetadatasize. <br/> See &quot;Thin Pool Extension&quot;.</dd> 
<dt>4.</dt> 
<dd>Check and repair file system.</dd>
</dl> <h3>Custom Thin Pool Configuration</h3>
<p>It can be useful for different thin pools to have different thin pool settings like autoextend thresholds and percents. To change lvm.conf values on a per-VG or per-LV basis, attach a &quot;profile&quot; to the VG or LV. A profile is a collection of config settings, saved in a local text file (using the lvm.conf format). lvm looks for profiles in the profile_dir directory, e.g. <i>/etc/lvm/profile/</i>. Once attached to a VG or LV, lvm will process the VG or LV using the settings from the attached profile. A profile is named and referenced by its file name.</p>
<p>To use a profile to customize the lvextend settings for an LV:</p>
<dl> 
<dt>•</dt> 
<dd>Create a file containing settings, saved in profile_dir. <br/> For the profile_dir location, run: <br/> <pre>$ lvmconfig config/profile_dir</pre> </dd> 
<dt>•</dt> 
<dd>Attach the profile to an LV, using the command: <br/> <pre>$ lvchange --metadataprofile ProfileName VG/ThinPool</pre> </dd> 
<dt>•</dt> 
<dd>Extend the LV using the profile settings: <br/> <pre>$ lvextend --use-policies VG/ThinPool</pre> </dd>
</dl>
<p><i>Example</i> <br/>
</p>
<pre># lvmconfig config/profile_dir
profile_dir=&quot;/etc/lvm/profile&quot;</pre>
<pre># cat /etc/lvm/profile/pool0extend.profile
activation {</pre> <pre>thin_pool_autoextend_threshold=50
thin_pool_autoextend_percent=10</pre> <pre>}</pre>
<pre># lvchange --metadataprofile pool0extend vg/pool0</pre>
<pre># lvextend --use-policies vg/pool0</pre>
<p>Notes</p>
<dl> 
<dt>•</dt> 
<dd>A profile is attached to a VG or LV by name, where the name references a local file in profile_dir. If the VG is moved to another machine, the file with the profile also needs to be moved.</dd> 
<dt>•</dt> 
<dd>Only certain settings can be used in a VG or LV profile, see: <br/> <pre>$ lvmconfig --type profilable-metadata</pre> </dd> 
<dt>•</dt> 
<dd>An LV without a profile of its own will inherit the VG profile.</dd> 
<dt>•</dt> 
<dd>Remove a profile from an LV using the command: <br/> <pre>$ lvchange --detachprofile VG/ThinPool</pre> </dd> 
<dt>•</dt> 
<dd>Commands can also have profiles applied to them. The settings that can be applied to a command are different than the settings that can be applied to a VG or LV. See lvmconfig --type profilable-command. To apply a profile to a command, write a profile, save it in the profile directory, and run the command using the option: --commandprofile ProfileName.</dd>
</dl> <h3>Zeroing</h3>
<p>The &quot;zero&quot; property of a thin pool determines if chunks are overwritten with zeros when they are provisioned for a thin LV. The current setting is reported with lvs -o zero (displaying &quot;zero&quot; or &quot;1&quot; when zeroing is enabled), or 'z' in the eighth lv_attr. The option -Z|--zero is used to specify the zeroing mode.</p>
<p>Create a thin pool with zeroing mode:</p>

<pre>$ lvcreate --type thin-pool -n ThinPool -L Size -Z y|n VG</pre>
<p>Change the zeroing mode of an existing thin pool:</p>

<pre>$ lvchange -Z y|n VG/ThinPool</pre>
<p>If zeroing mode is changed from &quot;n&quot; to &quot;y&quot;, previously provisioned blocks are not zeroed.</p>
<p>Provisioning of large zeroed chunks reduces performance.</p>
<p>To configure the zeroing mode used for new thin pools when not specified on the command line, set lvm.conf: <br/> <b>thin_pool_zero</b></p> <h3>Discard</h3>
<p>The &quot;discards&quot; property of a thin pool determines how discard requests are handled. The current setting is reported with lvs -o discards. The option --discards is used to specify the discards mode.</p>
<p>Possible discard modes:</p>
<p><b>ignore:</b> Ignore any discards that are received.</p>
<p><b>nopassdown:</b> Process any discards in the thin pool itself, and allow the newly unused chunks to be used for new data.</p>
<p><b>passdown:</b> Process discards in the thin pool (as with nopassdown), and pass the discards down the underlying device. This is the default mode.</p>
<p>Create a thin pool with a specific discards mode:</p>
<pre>$ lvcreate --type thin-pool -n ThinPool -L Size</pre> <pre>--discards ignore|nopassdown|passdown VG</pre> <pre></pre>
<p>Change the discards mode of an existing thin pool: <br/>
</p>
<pre>$ lvchange --discards ignore|nopassdown|passdown VG/ThinPool</pre>
<p>To configure the discards mode used for new thin pools when not specified on the command line, set lvm.conf: <br/> <b>thin_pool_discards</b></p>
<p>Discards can have an adverse impact on performance, see the fstrim section for more information.</p> <h3>Chunk size</h3>
<p>A thin pool allocates physical storage for thin LVs in units of &quot;chunks&quot;. The current chunk size of a thin pool is reported with lvs -o chunksize. The option --chunksize is used to specify the value for a new thin pool (default units are KiB.) The value must be a multiple of 64 KiB, between 64 KiB and 1 GiB.</p>
<p>When a thin pool is used primarily for the thin provisioning feature, a larger value is optimal. To optimize for many snapshots, a smaller value reduces copying time and consumes less space.</p>
<p>To configure the chunk size used for new thin pools when not specified on the command line, set lvm.conf: <br/> <b>thin_pool_chunk_size</b></p>
<p>The default value is shown by:</p>
<pre>$ lvmconfig --type default allocation/thin_pool_chunk_size</pre> <h3>Thin Pool Metadata Size</h3>
<p>The amount of thin pool metadata depends on how many blocks are shared between thin LVs (i.e. through snapshots). A thin pool with many snapshots may need a larger metadata LV. Thin pool metadata LV sizes can be from 2 MiB to approximately 16 GiB.</p>
<p>When an LVM command automatically creates a thin pool metadata LV, the size is specified with the --poolmetadatasize option. When this option is not given, LVM automatically chooses a size based on the data size and chunk size.</p>
<p>It can be hard to predict the amount of metadata space that will be needed, so it is recommended to start with a size of 1 GiB which should be enough for all practical purposes. A thin pool metadata LV can later be manually or automatically extended if needed.</p>
<p>(For purposes of backward compatibility, lvm.conf setting allocation/thin_pool_crop_metadata controls cropping the metadata LV size to 15.81 GiB to be backward compatible with older versions of lvm. With cropping, there can be problems with volumes above this size when used with thin tools, i.e. thin_repair. Cropping should be enabled only when compatibility is required.)</p> <h3>XFS on snapshots</h3>
<p>Mounting an XFS file system on a new snapshot LV requires attention to the file system's log state and uuid. On the snapshot LV, the xfs log will contain a dummy transaction, and the xfs uuid will match the uuid from the file system on the origin LV.</p>
<p>If the snapshot LV is writable, mounting will recover the log to clear the dummy transaction, but will require skipping the uuid check:</p>
<p># mount /dev/VG/SnapLV /mnt -o nouuid</p>
<p>After the first mount with the above approach, the UUID can subsequently be changed using:</p>
<p># xfs_admin -U generate /dev/VG/SnapLV <br/> # mount /dev/VG/SnapLV /mnt</p>
<p>Once the UUID has been changed, the mount command will no longer require the nouuid option. <br/> If the snapshot LV is readonly, the log recovery and uuid check need to be skipped while mounting readonly:</p>
<p># mount /dev/VG/SnapLV /mnt -o ro,nouuid,norecovery</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8), <b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8), <b><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></b>(8), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8), <b><a href="/docs/linux/man/8-lvextend/">lvextend</a></b>(8), <b><a href="/docs/linux/man/8-lvremove/">lvremove</a></b>(8), <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-thin_check/">thin_check</a></b>(8), <b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8), <b><a href="/docs/linux/man/8-thin_repair/">thin_repair</a></b>(8), <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8),</p>
<p><b>vdoformat</b>(8), <b>vdostats</b>(8)</p>
