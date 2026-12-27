---
title: "zfs(4)"
name: "zfs"
section: "4"
letter: "z"
url: "/docs/linux/man/4-zfs/"
description: "zfs – tuning of the ZFS kernel module"
---

<p><code>zfs</code> – tuning of the ZFS kernel module</p> <h2>DESCRIPTION</h2>
<p>The ZFS module supports these parameters:</p>
<dl> 
<dt><b>dbuf_cache_max_bytes</b>=<b>UINT64_MAX</b>B (u64)</dt> 
<dd>Maximum size in bytes of the dbuf cache. The target size is determined by the MIN versus 1/2^<b>dbuf_cache_shift</b> (1/32nd) of the target ARC size. The behavior of the dbuf cache and its associated settings can be observed via the /proc/spl/kstat/zfs/dbufstats kstat.</dd> 
<dt><b>dbuf_metadata_cache_max_bytes</b>=<b>UINT64_MAX</b>B (u64)</dt> 
<dd>Maximum size in bytes of the metadata dbuf cache. The target size is determined by the MIN versus 1/2^<b>dbuf_metadata_cache_shift</b> (1/64th) of the target ARC size. The behavior of the metadata dbuf cache and its associated settings can be observed via the /proc/spl/kstat/zfs/dbufstats kstat.</dd> 
<dt><b>dbuf_cache_hiwater_pct</b>=<b>10</b>% (uint)</dt> 
<dd>The percentage over <b>dbuf_cache_max_bytes</b> when dbufs must be evicted directly.</dd> 
<dt><b>dbuf_cache_lowater_pct</b>=<b>10</b>% (uint)</dt> 
<dd>The percentage below <b>dbuf_cache_max_bytes</b> when the evict thread stops evicting dbufs.</dd> 
<dt><b>dbuf_cache_shift</b>=<b>5</b> (uint)</dt> 
<dd>Set the size of the dbuf cache (<b>dbuf_cache_max_bytes</b>) to a log2 fraction of the target ARC size.</dd> 
<dt><b>dbuf_metadata_cache_shift</b>=<b>6</b> (uint)</dt> 
<dd>Set the size of the dbuf metadata cache (<b>dbuf_metadata_cache_max_bytes</b>) to a log2 fraction of the target ARC size.</dd> 
<dt><b>dbuf_mutex_cache_shift</b>=<b>0</b> (uint)</dt> 
<dd>Set the size of the mutex array for the dbuf cache. When set to <b>0</b> the array is dynamically sized based on total system memory.</dd> 
<dt><b>dmu_object_alloc_chunk_shift</b>=<b>7</b> (128) (uint)</dt> 
<dd>dnode slots allocated in a single operation as a power of 2. The default value minimizes lock contention for the bulk operation performed.</dd> 
<dt><b>dmu_ddt_copies</b>=<b>3</b> (uint)</dt> 
<dd>Controls the number of copies stored for DeDup Table (DDT) objects. Reducing the number of copies to 1 from the previous default of 3 can reduce the write inflation caused by deduplication. This assumes redundancy for this data is provided by the vdev layer. If the DDT is damaged, space may be leaked (not freed) when the DDT can not report the correct reference count.</dd> 
<dt><b>dmu_prefetch_max</b>=<b>134217728</b>B (128 MiB) (uint)</dt> 
<dd>Limit the amount we can prefetch with one call to this amount in bytes. This helps to limit the amount of memory that can be used by prefetching.</dd> 
<dt><b>l2arc_feed_again</b>=<b>1</b>|0 (int)</dt> 
<dd>Turbo L2ARC warm-up. When the L2ARC is cold the fill interval will be set as fast as possible.</dd> 
<dt><b>l2arc_feed_min_ms</b>=<b>200</b> (u64)</dt> 
<dd>Min feed interval in milliseconds. Requires <b>l2arc_feed_again</b>=<var>1</var> and only applicable in related situations.</dd> 
<dt><b>l2arc_feed_secs</b>=<b>1</b> (u64)</dt> 
<dd>Seconds between L2ARC writing.</dd> 
<dt><b>l2arc_headroom</b>=<b>8</b> (u64)</dt> 
<dd>How far through the ARC lists to search for L2ARC cacheable content, expressed as a multiplier of <b>l2arc_write_max</b>. ARC persistence across reboots can be achieved with persistent L2ARC by setting this parameter to <b>0</b>, allowing the full length of ARC lists to be searched for cacheable content.</dd> 
<dt><b>l2arc_headroom_boost</b>=<b>200</b>% (u64)</dt> 
<dd>Scales <b>l2arc_headroom</b> by this percentage when L2ARC contents are being successfully compressed before writing. A value of <b>100</b> disables this feature.</dd> 
<dt><b>l2arc_exclude_special</b>=<b>0</b>|1 (int)</dt> 
<dd>Controls whether buffers present on special vdevs are eligible for caching into L2ARC. If set to 1, exclude dbufs on special vdevs from being cached to L2ARC.</dd> 
<dt><b>l2arc_mfuonly</b>=<b>0</b>|1|2 (int)</dt> 
<dd>Controls whether only MFU metadata and data are cached from ARC into L2ARC. This may be desired to avoid wasting space on L2ARC when reading/writing large amounts of data that are not expected to be accessed more than once. <p>The default is 0, meaning both MRU and MFU data and metadata are cached. When turning off this feature (setting it to 0), some MRU buffers will still be present in ARC and eventually cached on L2ARC. If <b>l2arc_noprefetch</b>=<b>0</b>, some prefetched buffers will be cached to L2ARC, and those might later transition to MRU, in which case the <b>l2arc_mru_asize</b> arcstat will not be <b>0</b>.</p> <p>Setting it to 1 means to L2 cache only MFU data and metadata.</p> <p>Setting it to 2 means to L2 cache all metadata (MRU+MFU) but only MFU data (i.e. MRU data are not cached). This can be the right setting to cache as much metadata as possible even when having high data turnover.</p> <p>Regardless of <b>l2arc_noprefetch</b>, some MFU buffers might be evicted from ARC, accessed later on as prefetches and transition to MRU as prefetches. If accessed again they are counted as MRU and the <b>l2arc_mru_asize</b> arcstat will not be <b>0</b>.</p> <p>The ARC status of L2ARC buffers when they were first cached in L2ARC can be seen in the <b>l2arc_mru_asize</b>, <b>l2arc_mfu_asize</b>, and <b>l2arc_prefetch_asize</b> arcstats when importing the pool or onlining a cache device if persistent L2ARC is enabled.</p> <p>The <b>evict_l2_eligible_mru</b> arcstat does not take into account if this option is enabled as the information provided by the <b>evict_l2_eligible_m[rf]u</b> arcstats can be used to decide if toggling this option is appropriate for the current workload.</p> </dd> 
<dt><b>l2arc_meta_percent</b>=<b>33</b>% (uint)</dt> 
<dd>Percent of ARC size allowed for L2ARC-only headers. Since L2ARC buffers are not evicted on memory pressure, too many headers on a system with an irrationally large L2ARC can render it slow or unusable. This parameter limits L2ARC writes and rebuilds to achieve the target.</dd> 
<dt><b>l2arc_trim_ahead</b>=<b>0</b>% (u64)</dt> 
<dd>Trims ahead of the current write size (<b>l2arc_write_max</b>) on L2ARC devices by this percentage of write size if we have filled the device. If set to <b>100</b> we TRIM twice the space required to accommodate upcoming writes. A minimum of <b>64 MiB</b> will be trimmed. It also enables TRIM of the whole L2ARC device upon creation or addition to an existing pool or if the header of the device is invalid upon importing a pool or onlining a cache device. A value of <b>0</b> disables TRIM on L2ARC altogether and is the default as it can put significant stress on the underlying storage devices. This will vary depending of how well the specific device handles these commands.</dd> 
<dt><b>l2arc_noprefetch</b>=<b>1</b>|0 (int)</dt> 
<dd>Do not write buffers to L2ARC if they were prefetched but not used by applications. In case there are prefetched buffers in L2ARC and this option is later set, we do not read the prefetched buffers from L2ARC. Unsetting this option is useful for caching sequential reads from the disks to L2ARC and serve those reads from L2ARC later on. This may be beneficial in case the L2ARC device is significantly faster in sequential reads than the disks of the pool. <p>Use <b>1</b> to disable and <b>0</b> to enable caching/reading prefetches to/from L2ARC.</p> </dd> 
<dt><b>l2arc_norw</b>=<b>0</b>|1 (int)</dt> 
<dd>No reads during writes.</dd> 
<dt><b>l2arc_write_boost</b>=<b>33554432</b>B (32 MiB) (u64)</dt> 
<dd>Cold L2ARC devices will have <b>l2arc_write_max</b> increased by this amount while they remain cold.</dd> 
<dt><b>l2arc_write_max</b>=<b>33554432</b>B (32 MiB) (u64)</dt> 
<dd>Max write bytes per interval.</dd> 
<dt><b>l2arc_rebuild_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Rebuild the L2ARC when importing a pool (persistent L2ARC). This can be disabled if there are problems importing a pool or attaching an L2ARC device (e.g. the L2ARC device is slow in reading stored log metadata, or the metadata has become somehow fragmented/unusable).</dd> 
<dt><b>l2arc_rebuild_blocks_min_l2size</b>=<b>1073741824</b>B (1 GiB) (u64)</dt> 
<dd>Minimum size of an L2ARC device required in order to write log blocks in it. The log blocks are used upon importing the pool to rebuild the persistent L2ARC. <p>For L2ARC devices less than 1 GiB, the amount of data <code>l2arc_evict</code>() evicts is significant compared to the amount of restored L2ARC data. In this case, do not write log blocks in L2ARC in order not to waste space.</p> </dd> 
<dt><b>metaslab_aliquot</b>=<b>2097152</b>B (2 MiB) (u64)</dt> 
<dd>Metaslab group's per child vdev allocation granularity, in bytes. This is roughly similar to what would be referred to as the &quot;stripe size&quot; in traditional RAID arrays. In normal operation, ZFS will try to write this amount of data to each child of a top-level vdev before moving on to the next top-level vdev.</dd> 
<dt><b>metaslab_bias_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Enable metaslab groups biasing based on their over- or under-utilization relative to the metaslab class average. If disabled, each metaslab group will receive allocations proportional to its capacity.</dd> 
<dt><b>metaslab_perf_bias</b>=<b>1</b>|0|2 (int)</dt> 
<dd>Controls metaslab groups biasing based on their write performance. Setting to 0 makes all metaslab groups receive fixed amounts of allocations. Setting to 2 allows faster metaslab groups to allocate more. Setting to 1 equals to 2 if the pool is write-bound or 0 otherwise. That is, if the pool is limited by write throughput, then allocate more from faster metaslab groups, but if not, try to evenly distribute the allocations.</dd> 
<dt><b>metaslab_force_ganging</b>=<b>16777217</b>B (16 MiB + 1 B) (u64)</dt> 
<dd>Make some blocks above a certain size be gang blocks. This option is used by the test suite to facilitate testing.</dd> 
<dt><b>metaslab_force_ganging_pct</b>=<b>3</b>% (uint)</dt> 
<dd>For blocks that could be forced to be a gang block (due to <b>metaslab_force_ganging</b>), force this many of them to be gang blocks.</dd> 
<dt><b>brt_zap_prefetch</b>=<b>1</b>|0 (int)</dt> 
<dd>Controls prefetching BRT records for blocks which are going to be cloned.</dd> 
<dt><b>brt_zap_default_bs</b>=<b>13</b> (8 KiB) (int)</dt> 
<dd>Default BRT ZAP data block size as a power of 2. Note that changing this after creating a BRT on the pool will not affect existing BRTs, only newly created ones.</dd> 
<dt><b>brt_zap_default_ibs</b>=<b>13</b> (8 KiB) (int)</dt> 
<dd>Default BRT ZAP indirect block size as a power of 2. Note that changing this after creating a BRT on the pool will not affect existing BRTs, only newly created ones.</dd> 
<dt><b>ddt_zap_default_bs</b>=<b>15</b> (32 KiB) (int)</dt> 
<dd>Default DDT ZAP data block size as a power of 2. Note that changing this after creating a DDT on the pool will not affect existing DDTs, only newly created ones.</dd> 
<dt><b>ddt_zap_default_ibs</b>=<b>15</b> (32 KiB) (int)</dt> 
<dd>Default DDT ZAP indirect block size as a power of 2. Note that changing this after creating a DDT on the pool will not affect existing DDTs, only newly created ones.</dd> 
<dt><b>zfs_default_bs</b>=<b>9</b> (512 B) (int)</dt> 
<dd>Default dnode block size as a power of 2.</dd> 
<dt><b>zfs_default_ibs</b>=<b>17</b> (128 KiB) (int)</dt> 
<dd>Default dnode indirect block size as a power of 2.</dd> 
<dt><b>zfs_dio_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Enable Direct I/O. If this setting is 0, then all I/O requests will be directed through the ARC acting as though the dataset property <b>direct</b> was set to <b>disabled</b>.</dd> 
<dt><b>zfs_dio_strict</b>=<b>0</b>|1 (int)</dt> 
<dd>Strictly enforce alignment for Direct I/O requests, returning <b>EINVAL</b> if not page-aligned instead of silently falling back to uncached I/O.</dd> 
<dt><b>zfs_history_output_max</b>=<b>1048576</b>B (1 MiB) (u64)</dt> 
<dd>When attempting to log an output nvlist of an ioctl in the on-disk history, the output will not be stored if it is larger than this size (in bytes). This must be less than <b>DMU_MAX_ACCESS</b> (64 MiB). This applies primarily to <code>zfs_ioc_channel_program</code>() (cf. zfs-program(8)).</dd> 
<dt><b>zfs_keep_log_spacemaps_at_export</b>=<b>0</b>|1 (int)</dt> 
<dd>Prevent log spacemaps from being destroyed during pool exports and destroys.</dd> 
<dt><b>zfs_metaslab_segment_weight_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Enable/disable segment-based metaslab selection.</dd> 
<dt><b>zfs_metaslab_switch_threshold</b>=<b>2</b> (int)</dt> 
<dd>When using segment-based metaslab selection, continue allocating from the active metaslab until this option's worth of buckets have been exhausted.</dd> 
<dt><b>metaslab_debug_load</b>=<b>0</b>|1 (int)</dt> 
<dd>Load all metaslabs during pool import.</dd> 
<dt><b>metaslab_debug_unload</b>=<b>0</b>|1 (int)</dt> 
<dd>Prevent metaslabs from being unloaded.</dd> 
<dt><b>metaslab_fragmentation_factor_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Enable use of the fragmentation metric in computing metaslab weights.</dd> 
<dt><b>metaslab_df_max_search</b>=<b>16777216</b>B (16 MiB) (uint)</dt> 
<dd>Maximum distance to search forward from the last offset. Without this limit, fragmented pools can see <i>&gt;100`000</i> iterations and <code>metaslab_block_picker</code>() becomes the performance limiting factor on high-performance storage. <p>With the default setting of <b>16 MiB</b>, we typically see less than <i>500</i> iterations, even with very fragmented <b>ashift</b>=<b>9</b> pools. The maximum number of iterations possible is <b>metaslab_df_max_search / 2^(ashift+1)</b>. With the default setting of <b>16 MiB</b> this is <i>16*1024</i> (with <b>ashift</b>=<b>9</b>) or <i>2*1024</i> (with <b>ashift</b>=<b>12</b>).</p> </dd> 
<dt><b>metaslab_df_use_largest_segment</b>=<b>0</b>|1 (int)</dt> 
<dd>If not searching forward (due to <b>metaslab_df_max_search</b>, <b>metaslab_df_free_pct</b>, or <b>metaslab_df_alloc_threshold</b>), this tunable controls which segment is used. If set, we will use the largest free segment. If unset, we will use a segment of at least the requested size.</dd> 
<dt><b>zfs_metaslab_max_size_cache_sec</b>=<b>3600</b>s (1 hour) (u64)</dt> 
<dd>When we unload a metaslab, we cache the size of the largest free chunk. We use that cached size to determine whether or not to load a metaslab for a given allocation. As more frees accumulate in that metaslab while it's unloaded, the cached max size becomes less and less accurate. After a number of seconds controlled by this tunable, we stop considering the cached max size and start considering only the histogram instead.</dd> 
<dt><b>zfs_metaslab_mem_limit</b>=<b>25</b>% (uint)</dt> 
<dd>When we are loading a new metaslab, we check the amount of memory being used to store metaslab range trees. If it is over a threshold, we attempt to unload the least recently used metaslab to prevent the system from clogging all of its memory with range trees. This tunable sets the percentage of total system memory that is the threshold.</dd> 
<dt><b>zfs_metaslab_try_hard_before_gang</b>=<b>0</b>|1 (int)</dt> 
<dd> <ul> <li>If unset, we will first try normal allocation.</li> <li>If that fails then we will do a gang allocation.</li> <li>If that fails then we will do a &quot;try hard&quot; gang allocation.</li> <li>If that fails then we will have a multi-layer gang block.</li> </ul>  <ul> <li>If set, we will first try normal allocation.</li> <li>If that fails then we will do a &quot;try hard&quot; allocation.</li> <li>If that fails we will do a gang allocation.</li> <li>If that fails we will do a &quot;try hard&quot; gang allocation.</li> <li>If that fails then we will have a multi-layer gang block.</li> </ul> </dd> 
<dt><b>zfs_metaslab_find_max_tries</b>=<b>100</b> (uint)</dt> 
<dd>When not trying hard, we only consider this number of the best metaslabs. This improves performance, especially when there are many metaslabs per vdev and the allocation can't actually be satisfied (so we would otherwise iterate all metaslabs).</dd> 
<dt><b>zfs_vdev_default_ms_count</b>=<b>200</b> (uint)</dt> 
<dd>When a vdev is added, target this number of metaslabs per top-level vdev.</dd> 
<dt><b>zfs_vdev_default_ms_shift</b>=<b>29</b> (512 MiB) (uint)</dt> 
<dd>Default lower limit for metaslab size.</dd> 
<dt><b>zfs_vdev_max_ms_shift</b>=<b>34</b> (16 GiB) (uint)</dt> 
<dd>Default upper limit for metaslab size.</dd> 
<dt><b>zfs_vdev_max_auto_ashift</b>=<b>14</b> (uint)</dt> 
<dd>Maximum ashift used when optimizing for logical → physical sector size on new top-level vdevs. May be increased up to <b>ASHIFT_MAX</b> (16), but this may negatively impact pool space efficiency.</dd> 
<dt><b>zfs_vdev_direct_write_verify</b>=<b>Linux 1</b> | <b>FreeBSD 0</b> (uint)</dt> 
<dd>If non-zero, then a Direct I/O write's checksum will be verified every time the write is issued and before it is committed to the block pointer. In the event the checksum is not valid then the I/O operation will return EIO. This module parameter can be used to detect if the contents of the users buffer have changed in the process of doing a Direct I/O write. It can also help to identify if reported checksum errors are tied to Direct I/O writes. Each verify error causes a <b>dio_verify_wr</b> zevent. Direct Write I/O checksum verify errors can be seen with <code>zpool</code> <code>status</code> <code>-d</code>. The default value for this is 1 on Linux, but is 0 for FreeBSD because user pages can be placed under write protection in FreeBSD before the Direct I/O write is issued.</dd> 
<dt><b>zfs_vdev_min_auto_ashift</b>=<b>ASHIFT_MIN</b> (9) (uint)</dt> 
<dd>Minimum ashift used when creating new top-level vdevs.</dd> 
<dt><b>zfs_vdev_min_ms_count</b>=<b>16</b> (uint)</dt> 
<dd>Minimum number of metaslabs to create in a top-level vdev.</dd> 
<dt><b>vdev_validate_skip</b>=<b>0</b>|1 (int)</dt> 
<dd>Skip label validation steps during pool import. Changing is not recommended unless you know what you're doing and are recovering a damaged label.</dd> 
<dt><b>zfs_vdev_ms_count_limit</b>=<b>131072</b> (128k) (uint)</dt> 
<dd>Practical upper limit of total metaslabs per top-level vdev.</dd> 
<dt><b>metaslab_preload_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Enable metaslab group preloading.</dd> 
<dt><b>metaslab_preload_limit</b>=<b>10</b> (uint)</dt> 
<dd>Maximum number of metaslabs per group to preload</dd> 
<dt><b>metaslab_preload_pct</b>=<b>50</b> (uint)</dt> 
<dd>Percentage of CPUs to run a metaslab preload taskq</dd> 
<dt><b>metaslab_lba_weighting_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Give more weight to metaslabs with lower LBAs, assuming they have greater bandwidth, as is typically the case on a modern constant angular velocity disk drive.</dd> 
<dt><b>metaslab_unload_delay</b>=<b>32</b> (uint)</dt> 
<dd>After a metaslab is used, we keep it loaded for this many TXGs, to attempt to reduce unnecessary reloading. Note that both this many TXGs and <b>metaslab_unload_delay_ms</b> milliseconds must pass before unloading will occur.</dd> 
<dt><b>metaslab_unload_delay_ms</b>=<b>600000</b>ms (10 min) (uint)</dt> 
<dd>After a metaslab is used, we keep it loaded for this many milliseconds, to attempt to reduce unnecessary reloading. Note, that both this many milliseconds and <b>metaslab_unload_delay</b> TXGs must pass before unloading will occur.</dd> 
<dt><b>reference_history</b>=<b>3</b> (uint)</dt> 
<dd>Maximum reference holders being tracked when reference_tracking_enable is active.</dd> 
<dt><b>raidz_expand_max_copy_bytes</b>=<b>160MB</b> (ulong)</dt> 
<dd>Max amount of memory to use for RAID-Z expansion I/O. This limits how much I/O can be outstanding at once.</dd> 
<dt><b>raidz_expand_max_reflow_bytes</b>=<b>0</b> (ulong)</dt> 
<dd>For testing, pause RAID-Z expansion when reflow amount reaches this value.</dd> 
<dt><b>raidz_io_aggregate_rows</b>=<b>4</b> (ulong)</dt> 
<dd>For expanded RAID-Z, aggregate reads that have more rows than this.</dd> 
<dt><b>reference_history</b>=<b>3</b> (int)</dt> 
<dd>Maximum reference holders being tracked when reference_tracking_enable is active.</dd> 
<dt><b>reference_tracking_enable</b>=<b>0</b>|1 (int)</dt> 
<dd>Track reference holders to <b>refcount_t</b> objects (debug builds only).</dd> 
<dt><b>send_holes_without_birth_time</b>=<b>1</b>|0 (int)</dt> 
<dd>When set, the <b>hole_birth</b> optimization will not be used, and all holes will always be sent during a <code>zfs</code> <code>send</code>. This is useful if you suspect your datasets are affected by a bug in <b>hole_birth</b>.</dd> 
<dt><b>spa_config_path</b>=/etc/zfs/zpool.cache (charp)</dt> 
<dd>SPA config file.</dd> 
<dt><b>spa_asize_inflation</b>=<b>24</b> (uint)</dt> 
<dd>Multiplication factor used to estimate actual disk consumption from the size of data being written. The default value is a worst case estimate, but lower values may be valid for a given pool depending on its configuration. Pool administrators who understand the factors involved may wish to specify a more realistic inflation factor, particularly if they operate close to quota or capacity limits.</dd> 
<dt><b>spa_load_print_vdev_tree</b>=<b>0</b>|1 (int)</dt> 
<dd>Whether to print the vdev tree in the debugging message buffer during pool import.</dd> 
<dt><b>spa_load_verify_data</b>=<b>1</b>|0 (int)</dt> 
<dd>Whether to traverse data blocks during an &quot;extreme rewind&quot; (<code>-X</code>) import. <p>An extreme rewind import normally performs a full traversal of all blocks in the pool for verification. If this parameter is unset, the traversal skips non-metadata blocks. It can be toggled once the import has started to stop or start the traversal of non-metadata blocks.</p> </dd> 
<dt><b>spa_load_verify_metadata</b>=<b>1</b>|0 (int)</dt> 
<dd>Whether to traverse blocks during an &quot;extreme rewind&quot; (<code>-X</code>) pool import. <p>An extreme rewind import normally performs a full traversal of all blocks in the pool for verification. If this parameter is unset, the traversal is not performed. It can be toggled once the import has started to stop or start the traversal.</p> </dd> 
<dt><b>spa_load_verify_shift</b>=<b>4</b> (1/16th) (uint)</dt> 
<dd>Sets the maximum number of bytes to consume during pool import to the log2 fraction of the target ARC size.</dd> 
<dt><b>spa_slop_shift</b>=<b>5</b> (1/32nd) (int)</dt> 
<dd>Normally, we don't allow the last <b>3.2%</b> (<b>1/2^spa_slop_shift</b>) of space in the pool to be consumed. This ensures that we don't run the pool completely out of space, due to unaccounted changes (e.g. to the MOS). It also limits the worst-case time to allocate space. If we have less than this amount of free space, most ZPL operations (e.g. write, create) will return <b>ENOSPC</b>.</dd> 
<dt><b>spa_num_allocators</b>=<b>4</b> (int)</dt> 
<dd>Determines the number of block allocators to use per spa instance. Capped by the number of actual CPUs in the system via <b>spa_cpus_per_allocator</b>. <p>Note that setting this value too high could result in performance degradation and/or excess fragmentation. Set value only applies to pools imported/created after that.</p> </dd> 
<dt><b>spa_cpus_per_allocator</b>=<b>4</b> (int)</dt> 
<dd>Determines the minimum number of CPUs in a system for block allocator per spa instance. Set value only applies to pools imported/created after that.</dd> 
<dt><b>spa_upgrade_errlog_limit</b>=<b>0</b> (uint)</dt> 
<dd>Limits the number of on-disk error log entries that will be converted to the new format when enabling the <b>head_errlog</b> feature. The default is to convert all log entries.</dd> 
<dt><b>vdev_read_sit_out_secs</b>=<b>600</b>s (10 min) (ulong)</dt> 
<dd>When a slow disk outlier is detected it is placed in a sit out state. While sitting out the disk will not participate in normal reads, instead its data will be reconstructed as needed from parity. Scrub operations will always read from a disk, even if it's sitting out. A number of disks in a RAID-Z or dRAID vdev may sit out at the same time, up to the number of parity devices. Writes will still be issued to a disk which is sitting out to maintain full redundancy. Defaults to 600 seconds and a value of zero disables disk sit-outs in general, including slow disk outlier detection.</dd> 
<dt><b>vdev_raidz_outlier_check_interval_ms</b>=<b>1000</b>ms (1 sec) (ulong)</dt> 
<dd>How often each RAID-Z and dRAID vdev will check for slow disk outliers. Increasing this interval will reduce the sensitivity of detection (since all I/Os since the last check are included in the statistics), but will slow the response to a disk developing a problem. Defaults to once per second; setting extremely small values may cause negative performance effects.</dd> 
<dt><b>vdev_raidz_outlier_insensitivity</b>=<b>50</b> (uint)</dt> 
<dd>When performing slow outlier checks for RAID-Z and dRAID vdevs, this value is used to determine how far out an outlier must be before it counts as an event worth consdering. This is phrased as &quot;insensitivity&quot; because larger values result in fewer detections. Smaller values will result in more aggressive sitting out of disks that may have problems, but may significantly increase the rate of spurious sit-outs. <p>To provide a more technical definition of this parameter, this is the multiple of the inter-quartile range (IQR) that is being used in a Tukey's Fence detection algorithm. This is much higher than a normal Tukey's Fence k-value, because the distribution under consideration is probably an extreme-value distribution, rather than a more typical Gaussian distribution.</p> </dd> 
<dt><b>vdev_removal_max_span</b>=<b>32768</b>B (32 KiB) (uint)</dt> 
<dd>During top-level vdev removal, chunks of data are copied from the vdev which may include free space in order to trade bandwidth for IOPS. This parameter determines the maximum span of free space, in bytes, which will be included as &quot;unnecessary&quot; data in a chunk of copied data. <p>The default value here was chosen to align with <b>zfs_vdev_read_gap_limit</b>, which is a similar concept when doing regular reads (but there's no reason it has to be the same).</p> </dd> 
<dt><b>vdev_file_logical_ashift</b>=<b>9</b> (512 B) (u64)</dt> 
<dd>Logical ashift for file-based devices.</dd> 
<dt><b>vdev_file_physical_ashift</b>=<b>9</b> (512 B) (u64)</dt> 
<dd>Physical ashift for file-based devices.</dd> 
<dt><b>zap_iterate_prefetch</b>=<b>1</b>|0 (int)</dt> 
<dd>If set, when we start iterating over a ZAP object, prefetch the entire object (all leaf blocks). However, this is limited by <b>dmu_prefetch_max</b>.</dd> 
<dt><b>zap_micro_max_size</b>=<b>131072</b>B (128 KiB) (int)</dt> 
<dd>Maximum micro ZAP size. A &quot;micro&quot; ZAP is upgraded to a &quot;fat&quot; ZAP once it grows beyond the specified size. Sizes higher than 128KiB will be clamped to 128KiB unless the <b>large_microzap</b> feature is enabled.</dd> 
<dt><b>zap_shrink_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>If set, adjacent empty ZAP blocks will be collapsed, reducing disk space.</dd> 
<dt><b>zfetch_min_distance</b>=<b>4194304</b>B (4 MiB) (uint)</dt> 
<dd>Min bytes to prefetch per stream. Prefetch distance starts from the demand access size and quickly grows to this value, doubling on each hit. After that it may grow further by 1/8 per hit, but only if some prefetch since last time haven't completed in time to satisfy demand request, i.e. prefetch depth didn't cover the read latency or the pool got saturated.</dd> 
<dt><b>zfetch_max_distance</b>=<b>67108864</b>B (64 MiB) (uint)</dt> 
<dd>Max bytes to prefetch per stream.</dd> 
<dt><b>zfetch_max_idistance</b>=<b>67108864</b>B (64 MiB) (uint)</dt> 
<dd>Max bytes to prefetch indirects for per stream.</dd> 
<dt><b>zfetch_max_reorder</b>=<b>16777216</b>B (16 MiB) (uint)</dt> 
<dd>Requests within this byte distance from the current prefetch stream position are considered parts of the stream, reordered due to parallel processing. Such requests do not advance the stream position immediately unless <b>zfetch_hole_shift</b> fill threshold is reached, but saved to fill holes in the stream later.</dd> 
<dt><b>zfetch_max_streams</b>=<b>8</b> (uint)</dt> 
<dd>Max number of streams per zfetch (prefetch streams per file).</dd> 
<dt><b>zfetch_min_sec_reap</b>=<b>1</b> (uint)</dt> 
<dd>Min time before inactive prefetch stream can be reclaimed</dd> 
<dt><b>zfetch_max_sec_reap</b>=<b>2</b> (uint)</dt> 
<dd>Max time before inactive prefetch stream can be deleted</dd> 
<dt><b>zfs_abd_scatter_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Enables ARC from using scatter/gather lists and forces all allocations to be linear in kernel memory. Disabling can improve performance in some code paths at the expense of fragmented kernel memory.</dd> 
<dt><b>zfs_abd_scatter_max_order</b>=<b>MAX_ORDER-1</b> (uint)</dt> 
<dd>Maximum number of consecutive memory pages allocated in a single block for scatter/gather lists. <p>The value of <b>MAX_ORDER</b> depends on kernel configuration.</p> </dd> 
<dt><b>zfs_abd_scatter_min_size</b>=<b>1536</b>B (1.5 KiB) (uint)</dt> 
<dd>This is the minimum allocation size that will use scatter (page-based) ABDs. Smaller allocations will use linear ABDs.</dd> 
<dt><b>zfs_arc_dnode_limit</b>=<b>0</b>B (u64)</dt> 
<dd>When the number of bytes consumed by dnodes in the ARC exceeds this number of bytes, try to unpin some of it in response to demand for non-metadata. This value acts as a ceiling to the amount of dnode metadata, and defaults to <b>0</b>, which indicates that a percent which is based on <b>zfs_arc_dnode_limit_percent</b> of the ARC meta buffers that may be used for dnodes.</dd> 
<dt><b>zfs_arc_dnode_limit_percent</b>=<b>10</b>% (u64)</dt> 
<dd>Percentage that can be consumed by dnodes of ARC meta buffers. <p>See also <b>zfs_arc_dnode_limit</b>, which serves a similar purpose but has a higher priority if nonzero.</p> </dd> 
<dt><b>zfs_arc_dnode_reduce_percent</b>=<b>10</b>% (u64)</dt> 
<dd>Percentage of ARC dnodes to try to scan in response to demand for non-metadata when the number of bytes consumed by dnodes exceeds <b>zfs_arc_dnode_limit</b>.</dd> 
<dt><b>zfs_arc_average_blocksize</b>=<b>8192</b>B (8 KiB) (uint)</dt> 
<dd>The ARC's buffer hash table is sized based on the assumption of an average block size of this value. This works out to roughly 1 MiB of hash table per 1 GiB of physical memory with 8-byte pointers. For configurations with a known larger average block size, this value can be increased to reduce the memory footprint.</dd> 
<dt><b>zfs_arc_eviction_pct</b>=<b>200</b>% (uint)</dt> 
<dd>When <code>arc_is_overflowing</code>(), <code>arc_get_data_impl</code>() waits for this percent of the requested amount of data to be evicted. For example, by default, for every <i>2 KiB</i> that's evicted, <i>1 KiB</i> of it may be &quot;reused&quot; by a new allocation. Since this is above <b>100</b>%, it ensures that progress is made towards getting <b>arc_size</b> under <b>arc_c</b>. Since this is finite, it ensures that allocations can still happen, even during the potentially long time that <b>arc_size</b> is more than <b>arc_c</b>.</dd> 
<dt><b>zfs_arc_evict_batch_limit</b>=<b>10</b> (uint)</dt> 
<dd>Number ARC headers to evict per sub-list before proceeding to another sub-list. This batch-style operation prevents entire sub-lists from being evicted at once but comes at a cost of additional unlocking and locking.</dd> 
<dt><b>zfs_arc_evict_batches_limit</b>=<b>5</b> (uint)</dt> 
<dd>Number of <b>zfs_arc_evict_batch_limit</b> batches to process per parallel eviction task under heavy load to reduce number of context switches.</dd> 
<dt><b>zfs_arc_evict_threads</b>=<b>0</b> (int)</dt> 
<dd>Sets the number of ARC eviction threads to be used. <p>If set greater than 0, ZFS will dedicate up to that many threads to ARC eviction. Each thread will process one sub-list at a time, until the eviction target is reached or all sub-lists have been processed. When set to 0, ZFS will compute a reasonable number of eviction threads based on the number of CPUs.</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td><b></b></td> <td>CPUs</td> <td>Threads</td> </tr> <tr> <td><b></b></td> <td>1-4</td> <td>1</td> </tr> <tr> <td><b></b></td> <td>5-8</td> <td>2</td> </tr> <tr> <td><b></b></td> <td>9-15</td> <td>3</td> </tr> <tr> <td><b></b></td> <td>16-31</td> <td>4</td> </tr> <tr> <td><b></b></td> <td>32-63</td> <td>6</td> </tr> <tr> <td><b></b></td> <td>64-95</td> <td>8</td> </tr> <tr> <td><b></b></td> <td>96-127</td> <td>9</td> </tr> <tr> <td><b></b></td> <td>128-160</td> <td>11</td> </tr> <tr> <td><b></b></td> <td>160-191</td> <td>12</td> </tr> <tr> <td><b></b></td> <td>192-223</td> <td>13</td> </tr> <tr> <td><b></b></td> <td>224-255</td> <td>14</td> </tr> <tr> <td><b></b></td> <td>256+</td> <td>16</td> </tr> </table> <p>More threads may improve the responsiveness of ZFS to memory pressure. This can be important for performance when eviction from the ARC becomes a bottleneck for reads and writes.</p> <p>This parameter can only be set at module load time.</p> </dd> 
<dt><b>zfs_arc_grow_retry</b>=<b>0</b>s (uint)</dt> 
<dd>If set to a non zero value, it will replace the <b>arc_grow_retry</b> value with this value. The <b>arc_grow_retry</b> value (default <b>5</b>s) is the number of seconds the ARC will wait before trying to resume growth after a memory pressure event.</dd> 
<dt><b>zfs_arc_lotsfree_percent</b>=<b>10</b>% (int)</dt> 
<dd>Throttle I/O when free system memory drops below this percentage of total system memory. Setting this value to <b>0</b> will disable the throttle.</dd> 
<dt><b>zfs_arc_max</b>=<b>0</b>B (u64)</dt> 
<dd>Max size of ARC in bytes. If <b>0</b>, then the max size of ARC is determined by the amount of system memory installed. The larger of <b>all_system_memory</b> - <b>1 GiB</b> and <b>5/8</b> × <b>all_system_memory</b> will be used as the limit. This value must be at least <b>67108864</b>B (64 MiB). <p>This value can be changed dynamically, with some caveats. It cannot be set back to <b>0</b> while running, and reducing it below the current ARC size will not cause the ARC to shrink without memory pressure to induce shrinking.</p> </dd> 
<dt><b>zfs_arc_meta_balance</b>=<b>500</b> (uint)</dt> 
<dd>Balance between metadata and data on ghost hits. Values above 100 increase metadata caching by proportionally reducing effect of ghost data hits on target data/metadata rate.</dd> 
<dt><b>zfs_arc_min</b>=<b>0</b>B (u64)</dt> 
<dd>Min size of ARC in bytes. If set to <b>0</b>, <b>arc_c_min</b> will default to consuming the larger of <b>32 MiB</b> and <b>all_system_memory</b> / <b>32</b>.</dd> 
<dt><b>zfs_arc_min_prefetch_ms</b>=<b>0</b>ms(≡1s) (uint)</dt> 
<dd>Minimum time prefetched blocks are locked in the ARC.</dd> 
<dt><b>zfs_arc_min_prescient_prefetch_ms</b>=<b>0</b>ms(≡6s) (uint)</dt> 
<dd>Minimum time &quot;prescient prefetched&quot; blocks are locked in the ARC. These blocks are meant to be prefetched fairly aggressively ahead of the code that may use them.</dd> 
<dt><b>zfs_arc_prune_task_threads</b>=<b>1</b> (int)</dt> 
<dd>Number of arc_prune threads. FreeBSD does not need more than one. Linux may theoretically use one per mount point up to number of CPUs, but that was not proven to be useful.</dd> 
<dt><b>zfs_max_missing_tvds</b>=<b>0</b> (int)</dt> 
<dd>Number of missing top-level vdevs which will be allowed during pool import (only in read-only mode).</dd> 
<dt><b>zfs_max_nvlist_src_size</b>= <b>0</b> (u64)</dt> 
<dd>Maximum size in bytes allowed to be passed as <b>zc_nvlist_src_size</b> for ioctls on /dev/zfs. This prevents a user from causing the kernel to allocate an excessive amount of memory. When the limit is exceeded, the ioctl fails with <b>EINVAL</b> and a description of the error is sent to the zfs-dbgmsg log. This parameter should not need to be touched under normal circumstances. If <b>0</b>, equivalent to a quarter of the user-wired memory limit under FreeBSD and to <b>134217728</b>B (128 MiB) under Linux.</dd> 
<dt><b>zfs_multilist_num_sublists</b>=<b>0</b> (uint)</dt> 
<dd>To allow more fine-grained locking, each ARC state contains a series of lists for both data and metadata objects. Locking is performed at the level of these &quot;sub-lists&quot;. This parameters controls the number of sub-lists per ARC state, and also applies to other uses of the multilist data structure. <p>If <b>0</b>, equivalent to the greater of the number of online CPUs and <b>4</b>.</p> </dd> 
<dt><b>zfs_arc_overflow_shift</b>=<b>8</b> (int)</dt> 
<dd>The ARC size is considered to be overflowing if it exceeds the current ARC target size (<b>arc_c</b>) by thresholds determined by this parameter. Exceeding by (<b>arc_c</b> &gt;&gt; <b>zfs_arc_overflow_shift</b>) / <b>2</b> starts ARC reclamation process. If that appears insufficient, exceeding by (<b>arc_c</b> &gt;&gt; <b>zfs_arc_overflow_shift</b>) × <b>1.5</b> blocks new buffer allocation until the reclaim thread catches up. Started reclamation process continues till ARC size returns below the target size. <p>The default value of <b>8</b> causes the ARC to start reclamation if it exceeds the target size by <i>0.2%</i> of the target size, and block allocations by <i>0.6%</i>.</p> </dd> 
<dt><b>zfs_arc_shrink_shift</b>=<b>0</b> (uint)</dt> 
<dd>If nonzero, this will update <b>arc_shrink_shift</b> (default <b>7</b>) with the new value.</dd> 
<dt><b>zfs_arc_pc_percent</b>=<b>0</b>% (off) (uint)</dt> 
<dd>Percent of pagecache to reclaim ARC to. <p>This tunable allows the ZFS ARC to play more nicely with the kernel's LRU pagecache. It can guarantee that the ARC size won't collapse under scanning pressure on the pagecache, yet still allows the ARC to be reclaimed down to <b>zfs_arc_min</b> if necessary. This value is specified as percent of pagecache size (as measured by <b>NR_ACTIVE_FILE</b> + <b>NR_INACTIVE_FILE</b>), where that percent may exceed <b>100</b>. This only operates during memory pressure/reclaim.</p> </dd> 
<dt><b>zfs_arc_shrinker_limit</b>=<b>0</b> (int)</dt> 
<dd>This is a limit on how many pages the ARC shrinker makes available for eviction in response to one page allocation attempt. Note that in practice, the kernel's shrinker can ask us to evict up to about four times this for one allocation attempt. To reduce OOM risk, this limit is applied for kswapd reclaims only. <p>For example a value of <b>10000</b> (in practice, <i>160 MiB</i> per allocation attempt with 4 KiB pages) limits the amount of time spent attempting to reclaim ARC memory to less than 100 ms per allocation attempt, even with a small average compressed block size of ~8 KiB.</p> <p>The parameter can be set to 0 (zero) to disable the limit, and only applies on Linux.</p> </dd> 
<dt><b>zfs_arc_shrinker_seeks</b>=<b>2</b> (int)</dt> 
<dd>Relative cost of ARC eviction on Linux, AKA number of seeks needed to restore evicted page. Bigger values make ARC more precious and evictions smaller, comparing to other kernel subsystems. Value of 4 means parity with page cache.</dd> 
<dt><b>zfs_arc_sys_free</b>=<b>0</b>B (u64)</dt> 
<dd>The target number of bytes the ARC should leave as free memory on the system. If zero, equivalent to the bigger of <b>512 KiB</b> and <b>all_system_memory/64</b>.</dd> 
<dt><b>zfs_checksum_events_per_second</b>=<b>20</b>/s (uint)</dt> 
<dd>Rate limit checksum events to this many per second. Note that this should not be set below the ZED thresholds (currently 10 checksums over 10 seconds) or else the daemon may not trigger any action.</dd> 
<dt><b>zfs_commit_timeout_pct</b>=<b>10</b>% (uint)</dt> 
<dd>This controls the amount of time that a ZIL block (lwb) will remain &quot;open&quot; when it isn't &quot;full&quot;, and it has a thread waiting for it to be committed to stable storage. The timeout is scaled based on a percentage of the last lwb latency to avoid significantly impacting the latency of each individual transaction record (itx).</dd> 
<dt><b>zfs_condense_indirect_commit_entry_delay_ms</b>=<b>0</b>ms (int)</dt> 
<dd>Vdev indirection layer (used for device removal) sleeps for this many milliseconds during mapping generation. Intended for use with the test suite to throttle vdev removal speed.</dd> 
<dt><b>zfs_condense_indirect_obsolete_pct</b>=<b>25</b>% (uint)</dt> 
<dd>Minimum percent of obsolete bytes in vdev mapping required to attempt to condense (see <b>zfs_condense_indirect_vdevs_enable</b>). Intended for use with the test suite to facilitate triggering condensing as needed.</dd> 
<dt><b>zfs_condense_indirect_vdevs_enable</b>=<b>1</b>|0 (int)</dt> 
<dd>Enable condensing indirect vdev mappings. When set, attempt to condense indirect vdev mappings if the mapping uses more than <b>zfs_condense_min_mapping_bytes</b> bytes of memory and if the obsolete space map object uses more than <b>zfs_condense_max_obsolete_bytes</b> bytes on-disk. The condensing process is an attempt to save memory by removing obsolete mappings.</dd> 
<dt><b>zfs_condense_max_obsolete_bytes</b>=<b>1073741824</b>B (1 GiB) (u64)</dt> 
<dd>Only attempt to condense indirect vdev mappings if the on-disk size of the obsolete space map object is greater than this number of bytes (see <b>zfs_condense_indirect_vdevs_enable</b>).</dd> 
<dt><b>zfs_condense_min_mapping_bytes</b>=<b>131072</b>B (128 KiB) (u64)</dt> 
<dd>Minimum size vdev mapping to attempt to condense (see <b>zfs_condense_indirect_vdevs_enable</b>).</dd> 
<dt><b>zfs_dbgmsg_enable</b>=<b>1</b>|0 (int)</dt> 
<dd>Internally ZFS keeps a small log to facilitate debugging. The log is enabled by default, and can be disabled by unsetting this option. The contents of the log can be accessed by reading /proc/spl/kstat/zfs/dbgmsg. Writing <b>0</b> to the file clears the log. <p>This setting does not influence debug prints due to <b>zfs_flags</b>.</p> </dd> 
<dt><b>zfs_dbgmsg_maxsize</b>=<b>4194304</b>B (4 MiB) (uint)</dt> 
<dd>Maximum size of the internal ZFS debug log.</dd> 
<dt><b>zfs_dbuf_state_index</b>=<b>0</b> (int)</dt> 
<dd>Historically used for controlling what reporting was available under /proc/spl/kstat/zfs. No effect.</dd> 
<dt><b>zfs_deadman_checktime_ms</b>=<b>60000</b>ms (1 min) (u64)</dt> 
<dd>Check time in milliseconds. This defines the frequency at which we check for hung I/O requests and potentially invoke the <b>zfs_deadman_failmode</b> behavior.</dd> 
<dt><b>zfs_deadman_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>When a pool sync operation takes longer than <b>zfs_deadman_synctime_ms</b>, or when an individual I/O operation takes longer than <b>zfs_deadman_ziotime_ms</b>, then the operation is considered to be &quot;hung&quot;. If <b>zfs_deadman_enabled</b> is set, then the deadman behavior is invoked as described by <b>zfs_deadman_failmode</b>. By default, the deadman is enabled and set to <b>wait</b> which results in &quot;hung&quot; I/O operations only being logged. The deadman is automatically disabled when a pool gets suspended.</dd> 
<dt><b>zfs_deadman_events_per_second</b>=<b>1</b>/s (int)</dt> 
<dd>Rate limit deadman zevents (which report hung I/O operations) to this many per second.</dd> 
<dt><b>zfs_deadman_failmode</b>=<b>wait</b> (charp)</dt> 
<dd>Controls the failure behavior when the deadman detects a &quot;hung&quot; I/O operation. Valid values are: <dl> 
<dt><b>wait</b></dt> 
<dd>Wait for a &quot;hung&quot; operation to complete. For each &quot;hung&quot; operation a &quot;deadman&quot; event will be posted describing that operation.</dd> 
<dt><b>continue</b></dt> 
<dd>Attempt to recover from a &quot;hung&quot; operation by re-dispatching it to the I/O pipeline if possible.</dd> 
<dt><b>panic</b></dt> 
<dd>Panic the system. This can be used to facilitate automatic fail-over to a properly configured fail-over partner.</dd> </dl> </dd> 
<dt><b>zfs_deadman_synctime_ms</b>=<b>600000</b>ms (10 min) (u64)</dt> 
<dd>Interval in milliseconds after which the deadman is triggered and also the interval after which a pool sync operation is considered to be &quot;hung&quot;. Once this limit is exceeded the deadman will be invoked every <b>zfs_deadman_checktime_ms</b> milliseconds until the pool sync completes.</dd> 
<dt><b>zfs_deadman_ziotime_ms</b>=<b>300000</b>ms (5 min) (u64)</dt> 
<dd>Interval in milliseconds after which the deadman is triggered and an individual I/O operation is considered to be &quot;hung&quot;. As long as the operation remains &quot;hung&quot;, the deadman will be invoked every <b>zfs_deadman_checktime_ms</b> milliseconds until the operation completes.</dd> 
<dt><b>zfs_dedup_prefetch</b>=<b>0</b>|1 (int)</dt> 
<dd>Enable prefetching dedup-ed blocks which are going to be freed.</dd> 
<dt><b>zfs_dedup_log_flush_min_time_ms</b>=<b>1000</b>(uint)</dt> 
<dd>Minimum time to spend on dedup log flush each transaction. <p>At least this long will be spent flushing dedup log entries each transaction, up to <b>zfs_txg_timeout</b>. This occurs even if doing so would delay the transaction, that is, other IO completes under this time.</p> </dd> 
<dt><b>zfs_dedup_log_flush_entries_min</b>=<b>100</b>(uint)</dt> 
<dd>Flush at least this many entries each transaction. <p>OpenZFS will flush a fraction of the log every TXG, to keep the size proportional to the ingest rate (see <b>zfs_dedup_log_flush_txgs</b>). This sets the minimum for that estimate, which prevents the backlog from completely draining if the ingest rate falls. Raising it can force OpenZFS to flush more aggressively, reducing the backlog to zero more quickly, but can make it less able to back off if log flushing would compete with other IO too much.</p> </dd> 
<dt><b>zfs_dedup_log_flush_entries_max</b>=<b>UINT_MAX</b>(uint)</dt> 
<dd>Flush at most this many entries each transaction. <p>Mostly used for debugging purposes.</p> </dd> 
<dt><b>zfs_dedup_log_flush_txgs</b>=<b>100</b>(uint)</dt> 
<dd>Target number of TXGs to process the whole dedup log. <p>Every TXG, OpenZFS will process the inverse of this number times the size of the DDT backlog. This will keep the backlog at a size roughly equal to the ingest rate times this value. This offers a balance between a more efficient DDT log, with better aggregation, and shorter import times, which increase as the size of the DDT log increases. Increasing this value will result in a more efficient DDT log, but longer import times.</p> </dd> 
<dt><b>zfs_dedup_log_cap</b>=<b>UINT_MAX</b>(uint)</dt> 
<dd>Soft cap for the size of the current dedup log. <p>If the log is larger than this size, we increase the aggressiveness of the flushing to try to bring it back down to the soft cap. Setting it will reduce import times, but will reduce the efficiency of the DDT log, increasing the expected number of IOs required to flush the same amount of data.</p> </dd> 
<dt><b>zfs_dedup_log_hard_cap</b>=<b>0</b>|1 (uint)</dt> 
<dd>Whether to treat the log cap as a firm cap or not. <p>When set to 0 (the default), the <b>zfs_dedup_log_cap</b> will increase the maximum number of log entries we flush in a given txg. This will bring the backlog size down towards the cap, but not at the expense of making TXG syncs take longer. If this is set to 1, the cap acts more like a hard cap than a soft cap; it will also increase the minimum number of log entries we flush per TXG. Enabling it will reduce worst-case import times, at the cost of increased TXG sync times.</p> </dd> 
<dt><b>zfs_dedup_log_flush_flow_rate_txgs</b>=<b>10</b>(uint)</dt> 
<dd>Number of transactions to use to compute the flow rate. <p>OpenZFS will estimate number of entries changed (ingest rate), number of entries flushed (flush rate) and time spent flushing (flush time rate) and combining these into an overall &quot;flow rate&quot;. It will use an exponential weighted moving average over some number of recent transactions to compute these rates. This sets the number of transactions to compute these averages over. Setting it higher can help to smooth out the flow rate in the face of spiky workloads, but will take longer for the flow rate to adjust to a sustained change in the ingress rate.</p> </dd> 
<dt><b>zfs_dedup_log_txg_max</b>=<b>8</b>(uint)</dt> 
<dd>Max transactions to before starting to flush dedup logs. <p>OpenZFS maintains two dedup logs, one receiving new changes, one flushing. If there is nothing to flush, it will accumulate changes for no more than this many transactions before switching the logs and starting to flush entries out.</p> </dd> 
<dt><b>zfs_dedup_log_mem_max</b>=<b>0</b>(u64)</dt> 
<dd>Max memory to use for dedup logs. <p>OpenZFS will spend no more than this much memory on maintaining the in-memory dedup log. Flushing will begin when around half this amount is being spent on logs. The default value of <b>0</b> will cause it to be set by <b>zfs_dedup_log_mem_max_percent</b> instead.</p> </dd> 
<dt><b>zfs_dedup_log_mem_max_percent</b>=<b>1</b>% (uint)</dt> 
<dd>Max memory to use for dedup logs, as a percentage of total memory. <p>If <b>zfs_dedup_log_mem_max</b> is not set, it will be initialized as a percentage of the total memory in the system.</p> </dd> 
<dt><b>zfs_delay_min_dirty_percent</b>=<b>60</b>% (uint)</dt> 
<dd>Start to delay each transaction once there is this amount of dirty data, expressed as a percentage of <b>zfs_dirty_data_max</b>. This value should be at least <b>zfs_vdev_async_write_active_max_dirty_percent</b>. See ZFS TRANSACTION DELAY.</dd> 
<dt><b>zfs_delay_scale</b>=<b>500000</b> (int)</dt> 
<dd>This controls how quickly the transaction delay approaches infinity. Larger values cause longer delays for a given amount of dirty data. <p>For the smoothest delay, this value should be about 1 billion divided by the maximum number of operations per second. This will smoothly handle between ten times and a tenth of this number. See ZFS TRANSACTION DELAY.</p> <p><b>zfs_delay_scale</b> × <b>zfs_dirty_data_max</b> <i>must</i> be smaller than <b>2^64</b>.</p> </dd> 
<dt><b>zfs_dio_write_verify_events_per_second</b>=<b>20</b>/s (uint)</dt> 
<dd>Rate limit Direct I/O write verify events to this many per second.</dd> 
<dt><b>zfs_disable_ivset_guid_check</b>=<b>0</b>|1 (int)</dt> 
<dd>Disables requirement for IVset GUIDs to be present and match when doing a raw receive of encrypted datasets. Intended for users whose pools were created with OpenZFS pre-release versions and now have compatibility issues.</dd> 
<dt><b>zfs_key_max_salt_uses</b>=<b>400000000</b> (4*10^8) (ulong)</dt> 
<dd>Maximum number of uses of a single salt value before generating a new one for encrypted datasets. The default value is also the maximum.</dd> 
<dt><b>zfs_object_mutex_size</b>=<b>64</b> (uint)</dt> 
<dd>Size of the znode hashtable used for holds. <p>Due to the need to hold locks on objects that may not exist yet, kernel mutexes are not created per-object and instead a hashtable is used where collisions will result in objects waiting when there is not actually contention on the same object.</p> </dd> 
<dt><b>zfs_slow_io_events_per_second</b>=<b>20</b>/s (int)</dt> 
<dd>Rate limit delay zevents (which report slow I/O operations) to this many per second.</dd> 
<dt><b>zfs_unflushed_max_mem_amt</b>=<b>1073741824</b>B (1 GiB) (u64)</dt> 
<dd>Upper-bound limit for unflushed metadata changes to be held by the log spacemap in memory, in bytes.</dd> 
<dt><b>zfs_unflushed_max_mem_ppm</b>=<b>1000</b>ppm (0.1%) (u64)</dt> 
<dd>Part of overall system memory that ZFS allows to be used for unflushed metadata changes by the log spacemap, in millionths.</dd> 
<dt><b>zfs_unflushed_log_block_max</b>=<b>131072</b> (128k) (u64)</dt> 
<dd>Describes the maximum number of log spacemap blocks allowed for each pool. The default value means that the space in all the log spacemaps can add up to no more than <b>131072</b> blocks (which means <i>16 GiB</i> of logical space before compression and ditto blocks, assuming that blocksize is <i>128 KiB</i>). <p>This tunable is important because it involves a trade-off between import time after an unclean export and the frequency of flushing metaslabs. The higher this number is, the more log blocks we allow when the pool is active which means that we flush metaslabs less often and thus decrease the number of I/O operations for spacemap updates per TXG. At the same time though, that means that in the event of an unclean export, there will be more log spacemap blocks for us to read, inducing overhead in the import time of the pool. The lower the number, the amount of flushing increases, destroying log blocks quicker as they become obsolete faster, which leaves less blocks to be read during import time after a crash.</p> <p>Each log spacemap block existing during pool import leads to approximately one extra logical I/O issued. This is the reason why this tunable is exposed in terms of blocks rather than space used.</p> </dd> 
<dt><b>zfs_unflushed_log_block_min</b>=<b>1000</b> (u64)</dt> 
<dd>If the number of metaslabs is small and our incoming rate is high, we could get into a situation that we are flushing all our metaslabs every TXG. Thus we always allow at least this many log blocks.</dd> 
<dt><b>zfs_unflushed_log_block_pct</b>=<b>400</b>% (u64)</dt> 
<dd>Tunable used to determine the number of blocks that can be used for the spacemap log, expressed as a percentage of the total number of unflushed metaslabs in the pool.</dd> 
<dt><b>zfs_unflushed_log_txg_max</b>=<b>1000</b> (u64)</dt> 
<dd>Tunable limiting maximum time in TXGs any metaslab may remain unflushed. It effectively limits maximum number of unflushed per-TXG spacemap logs that need to be read after unclean pool export.</dd> 
<dt><b>zfs_unlink_suspend_progress</b>=<b>0</b>|1 (uint)</dt> 
<dd>When enabled, files will not be asynchronously removed from the list of pending unlinks and the space they consume will be leaked. Once this option has been disabled and the dataset is remounted, the pending unlinks will be processed and the freed space returned to the pool. This option is used by the test suite.</dd> 
<dt><b>zfs_delete_blocks</b>=<b>20480</b> (ulong)</dt> 
<dd>This is the used to define a large file for the purposes of deletion. Files containing more than <b>zfs_delete_blocks</b> will be deleted asynchronously, while smaller files are deleted synchronously. Decreasing this value will reduce the time spent in an <a href="/docs/linux/man/2-unlink/">unlink</a>(2) system call, at the expense of a longer delay before the freed space is available. This only applies on Linux.</dd> 
<dt><b>zfs_dirty_data_max</b>= (int)</dt> 
<dd>Determines the dirty space limit in bytes. Once this limit is exceeded, new writes are halted until space frees up. This parameter takes precedence over <b>zfs_dirty_data_max_percent</b>. See ZFS TRANSACTION DELAY. <p>Defaults to <b>physical_ram/10</b>, capped at <b>zfs_dirty_data_max_max</b>.</p> </dd> 
<dt><b>zfs_dirty_data_max_max</b>= (int)</dt> 
<dd>Maximum allowable value of <b>zfs_dirty_data_max</b>, expressed in bytes. This limit is only enforced at module load time, and will be ignored if <b>zfs_dirty_data_max</b> is later changed. This parameter takes precedence over <b>zfs_dirty_data_max_max_percent</b>. See ZFS TRANSACTION DELAY. <p>Defaults to <b>min(physical_ram/4, 4GiB)</b>, or <b>min(physical_ram/4, 1GiB)</b> for 32-bit systems.</p> </dd> 
<dt><b>zfs_dirty_data_max_max_percent</b>=<b>25</b>% (uint)</dt> 
<dd>Maximum allowable value of <b>zfs_dirty_data_max</b>, expressed as a percentage of physical RAM. This limit is only enforced at module load time, and will be ignored if <b>zfs_dirty_data_max</b> is later changed. The parameter <b>zfs_dirty_data_max_max</b> takes precedence over this one. See ZFS TRANSACTION DELAY.</dd> 
<dt><b>zfs_dirty_data_max_percent</b>=<b>10</b>% (uint)</dt> 
<dd>Determines the dirty space limit, expressed as a percentage of all memory. Once this limit is exceeded, new writes are halted until space frees up. The parameter <b>zfs_dirty_data_max</b> takes precedence over this one. See ZFS TRANSACTION DELAY. <p>Subject to <b>zfs_dirty_data_max_max</b>.</p> </dd> 
<dt><b>zfs_dirty_data_sync_percent</b>=<b>20</b>% (uint)</dt> 
<dd>Start syncing out a transaction group if there's at least this much dirty data (as a percentage of <b>zfs_dirty_data_max</b>). This should be less than <b>zfs_vdev_async_write_active_min_dirty_percent</b>.</dd> 
<dt><b>zfs_wrlog_data_max</b>= (int)</dt> 
<dd>The upper limit of write-transaction ZIL log data size in bytes. Write operations are throttled when approaching the limit until log data is cleared out after transaction group sync. Because of some overhead, it should be set at least 2 times the size of <b>zfs_dirty_data_max</b> to prevent harming normal write throughput. It also should be smaller than the size of the slog device if slog is present. <p>Defaults to <b>zfs_dirty_data_max*2</b></p> </dd> 
<dt><b>zfs_fallocate_reserve_percent</b>=<b>110</b>% (uint)</dt> 
<dd>Since ZFS is a copy-on-write filesystem with snapshots, blocks cannot be preallocated for a file in order to guarantee that later writes will not run out of space. Instead, <a href="/docs/linux/man/2-fallocate/">fallocate</a>(2) space preallocation only checks that sufficient space is currently available in the pool or the user's project quota allocation, and then creates a sparse file of the requested size. The requested space is multiplied by <b>zfs_fallocate_reserve_percent</b> to allow additional space for indirect blocks and other internal metadata. Setting this to <b>0</b> disables support for <a href="/docs/linux/man/2-fallocate/">fallocate</a>(2) and causes it to return <b>EOPNOTSUPP</b>.</dd> 
<dt><b>zfs_fletcher_4_impl</b>=<b>fastest</b> (string)</dt> 
<dd>Select a fletcher 4 implementation. <p>Supported selectors are: <b>fastest</b>, <b>scalar</b>, <b>sse2</b>, <b>ssse3</b>, <b>avx2</b>, <b>avx512f</b>, <b>avx512bw</b>, and <b>aarch64_neon</b>. All except <b>fastest</b> and <b>scalar</b> require instruction set extensions to be available, and will only appear if ZFS detects that they are present at runtime. If multiple implementations of fletcher 4 are available, the <b>fastest</b> will be chosen using a micro benchmark. Selecting <b>scalar</b> results in the original CPU-based calculation being used. Selecting any option other than <b>fastest</b> or <b>scalar</b> results in vector instructions from the respective CPU instruction set being used.</p> </dd> 
<dt><b>zfs_bclone_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Enables access to the block cloning feature. If this setting is 0, then even if feature@block_cloning is enabled, using functions and system calls that attempt to clone blocks will act as though the feature is disabled.</dd> 
<dt><b>zfs_bclone_wait_dirty</b>=<b>1</b>|0 (int)</dt> 
<dd>When set to 1 the FICLONE and FICLONERANGE ioctls will wait for any dirty data to be written to disk before proceeding. This ensures that the clone operation reliably succeeds, even if a file is modified and then immediately cloned. Note that for small files this may be slower than simply copying the file. When set to 0 the clone operation will immediately fail if it encounters any dirty blocks. By default waiting is enabled.</dd> 
<dt><b>zfs_blake3_impl</b>=<b>fastest</b> (string)</dt> 
<dd>Select a BLAKE3 implementation. <p>Supported selectors are: <b>cycle</b>, <b>fastest</b>, <b>generic</b>, <b>sse2</b>, <b>sse41</b>, <b>avx2</b>, <b>avx512</b>. All except <b>cycle</b>, <b>fastest</b> and <b>generic</b> require instruction set extensions to be available, and will only appear if ZFS detects that they are present at runtime. If multiple implementations of BLAKE3 are available, the <b>fastest will be chosen using a micro benchmark. You can see the</b> benchmark results by reading this kstat file: /proc/spl/kstat/zfs/chksum_bench.</p> </dd> 
<dt><b>zfs_free_bpobj_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Enable/disable the processing of the free_bpobj object.</dd> 
<dt><b>zfs_async_block_max_blocks</b>=<b>UINT64_MAX</b> (unlimited) (u64)</dt> 
<dd>Maximum number of blocks freed in a single TXG.</dd> 
<dt><b>zfs_max_async_dedup_frees</b>=<b>250000</b> (u64)</dt> 
<dd>Maximum number of dedup, clone or gang blocks freed in a single TXG. These frees may require additional I/O, making them more expensive.</dd> 
<dt><b>zfs_async_free_zio_wait_interval</b>=<b>2000</b> (u64)</dt> 
<dd>After freeing this many dedup, clone or gang blocks wait for all pending I/Os to complete before continuing.</dd> 
<dt><b>zfs_vdev_async_read_max_active</b>=<b>3</b> (uint)</dt> 
<dd>Maximum asynchronous read I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_async_read_min_active</b>=<b>1</b> (uint)</dt> 
<dd>Minimum asynchronous read I/O operation active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_async_write_active_max_dirty_percent</b>=<b>60</b>% (uint)</dt> 
<dd>When the pool has more than this much dirty data, use <b>zfs_vdev_async_write_max_active</b> to limit active async writes. If the dirty data is between the minimum and maximum, the active I/O limit is linearly interpolated. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_async_write_active_min_dirty_percent</b>=<b>30</b>% (uint)</dt> 
<dd>When the pool has less than this much dirty data, use <b>zfs_vdev_async_write_min_active</b> to limit active async writes. If the dirty data is between the minimum and maximum, the active I/O limit is linearly interpolated. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_async_write_max_active</b>=<b>10</b> (uint)</dt> 
<dd>Maximum asynchronous write I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_async_write_min_active</b>=<b>2</b> (uint)</dt> 
<dd>Minimum asynchronous write I/O operations active to each device. See ZFS I/O SCHEDULER. <p>Lower values are associated with better latency on rotational media but poorer resilver performance. The default value of <b>2</b> was chosen as a compromise. A value of <b>3</b> has been shown to improve resilver performance further at a cost of further increasing latency.</p> </dd> 
<dt><b>zfs_vdev_initializing_max_active</b>=<b>1</b> (uint)</dt> 
<dd>Maximum initializing I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_initializing_min_active</b>=<b>1</b> (uint)</dt> 
<dd>Minimum initializing I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_max_active</b>=<b>1000</b> (uint)</dt> 
<dd>The maximum number of I/O operations active to each device. Ideally, this will be at least the sum of each queue's <b>max_active</b>. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_open_timeout_ms</b>=<b>1000</b> (uint)</dt> 
<dd>Timeout value to wait before determining a device is missing during import. This is helpful for transient missing paths due to links being briefly removed and recreated in response to udev events.</dd> 
<dt><b>zfs_vdev_rebuild_max_active</b>=<b>3</b> (uint)</dt> 
<dd>Maximum sequential resilver I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_rebuild_min_active</b>=<b>1</b> (uint)</dt> 
<dd>Minimum sequential resilver I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_removal_max_active</b>=<b>2</b> (uint)</dt> 
<dd>Maximum removal I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_removal_min_active</b>=<b>1</b> (uint)</dt> 
<dd>Minimum removal I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_scrub_max_active</b>=<b>2</b> (uint)</dt> 
<dd>Maximum scrub I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_scrub_min_active</b>=<b>1</b> (uint)</dt> 
<dd>Minimum scrub I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_sync_read_max_active</b>=<b>10</b> (uint)</dt> 
<dd>Maximum synchronous read I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_sync_read_min_active</b>=<b>10</b> (uint)</dt> 
<dd>Minimum synchronous read I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_sync_write_max_active</b>=<b>10</b> (uint)</dt> 
<dd>Maximum synchronous write I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_sync_write_min_active</b>=<b>10</b> (uint)</dt> 
<dd>Minimum synchronous write I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_trim_max_active</b>=<b>2</b> (uint)</dt> 
<dd>Maximum trim/discard I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_trim_min_active</b>=<b>1</b> (uint)</dt> 
<dd>Minimum trim/discard I/O operations active to each device. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_nia_delay</b>=<b>5</b> (uint)</dt> 
<dd>For non-interactive I/O (scrub, resilver, removal, initialize and rebuild), the number of concurrently-active I/O operations is limited to <b>zfs_*_min_active</b>, unless the vdev is &quot;idle&quot;. When there are no interactive I/O operations active (synchronous or otherwise), and <b>zfs_vdev_nia_delay</b> operations have completed since the last interactive operation, then the vdev is considered to be &quot;idle&quot;, and the number of concurrently-active non-interactive operations is increased to <b>zfs_*_max_active</b>. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_nia_credit</b>=<b>5</b> (uint)</dt> 
<dd>Some HDDs tend to prioritize sequential I/O so strongly, that concurrent random I/O latency reaches several seconds. On some HDDs this happens even if sequential I/O operations are submitted one at a time, and so setting <b>zfs_*_max_active</b>= <b>1</b> does not help. To prevent non-interactive I/O, like scrub, from monopolizing the device, no more than <b>zfs_vdev_nia_credit operations can be sent</b> while there are outstanding incomplete interactive operations. This enforced wait ensures the HDD services the interactive I/O within a reasonable amount of time. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_failfast_mask</b>=<b>1</b> (uint)</dt> 
<dd>Defines if the driver should retire on a given error type. The following options may be bitwise-ored together: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td><b></b></td> <td style="text-align: right;">Value</td> <td>Name</td> <td>Description</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">1</td> <td>Device</td> <td>No driver retries on device errors</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">2</td> <td>Transport</td> <td>No driver retries on transport errors.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">4</td> <td>Driver</td> <td>No driver retries on driver errors.</td> </tr> </table> </dd> 
<dt><b>zfs_vdev_disk_max_segs</b>=<b>0</b> (uint)</dt> 
<dd>Maximum number of segments to add to a BIO (min 4). If this is higher than the maximum allowed by the device queue or the kernel itself, it will be clamped. Setting it to zero will cause the kernel's ideal size to be used. This parameter only applies on Linux.</dd> 
<dt><b>zfs_expire_snapshot</b>=<b>300</b>s (int)</dt> 
<dd>Time before expiring .zfs/snapshot.</dd> 
<dt><b>zfs_admin_snapshot</b>=<b>0</b>|1 (int)</dt> 
<dd>Allow the creation, removal, or renaming of entries in the <b>.zfs/snapshot</b> directory to cause the creation, destruction, or renaming of snapshots. When enabled, this functionality works both locally and over NFS exports which have the <i>no_root_squash</i> option set.</dd> 
<dt><b>zfs_snapshot_no_setuid</b>=<b>0</b>|1 (int)</dt> 
<dd>Whether to disable <i>setuid/setgid</i> support for snapshot mounts triggered by access to the <b>.zfs/snapshot</b> directory by setting the <i>nosuid</i> mount option.</dd> 
<dt><b>zfs_flags</b>=<b>0</b> (int)</dt> 
<dd>Set additional debugging flags. The following flags may be bitwise-ored together: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td><b></b></td> <td style="text-align: right;">Value</td> <td>Name</td> <td>Description</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">1</td> <td>ZFS_DEBUG_DPRINTF</td> <td>Enable dprintf entries in the debug log.</td> </tr> <tr> <td><b>*</b></td> <td style="text-align: right;">2</td> <td>ZFS_DEBUG_DBUF_VERIFY</td> <td>Enable extra dbuf verifications.</td> </tr> <tr> <td><b>*</b></td> <td style="text-align: right;">4</td> <td>ZFS_DEBUG_DNODE_VERIFY</td> <td>Enable extra dnode verifications.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">8</td> <td>ZFS_DEBUG_SNAPNAMES</td> <td>Enable snapshot name verification.</td> </tr> <tr> <td><b>*</b></td> <td style="text-align: right;">16</td> <td>ZFS_DEBUG_MODIFY</td> <td>Check for illegally modified ARC buffers.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">64</td> <td>ZFS_DEBUG_ZIO_FREE</td> <td>Enable verification of block frees.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">128</td> <td>ZFS_DEBUG_HISTOGRAM_VERIFY</td> <td>Enable extra spacemap histogram verifications.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">256</td> <td>ZFS_DEBUG_METASLAB_VERIFY</td> <td>Verify space accounting on disk matches in-memory <b>range_trees</b>.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">512</td> <td>ZFS_DEBUG_SET_ERROR</td> <td>Enable <b>SET_ERROR</b> and dprintf entries in the debug log.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">1024</td> <td>ZFS_DEBUG_INDIRECT_REMAP</td> <td>Verify split blocks created by device removal.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">2048</td> <td>ZFS_DEBUG_TRIM</td> <td>Verify TRIM ranges are always within the allocatable range tree.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">4096</td> <td>ZFS_DEBUG_LOG_SPACEMAP</td> <td>Verify that the log summary is consistent with the spacemap log</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;"></td> <td></td> <td> and enable <b>zfs_dbgmsgs</b> for metaslab loading and flushing.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">8192</td> <td>ZFS_DEBUG_METASLAB_ALLOC</td> <td>Enable debugging messages when allocations fail.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">16384</td> <td>ZFS_DEBUG_BRT</td> <td>Enable BRT-related debugging messages.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">32768</td> <td>ZFS_DEBUG_RAIDZ_RECONSTRUCT</td> <td>Enabled debugging messages for raidz reconstruction.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">65536</td> <td>ZFS_DEBUG_DDT</td> <td>Enable DDT-related debugging messages.</td> </tr> </table> <b> *</b> Requires debug build.</dd> 
<dt><b>zfs_btree_verify_intensity</b>=<b>0</b> (uint)</dt> 
<dd>Enables btree verification. The following settings are cumulative: <table style="border-style: solid;"> <tr> <td><b></b></td> <td style="text-align: right;">Value</td> <td>Description</td> </tr> <tr> </tr> <tr> <td><b></b></td> <td style="text-align: right;">1</td> <td>Verify height.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">2</td> <td>Verify pointers from children to parent.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">3</td> <td>Verify element counts.</td> </tr> <tr> <td><b></b></td> <td style="text-align: right;">4</td> <td>Verify element order. (expensive)</td> </tr> <tr> <td><b>*</b></td> <td style="text-align: right;">5</td> <td>Verify unused memory is poisoned. (expensive)</td> </tr> </table> <b> *</b> Requires debug build.</dd> 
<dt><b>zfs_free_leak_on_eio</b>=<b>0</b>|1 (int)</dt> 
<dd>If destroy encounters an <b>EIO</b> while reading metadata (e.g. indirect blocks), space referenced by the missing metadata can not be freed. Normally this causes the background destroy to become &quot;stalled&quot;, as it is unable to make forward progress. While in this stalled state, all remaining space to free from the error-encountering filesystem is &quot;temporarily leaked&quot;. Set this flag to cause it to ignore the <b>EIO</b>, permanently leak the space from indirect blocks that can not be read, and continue to free everything else that it can. <p>The default &quot;stalling&quot; behavior is useful if the storage partially fails (i.e. some but not all I/O operations fail), and then later recovers. In this case, we will be able to continue pool operations while it is partially failed, and when it recovers, we can continue to free the space, with no leaks. Note, however, that this case is actually fairly rare.</p> <p>Typically pools either</p> <ol> <li>fail completely (but perhaps temporarily, e.g. due to a top-level vdev going offline), or</li> <li>have localized, permanent errors (e.g. disk returns the wrong data due to bit flip or firmware bug).</li> </ol> In the former case, this setting does not matter because the pool will be suspended and the sync thread will not be able to make forward progress regardless. In the latter, because the error is permanent, the best we can do is leak the minimum amount of space, which is what setting this flag will do. It is therefore reasonable for this flag to normally be set, but we chose the more conservative approach of not setting it, so that there is no possibility of leaking space in the &quot;partial temporary&quot; failure case.</dd> 
<dt><b>zfs_free_min_time_ms</b>=<b>500</b>ms (1s) (uint)</dt> 
<dd>During a <code>zfs</code> <code>destroy</code> operation using the <b>async_destroy</b> feature, a minimum of this much time will be spent working on freeing blocks per TXG.</dd> 
<dt><b>zfs_obsolete_min_time_ms</b>=<b>500</b>ms (uint)</dt> 
<dd>Similar to <b>zfs_free_min_time_ms</b>, but for cleanup of old indirection records for removed vdevs.</dd> 
<dt><b>zfs_immediate_write_sz</b>=<b>32768</b>B (32 KiB) (s64)</dt> 
<dd>Largest write size to store the data directly into the ZIL if <b>logbias</b>=<b>latency</b>. Larger writes may be written indirectly similar to <b>logbias</b>=<b>throughput</b>. In presence of SLOG this parameter is ignored, as if it was set to infinity, storing all written data into ZIL to not depend on regular vdev latency.</dd> 
<dt><b>zil_special_is_slog</b>=<b>1</b>|0 (int)</dt> 
<dd>When enabled, and written blocks go to normal vdevs, treat present special vdevs as SLOGs. Blocks that go to the special vdevs are still written indirectly, as with <b>logbias</b>=<b>throughput</b>. This parameter is ignored if an SLOG is present.</dd> 
<dt><b>zfs_import_defer_txgs</b>=<b>5</b> (uint)</dt> 
<dd>Number of transaction groups to wait after pool import before starting background work such as asynchronous block freeing (from snapshots, clones, and deduplication) and scrub or resilver operations. This allows the pool import and filesystem mounting to complete more quickly without interference from background activities. The default value of 5 transaction groups typically provides sufficient time for import and mount operations to complete on most systems.</dd> 
<dt><b>zfs_initialize_value</b>=<b>16045690984833335022</b> (0xDEADBEEFDEADBEEE) (u64)</dt> 
<dd>Pattern written to vdev free space by zpool-initialize(8).</dd> 
<dt><b>zfs_initialize_chunk_size</b>=<b>1048576</b>B (1 MiB) (u64)</dt> 
<dd>Size of writes used by zpool-initialize(8). This option is used by the test suite.</dd> 
<dt><b>zfs_livelist_max_entries</b>=<b>500000</b> (5*10^5) (u64)</dt> 
<dd>The threshold size (in block pointers) at which we create a new sub-livelist. Larger sublists are more costly from a memory perspective but the fewer sublists there are, the lower the cost of insertion.</dd> 
<dt><b>zfs_livelist_min_percent_shared</b>=<b>75</b>% (int)</dt> 
<dd>If the amount of shared space between a snapshot and its clone drops below this threshold, the clone turns off the livelist and reverts to the old deletion method. This is in place because livelists no long give us a benefit once a clone has been overwritten enough.</dd> 
<dt><b>zfs_livelist_condense_new_alloc</b>=<b>0</b> (int)</dt> 
<dd>Incremented each time an extra ALLOC blkptr is added to a livelist entry while it is being condensed. This option is used by the test suite to track race conditions.</dd> 
<dt><b>zfs_livelist_condense_sync_cancel</b>=<b>0</b> (int)</dt> 
<dd>Incremented each time livelist condensing is canceled while in <code>spa_livelist_condense_sync</code>(). This option is used by the test suite to track race conditions.</dd> 
<dt><b>zfs_livelist_condense_sync_pause</b>=<b>0</b>|1 (int)</dt> 
<dd>When set, the livelist condense process pauses indefinitely before executing the synctask — <code>spa_livelist_condense_sync</code>(). This option is used by the test suite to trigger race conditions.</dd> 
<dt><b>zfs_livelist_condense_zthr_cancel</b>=<b>0</b> (int)</dt> 
<dd>Incremented each time livelist condensing is canceled while in <code>spa_livelist_condense_cb</code>(). This option is used by the test suite to track race conditions.</dd> 
<dt><b>zfs_livelist_condense_zthr_pause</b>=<b>0</b>|1 (int)</dt> 
<dd>When set, the livelist condense process pauses indefinitely before executing the open context condensing work in <code>spa_livelist_condense_cb</code>(). This option is used by the test suite to trigger race conditions.</dd> 
<dt><b>zfs_lua_max_instrlimit</b>=<b>100000000</b> (10^8) (u64)</dt> 
<dd>The maximum execution time limit that can be set for a ZFS channel program, specified as a number of Lua instructions.</dd> 
<dt><b>zfs_lua_max_memlimit</b>=<b>104857600</b> (100 MiB) (u64)</dt> 
<dd>The maximum memory limit that can be set for a ZFS channel program, specified in bytes.</dd> 
<dt><b>zfs_max_dataset_nesting</b>=<b>50</b> (int)</dt> 
<dd>The maximum depth of nested datasets. This value can be tuned temporarily to fix existing datasets that exceed the predefined limit.</dd> 
<dt><b>zfs_max_log_walking</b>=<b>5</b> (u64)</dt> 
<dd>The number of past TXGs that the flushing algorithm of the log spacemap feature uses to estimate incoming log blocks.</dd> 
<dt><b>zfs_max_logsm_summary_length</b>=<b>10</b> (u64)</dt> 
<dd>Maximum number of rows allowed in the summary of the spacemap log.</dd> 
<dt><b>zfs_max_recordsize</b>=<b>16777216</b> (16 MiB) (uint)</dt> 
<dd>We currently support block sizes from <i>512</i> (512 B) to <i>16777216</i> (16 MiB). The benefits of larger blocks, and thus larger I/O, need to be weighed against the cost of COWing a giant block to modify one byte. Additionally, very large blocks can have an impact on I/O latency, and also potentially on the memory allocator. Therefore, we formerly forbade creating blocks larger than 1M. Larger blocks could be created by changing it, and pools with larger blocks can always be imported and used, regardless of this setting. <p>Note that it is still limited by default to <var>1 MiB</var> on x86_32, because Linux's 3/1 memory split doesn't leave much room for 16M chunks.</p> </dd> 
<dt><b>zfs_allow_redacted_dataset_mount</b>=<b>0</b>|1 (int)</dt> 
<dd>Allow datasets received with redacted send/receive to be mounted. Normally disabled because these datasets may be missing key data.</dd> 
<dt><b>zfs_min_metaslabs_to_flush</b>=<b>1</b> (u64)</dt> 
<dd>Minimum number of metaslabs to flush per dirty TXG.</dd> 
<dt><b>zfs_metaslab_fragmentation_threshold</b>=<b>77</b>% (uint)</dt> 
<dd>Allow metaslabs to keep their active state as long as their fragmentation percentage is no more than this value. An active metaslab that exceeds this threshold will no longer keep its active status allowing better metaslabs to be selected.</dd> 
<dt><b>zfs_mg_fragmentation_threshold</b>=<b>95</b>% (uint)</dt> 
<dd>Metaslab groups are considered eligible for allocations if their fragmentation metric (measured as a percentage) is less than or equal to this value. If a metaslab group exceeds this threshold then it will be skipped unless all metaslab groups within the metaslab class have also crossed this threshold.</dd> 
<dt><b>zfs_mg_noalloc_threshold</b>=<b>0</b>% (uint)</dt> 
<dd>Defines a threshold at which metaslab groups should be eligible for allocations. The value is expressed as a percentage of free space beyond which a metaslab group is always eligible for allocations. If a metaslab group's free space is less than or equal to the threshold, the allocator will avoid allocating to that group unless all groups in the pool have reached the threshold. Once all groups have reached the threshold, all groups are allowed to accept allocations. The default value of <b>0</b> disables the feature and causes all metaslab groups to be eligible for allocations. <p>This parameter allows one to deal with pools having heavily imbalanced vdevs such as would be the case when a new vdev has been added. Setting the threshold to a non-zero percentage will stop allocations from being made to vdevs that aren't filled to the specified percentage and allow lesser filled vdevs to acquire more allocations than they otherwise would under the old <b>zfs_mg_alloc_failures</b> facility.</p> </dd> 
<dt><b>zfs_ddt_data_is_special</b>=<b>1</b>|0 (int)</dt> 
<dd>If enabled, ZFS will place DDT data into the special allocation class.</dd> 
<dt><b>zfs_user_indirect_is_special</b>=<b>1</b>|0 (int)</dt> 
<dd>If enabled, ZFS will place user data indirect blocks into the special allocation class.</dd> 
<dt><b>zfs_multihost_history</b>=<b>0</b> (uint)</dt> 
<dd>Historical statistics for this many latest multihost updates will be available in /proc/spl/kstat/zfs/⟨<var>pool</var>⟩/multihost.</dd> 
<dt><b>zfs_multihost_interval</b>=<b>1000</b>ms (1 s) (u64)</dt> 
<dd>Used to control the frequency of multihost writes which are performed when the <b>multihost</b> pool property is on. This is one of the factors used to determine the length of the activity check during import. <p>The multihost write period is <b>zfs_multihost_interval</b> / <b>leaf-vdevs</b>. On average a multihost write will be issued for each leaf vdev every <b>zfs_multihost_interval</b> milliseconds. In practice, the observed period can vary with the I/O load and this observed value is the delay which is stored in the uberblock.</p> </dd> 
<dt><b>zfs_multihost_import_intervals</b>=<b>20</b> (uint)</dt> 
<dd>Used to control the duration of the activity test on import. Smaller values of <b>zfs_multihost_import_intervals</b> will reduce the import time but increase the risk of failing to detect an active pool. The total activity check time is never allowed to drop below one second. <p>On import the activity check waits a minimum amount of time determined by <b>zfs_multihost_interval</b> × <b>zfs_multihost_import_intervals</b>, or the same product computed on the host which last had the pool imported, whichever is greater. The activity check time may be further extended if the value of MMP delay found in the best uberblock indicates actual multihost updates happened at longer intervals than <b>zfs_multihost_interval</b>. A minimum of <i>100 ms</i> is enforced.</p> <p><b>0</b> is equivalent to <b>1</b>.</p> </dd> 
<dt><b>zfs_multihost_fail_intervals</b>=<b>10</b> (uint)</dt> 
<dd>Controls the behavior of the pool when multihost write failures or delays are detected. <p>When <b>0</b>, multihost write failures or delays are ignored. The failures will still be reported to the ZED which depending on its configuration may take action such as suspending the pool or offlining a device.</p> <p>Otherwise, the pool will be suspended if <b>zfs_multihost_fail_intervals</b> × <b>zfs_multihost_interval</b> milliseconds pass without a successful MMP write. This guarantees the activity test will see MMP writes if the pool is imported. <b>1</b> is equivalent to <b>2</b>; this is necessary to prevent the pool from being suspended due to normal, small I/O latency variations.</p> </dd> 
<dt><b>zfs_no_scrub_io</b>=<b>0</b>|1 (int)</dt> 
<dd>Set to disable scrub I/O. This results in scrubs not actually scrubbing data and simply doing a metadata crawl of the pool instead.</dd> 
<dt><b>zfs_no_scrub_prefetch</b>=<b>0</b>|1 (int)</dt> 
<dd>Set to disable block prefetching for scrubs.</dd> 
<dt><b>zfs_nocacheflush</b>=<b>0</b>|1 (int)</dt> 
<dd>Disable cache flush operations on disks when writing. Setting this will cause pool corruption on power loss if a volatile out-of-order write cache is enabled.</dd> 
<dt><b>zfs_nopwrite_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Allow no-operation writes. The occurrence of nopwrites will further depend on other pool properties (i.a. the checksumming and compression algorithms).</dd> 
<dt><b>zfs_dmu_offset_next_sync</b>=<b>1</b>|0 (int)</dt> 
<dd>Enable forcing TXG sync to find holes. When enabled forces ZFS to sync data when <b>SEEK_HOLE</b> or <b>SEEK_DATA</b> flags are used allowing holes in a file to be accurately reported. When disabled holes will not be reported in recently dirtied files.</dd> 
<dt><b>zfs_pd_bytes_max</b>=<b>52428800</b>B (50 MiB) (int)</dt> 
<dd>The number of bytes which should be prefetched during a pool traversal, like <code>zfs</code> <code>send</code> or other data crawling operations.</dd> 
<dt><b>zfs_traverse_indirect_prefetch_limit</b>=<b>32</b> (uint)</dt> 
<dd>The number of blocks pointed by indirect (non-L0) block which should be prefetched during a pool traversal, like <code>zfs</code> <code>send</code> or other data crawling operations.</dd> 
<dt><b>zfs_per_txg_dirty_frees_percent</b>=<b>30</b>% (u64)</dt> 
<dd>Control percentage of dirtied indirect blocks from frees allowed into one TXG. After this threshold is crossed, additional frees will wait until the next TXG. <b>0</b> disables this throttle.</dd> 
<dt><b>zfs_prefetch_disable</b>=<b>0</b>|1 (int)</dt> 
<dd>Disable predictive prefetch. Note that it leaves &quot;prescient&quot; prefetch (for, e.g., <code>zfs</code> <code>send</code>) intact. Unlike predictive prefetch, prescient prefetch never issues I/O that ends up not being needed, so it can't hurt performance.</dd> 
<dt><b>zfs_qat_checksum_disable</b>=<b>0</b>|1 (int)</dt> 
<dd>Disable QAT hardware acceleration for SHA256 checksums. May be unset after the ZFS modules have been loaded to initialize the QAT hardware as long as support is compiled in and the QAT driver is present.</dd> 
<dt><b>zfs_qat_compress_disable</b>=<b>0</b>|1 (int)</dt> 
<dd>Disable QAT hardware acceleration for gzip compression. May be unset after the ZFS modules have been loaded to initialize the QAT hardware as long as support is compiled in and the QAT driver is present.</dd> 
<dt><b>zfs_qat_encrypt_disable</b>=<b>0</b>|1 (int)</dt> 
<dd>Disable QAT hardware acceleration for AES-GCM encryption. May be unset after the ZFS modules have been loaded to initialize the QAT hardware as long as support is compiled in and the QAT driver is present.</dd> 
<dt><b>zfs_vnops_read_chunk_size</b>=<b>33554432</b>B (32 MiB) (u64)</dt> 
<dd>Bytes to read per chunk.</dd> 
<dt><b>zfs_read_history</b>=<b>0</b> (uint)</dt> 
<dd>Historical statistics for this many latest reads will be available in /proc/spl/kstat/zfs/⟨<var>pool</var>⟩/reads.</dd> 
<dt><b>zfs_read_history_hits</b>=<b>0</b>|1 (int)</dt> 
<dd>Include cache hits in read history</dd> 
<dt><b>zfs_rebuild_max_segment</b>=<b>1048576</b>B (1 MiB) (u64)</dt> 
<dd>Maximum read segment size to issue when sequentially resilvering a top-level vdev.</dd> 
<dt><b>zfs_rebuild_scrub_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Automatically start a pool scrub when the last active sequential resilver completes in order to verify the checksums of all blocks which have been resilvered. This is enabled by default and strongly recommended.</dd> 
<dt><b>zfs_rebuild_vdev_limit</b>=<b>67108864</b>B (64 MiB) (u64)</dt> 
<dd>Maximum amount of I/O that can be concurrently issued for a sequential resilver per leaf device, given in bytes.</dd> 
<dt><b>zfs_reconstruct_indirect_combinations_max</b>=<b>4096</b> (int)</dt> 
<dd>If an indirect split block contains more than this many possible unique combinations when being reconstructed, consider it too computationally expensive to check them all. Instead, try at most this many randomly selected combinations each time the block is accessed. This allows all segment copies to participate fairly in the reconstruction when all combinations cannot be checked and prevents repeated use of one bad copy.</dd> 
<dt><b>zfs_recover</b>=<b>0</b>|1 (int)</dt> 
<dd>Set to attempt to recover from fatal errors. This should only be used as a last resort, as it typically results in leaked space, or worse.</dd> 
<dt><b>zfs_removal_ignore_errors</b>=<b>0</b>|1 (int)</dt> 
<dd>Ignore hard I/O errors during device removal. When set, if a device encounters a hard I/O error during the removal process the removal will not be canceled. This can result in a normally recoverable block becoming permanently damaged and is hence not recommended. This should only be used as a last resort when the pool cannot be returned to a healthy state prior to removing the device.</dd> 
<dt><b>zfs_removal_suspend_progress</b>=<b>0</b>|1 (uint)</dt> 
<dd>This is used by the test suite so that it can ensure that certain actions happen while in the middle of a removal.</dd> 
<dt><b>zfs_remove_max_segment</b>=<b>16777216</b>B (16 MiB) (uint)</dt> 
<dd>The largest contiguous segment that we will attempt to allocate when removing a device. If there is a performance problem with attempting to allocate large blocks, consider decreasing this. The default value is also the maximum.</dd> 
<dt><b>zfs_resilver_disable_defer</b>=<b>0</b>|1 (int)</dt> 
<dd>Ignore the <b>resilver_defer</b> feature, causing an operation that would start a resilver to immediately restart the one in progress.</dd> 
<dt><b>zfs_resilver_defer_percent</b>=<b>10</b>% (uint)</dt> 
<dd>If the ongoing resilver progress is below this threshold, a new resilver will restart from scratch instead of being deferred after the current one finishes, even if the <b>resilver_defer</b> feature is enabled.</dd> 
<dt><b>zfs_resilver_min_time_ms</b>=<b>1500</b>ms (uint)</dt> 
<dd>Resilvers are processed by the sync thread. While resilvering, it will spend at least this much time working on a resilver between TXG flushes.</dd> 
<dt><b>zfs_scan_ignore_errors</b>=<b>0</b>|1 (int)</dt> 
<dd>If set, remove the DTL (dirty time list) upon completion of a pool scan (scrub), even if there were unrepairable errors. Intended to be used during pool repair or recovery to stop resilvering when the pool is next imported.</dd> 
<dt><b>zfs_scrub_after_expand</b>=<b>1</b>|0 (int)</dt> 
<dd>Automatically start a pool scrub after a RAIDZ expansion completes in order to verify the checksums of all blocks which have been copied during the expansion. This is enabled by default and strongly recommended.</dd> 
<dt><b>zfs_scrub_min_time_ms</b>=<b>750</b>ms (uint)</dt> 
<dd>Scrubs are processed by the sync thread. While scrubbing, it will spend at least this much time working on a scrub between TXG flushes.</dd> 
<dt><b>zfs_scrub_error_blocks_per_txg</b>=<b>4096</b> (uint)</dt> 
<dd>Error blocks to be scrubbed in one txg.</dd> 
<dt><b>zfs_scan_checkpoint_intval</b>=<b>7200</b>s (2 hour) (uint)</dt> 
<dd>To preserve progress across reboots, the sequential scan algorithm periodically needs to stop metadata scanning and issue all the verification I/O to disk. The frequency of this flushing is determined by this tunable.</dd> 
<dt><b>zfs_scan_fill_weight</b>=<b>3</b> (uint)</dt> 
<dd>This tunable affects how scrub and resilver I/O segments are ordered. A higher number indicates that we care more about how filled in a segment is, while a lower number indicates we care more about the size of the extent without considering the gaps within a segment. This value is only tunable upon module insertion. Changing the value afterwards will have no effect on scrub or resilver performance.</dd> 
<dt><b>zfs_scan_issue_strategy</b>=<b>0</b> (uint)</dt> 
<dd>Determines the order that data will be verified while scrubbing or resilvering: <dl> 
<dt><b>1</b></dt> 
<dd>Data will be verified as sequentially as possible, given the amount of memory reserved for scrubbing (see <b>zfs_scan_mem_lim_fact</b>). This may improve scrub performance if the pool's data is very fragmented.</dd> 
<dt><b>2</b></dt> 
<dd>The largest mostly-contiguous chunk of found data will be verified first. By deferring scrubbing of small segments, we may later find adjacent data to coalesce and increase the segment size.</dd> 
<dt><b>0</b></dt> 
<dd>Use strategy <b>1</b> during normal verification and strategy <b>2</b> while taking a checkpoint.</dd> </dl> </dd> 
<dt><b>zfs_scan_legacy</b>=<b>0</b>|1 (int)</dt> 
<dd>If unset, indicates that scrubs and resilvers will gather metadata in memory before issuing sequential I/O. Otherwise indicates that the legacy algorithm will be used, where I/O is initiated as soon as it is discovered. Unsetting will not affect scrubs or resilvers that are already in progress.</dd> 
<dt><b>zfs_scan_max_ext_gap</b>=<b>2097152</b>B (2 MiB) (int)</dt> 
<dd>Sets the largest gap in bytes between scrub/resilver I/O operations that will still be considered sequential for sorting purposes. Changing this value will not affect scrubs or resilvers that are already in progress.</dd> 
<dt><b>zfs_scan_mem_lim_fact</b>=<b>20</b>^-1 (uint)</dt> 
<dd>Maximum fraction of RAM used for I/O sorting by sequential scan algorithm. This tunable determines the hard limit for I/O sorting memory usage. When the hard limit is reached we stop scanning metadata and start issuing data verification I/O. This is done until we get below the soft limit.</dd> 
<dt><b>zfs_scan_mem_lim_soft_fact</b>=<b>20</b>^-1 (uint)</dt> 
<dd>The fraction of the hard limit used to determined the soft limit for I/O sorting by the sequential scan algorithm. When we cross this limit from below no action is taken. When we cross this limit from above it is because we are issuing verification I/O. In this case (unless the metadata scan is done) we stop issuing verification I/O and start scanning metadata again until we get to the hard limit.</dd> 
<dt><b>zfs_scan_report_txgs</b>=<b>0</b>|1 (uint)</dt> 
<dd>When reporting resilver throughput and estimated completion time use the performance observed over roughly the last <b>zfs_scan_report_txgs</b> TXGs. When set to zero performance is calculated over the time between checkpoints.</dd> 
<dt><b>zfs_scan_strict_mem_lim</b>=<b>0</b>|1 (int)</dt> 
<dd>Enforce tight memory limits on pool scans when a sequential scan is in progress. When disabled, the memory limit may be exceeded by fast disks.</dd> 
<dt><b>zfs_scan_suspend_progress</b>=<b>0</b>|1 (int)</dt> 
<dd>Freezes a scrub/resilver in progress without actually pausing it. Intended for testing/debugging.</dd> 
<dt><b>zfs_scan_vdev_limit</b>=<b>16777216</b>B (16 MiB) (int)</dt> 
<dd>Maximum amount of data that can be concurrently issued at once for scrubs and resilvers per leaf device, given in bytes.</dd> 
<dt><b>zfs_send_corrupt_data</b>=<b>0</b>|1 (int)</dt> 
<dd>Allow sending of corrupt data (ignore read/checksum errors when sending).</dd> 
<dt><b>zfs_send_unmodified_spill_blocks</b>=<b>1</b>|0 (int)</dt> 
<dd>Include unmodified spill blocks in the send stream. Under certain circumstances, previous versions of ZFS could incorrectly remove the spill block from an existing object. Including unmodified copies of the spill blocks creates a backwards-compatible stream which will recreate a spill block if it was incorrectly removed.</dd> 
<dt><b>zfs_send_no_prefetch_queue_ff</b>=<b>20</b>^-1 (uint)</dt> 
<dd>The fill fraction of the <code>zfs</code> <code>send</code> internal queues. The fill fraction controls the timing with which internal threads are woken up.</dd> 
<dt><b>zfs_send_no_prefetch_queue_length</b>=<b>1048576</b>B (1 MiB) (uint)</dt> 
<dd>The maximum number of bytes allowed in <code>zfs</code> <code>send</code>'s internal queues.</dd> 
<dt><b>zfs_send_queue_ff</b>=<b>20</b>^-1 (uint)</dt> 
<dd>The fill fraction of the <code>zfs</code> <code>send</code> prefetch queue. The fill fraction controls the timing with which internal threads are woken up.</dd> 
<dt><b>zfs_send_queue_length</b>=<b>16777216</b>B (16 MiB) (uint)</dt> 
<dd>The maximum number of bytes allowed that will be prefetched by <code>zfs</code> <code>send</code>. This value must be at least twice the maximum block size in use.</dd> 
<dt><b>zfs_recv_queue_ff</b>=<b>20</b>^-1 (uint)</dt> 
<dd>The fill fraction of the <code>zfs</code> <code>receive</code> queue. The fill fraction controls the timing with which internal threads are woken up.</dd> 
<dt><b>zfs_recv_queue_length</b>=<b>16777216</b>B (16 MiB) (uint)</dt> 
<dd>The maximum number of bytes allowed in the <code>zfs</code> <code>receive</code> queue. This value must be at least twice the maximum block size in use.</dd> 
<dt><b>zfs_recv_write_batch_size</b>=<b>1048576</b>B (1 MiB) (uint)</dt> 
<dd>The maximum amount of data, in bytes, that <code>zfs</code> <code>receive</code> will write in one DMU transaction. This is the uncompressed size, even when receiving a compressed send stream. This setting will not reduce the write size below a single block. Capped at a maximum of <b>32 MiB</b>.</dd> 
<dt><b>zfs_recv_best_effort_corrective</b>=<b>0</b> (int)</dt> 
<dd>When this variable is set to non-zero a corrective receive: <ol> <li>Does not enforce the restriction of source &amp; destination snapshot GUIDs matching.</li> <li>If there is an error during healing, the healing receive is not terminated instead it moves on to the next record.</li> </ol> </dd> 
<dt><b>zfs_override_estimate_recordsize</b>=<b>0</b>|1 (uint)</dt> 
<dd>Setting this variable overrides the default logic for estimating block sizes when doing a <code>zfs</code> <code>send</code>. The default heuristic is that the average block size will be the current recordsize. Override this value if most data in your dataset is not of that size and you require accurate zfs send size estimates.</dd> 
<dt><b>zfs_sync_pass_deferred_free</b>=<b>2</b> (uint)</dt> 
<dd>Flushing of data to disk is done in passes. Defer frees starting in this pass.</dd> 
<dt><b>zfs_spa_discard_memory_limit</b>=<b>16777216</b>B (16 MiB) (int)</dt> 
<dd>Maximum memory used for prefetching a checkpoint's space map on each vdev while discarding the checkpoint.</dd> 
<dt><b>zfs_spa_note_txg_time</b>=<b>600</b> (uint)</dt> 
<dd>This parameter defines, in seconds, how often the TXG time database will record a new TXG if it has changed. After the specified time interval has passed, and if the TXG number has changed, the new value is recorded in the database. These timestamps can later be used for more granular operations, such as scrubbing.</dd> 
<dt><b>zfs_spa_flush_txg_time</b>=<b>600</b> (uint)</dt> 
<dd>This parameter defines, in seconds, how often the ZFS will flush the TXG time database to disk. It ensures that the data is actually written to persistent storage, which helps preserve the database in case of unexpected shutdown. The database is also automatically flushed during the export sequence.</dd> 
<dt><b>zfs_special_class_metadata_reserve_pct</b>=<b>25</b>% (uint)</dt> 
<dd>Only allow small data blocks to be allocated on the special and dedup vdev types when the available free space percentage on these vdevs exceeds this value. This ensures reserved space is available for pool metadata as the special vdevs approach capacity.</dd> 
<dt><b>zfs_sync_pass_dont_compress</b>=<b>8</b> (uint)</dt> 
<dd>Starting in this sync pass, disable compression (including of metadata). With the default setting, in practice, we don't have this many sync passes, so this has no effect. <p>The original intent was that disabling compression would help the sync passes to converge. However, in practice, disabling compression increases the average number of sync passes; because when we turn compression off, many blocks' size will change, and thus we have to re-allocate (not overwrite) them. It also increases the number of <i>128 KiB</i> allocations (e.g. for indirect blocks and spacemaps) because these will not be compressed. The <i>128 KiB</i> allocations are especially detrimental to performance on highly fragmented systems, which may have very few free segments of this size, and may need to load new metaslabs to satisfy these allocations.</p> </dd> 
<dt><b>zfs_sync_pass_rewrite</b>=<b>2</b> (uint)</dt> 
<dd>Rewrite new block pointers starting in this pass.</dd> 
<dt><b>zfs_trim_extent_bytes_max</b>=<b>134217728</b>B (128 MiB) (uint)</dt> 
<dd>Maximum size of TRIM command. Larger ranges will be split into chunks no larger than this value before issuing.</dd> 
<dt><b>zfs_trim_extent_bytes_min</b>=<b>32768</b>B (32 KiB) (uint)</dt> 
<dd>Minimum size of TRIM commands. TRIM ranges smaller than this will be skipped, unless they're part of a larger range which was chunked. This is done because it's common for these small TRIMs to negatively impact overall performance.</dd> 
<dt><b>zfs_trim_metaslab_skip</b>=<b>0</b>|1 (uint)</dt> 
<dd>Skip uninitialized metaslabs during the TRIM process. This option is useful for pools constructed from large thinly-provisioned devices where TRIM operations are slow. As a pool ages, an increasing fraction of the pool's metaslabs will be initialized, progressively degrading the usefulness of this option. This setting is stored when starting a manual TRIM and will persist for the duration of the requested TRIM.</dd> 
<dt><b>zfs_trim_queue_limit</b>=<b>10</b> (uint)</dt> 
<dd>Maximum number of queued TRIMs outstanding per leaf vdev. The number of concurrent TRIM commands issued to the device is controlled by <b>zfs_vdev_trim_min_active</b> and <b>zfs_vdev_trim_max_active</b>.</dd> 
<dt><b>zfs_trim_txg_batch</b>=<b>32</b> (uint)</dt> 
<dd>The number of transaction groups' worth of frees which should be aggregated before TRIM operations are issued to the device. This setting represents a trade-off between issuing larger, more efficient TRIM operations and the delay before the recently trimmed space is available for use by the device. <p>Increasing this value will allow frees to be aggregated for a longer time. This will result is larger TRIM operations and potentially increased memory usage. Decreasing this value will have the opposite effect. The default of <b>32</b> was determined to be a reasonable compromise.</p> </dd> 
<dt><b>zfs_txg_history</b>=<b>100</b> (uint)</dt> 
<dd>Historical statistics for this many latest TXGs will be available in /proc/spl/kstat/zfs/⟨<var>pool</var>⟩/TXGs.</dd> 
<dt><b>zfs_txg_timeout</b>=<b>5</b>s (uint)</dt> 
<dd>Flush dirty data to disk at least every this many seconds (maximum TXG duration).</dd> 
<dt><b>zfs_vdev_aggregation_limit</b>=<b>1048576</b>B (1 MiB) (uint)</dt> 
<dd>Max vdev I/O aggregation size.</dd> 
<dt><b>zfs_vdev_aggregation_limit_non_rotating</b>=<b>131072</b>B (128 KiB) (uint)</dt> 
<dd>Max vdev I/O aggregation size for non-rotating media.</dd> 
<dt><b>zfs_vdev_mirror_rotating_inc</b>=<b>0</b> (int)</dt> 
<dd>A number by which the balancing algorithm increments the load calculation for the purpose of selecting the least busy mirror member when an I/O operation immediately follows its predecessor on rotational vdevs for the purpose of making decisions based on load.</dd> 
<dt><b>zfs_vdev_mirror_rotating_seek_inc</b>=<b>5</b> (int)</dt> 
<dd>A number by which the balancing algorithm increments the load calculation for the purpose of selecting the least busy mirror member when an I/O operation lacks locality as defined by <b>zfs_vdev_mirror_rotating_seek_offset</b>. Operations within this that are not immediately following the previous operation are incremented by half.</dd> 
<dt><b>zfs_vdev_mirror_rotating_seek_offset</b>=<b>1048576</b>B (1 MiB) (int)</dt> 
<dd>The maximum distance for the last queued I/O operation in which the balancing algorithm considers an operation to have locality. See ZFS I/O SCHEDULER.</dd> 
<dt><b>zfs_vdev_mirror_non_rotating_inc</b>=<b>0</b> (int)</dt> 
<dd>A number by which the balancing algorithm increments the load calculation for the purpose of selecting the least busy mirror member on non-rotational vdevs when I/O operations do not immediately follow one another.</dd> 
<dt><b>zfs_vdev_mirror_non_rotating_seek_inc</b>=<b>1</b> (int)</dt> 
<dd>A number by which the balancing algorithm increments the load calculation for the purpose of selecting the least busy mirror member when an I/O operation lacks locality as defined by the <b>zfs_vdev_mirror_rotating_seek_offset</b>. Operations within this that are not immediately following the previous operation are incremented by half.</dd> 
<dt><b>zfs_vdev_read_gap_limit</b>=<b>32768</b>B (32 KiB) (uint)</dt> 
<dd>Aggregate read I/O operations if the on-disk gap between them is within this threshold.</dd> 
<dt><b>zfs_vdev_write_gap_limit</b>=<b>4096</b>B (4 KiB) (uint)</dt> 
<dd>Aggregate write I/O operations if the on-disk gap between them is within this threshold.</dd> 
<dt><b>zfs_vdev_raidz_impl</b>=<b>fastest</b> (string)</dt> 
<dd>Select the raidz parity implementation to use. <p>Variants that don't depend on CPU-specific features may be selected on module load, as they are supported on all systems. The remaining options may only be set after the module is loaded, as they are available only if the implementations are compiled in and supported on the running system.</p> <p>Once the module is loaded, /sys/module/zfs/parameters/zfs_vdev_raidz_impl will show the available options, with the currently selected one enclosed in square brackets.</p>  <table> <tr> <td><b>fastest</b></td> <td>selected by built-in benchmark</td> </tr> <tr> <td><b>original</b></td> <td>original implementation</td> </tr> <tr> <td><b>scalar</b></td> <td>scalar implementation</td> </tr> <tr> <td><b>sse2</b></td> <td>SSE2 instruction set</td> <td>64-bit x86</td> </tr> <tr> <td><b>ssse3</b></td> <td>SSSE3 instruction set</td> <td>64-bit x86</td> </tr> <tr> <td><b>avx2</b></td> <td>AVX2 instruction set</td> <td>64-bit x86</td> </tr> <tr> <td><b>avx512f</b></td> <td>AVX512F instruction set</td> <td>64-bit x86</td> </tr> <tr> <td><b>avx512bw</b></td> <td>AVX512F &amp; AVX512BW instruction sets</td> <td>64-bit x86</td> </tr> <tr> <td><b>aarch64_neon</b></td> <td>NEON</td> <td>Aarch64/64-bit ARMv8</td> </tr> <tr> <td><b>aarch64_neonx2</b></td> <td>NEON with more unrolling</td> <td>Aarch64/64-bit ARMv8</td> </tr> <tr> <td><b>powerpc_altivec</b></td> <td>Altivec</td> <td>PowerPC</td> </tr> </table> </dd> 
<dt><b>zfs_zevent_len_max</b>=<b>512</b> (uint)</dt> 
<dd>Max event queue length. Events in the queue can be viewed with zpool-events(8).</dd> 
<dt><b>zfs_zevent_retain_max</b>=<b>2000</b> (int)</dt> 
<dd>Maximum recent zevent records to retain for duplicate checking. Setting this to <b>0</b> disables duplicate detection.</dd> 
<dt><b>zfs_zevent_retain_expire_secs</b>=<b>900</b>s (15 min) (int)</dt> 
<dd>Lifespan for a recent ereport that was retained for duplicate checking.</dd> 
<dt><b>zfs_zil_clean_taskq_maxalloc</b>=<b>1048576</b> (int)</dt> 
<dd>The maximum number of taskq entries that are allowed to be cached. When this limit is exceeded transaction records (itxs) will be cleaned synchronously.</dd> 
<dt><b>zfs_zil_clean_taskq_minalloc</b>=<b>1024</b> (int)</dt> 
<dd>The number of taskq entries that are pre-populated when the taskq is first created and are immediately available for use.</dd> 
<dt><b>zfs_zil_clean_taskq_nthr_pct</b>=<b>100</b>% (int)</dt> 
<dd>This controls the number of threads used by <b>dp_zil_clean_taskq</b>. The default value of <b>100%</b> will create a maximum of one thread per CPU.</dd> 
<dt><b>zil_maxblocksize</b>=<b>131072</b>B (128 KiB) (uint)</dt> 
<dd>This sets the maximum block size used by the ZIL. On very fragmented pools, lowering this (typically to <b>36 KiB</b>) can improve performance.</dd> 
<dt><b>zil_maxcopied</b>=<b>7680</b>B (7.5 KiB) (uint)</dt> 
<dd>This sets the maximum number of write bytes logged via WR_COPIED. It tunes a tradeoff between additional memory copy and possibly worse log space efficiency vs additional range lock/unlock.</dd> 
<dt><b>zil_nocacheflush</b>=<b>0</b>|1 (int)</dt> 
<dd>Disable the cache flush commands that are normally sent to disk by the ZIL after an LWB write has completed. Setting this will cause ZIL corruption on power loss if a volatile out-of-order write cache is enabled.</dd> 
<dt><b>zil_replay_disable</b>=<b>0</b>|1 (int)</dt> 
<dd>Disable intent logging replay. Can be disabled for recovery from corrupted ZIL.</dd> 
<dt><b>zil_slog_bulk</b>=<b>67108864</b>B (64 MiB) (u64)</dt> 
<dd>Limit SLOG write size per commit executed with synchronous priority. Any writes above that will be executed with lower (asynchronous) priority to limit potential SLOG device abuse by single active ZIL writer.</dd> 
<dt><b>zfs_zil_saxattr</b>=<b>1</b>|0 (int)</dt> 
<dd>Setting this tunable to zero disables ZIL logging of new <b>xattr</b>=<b>sa</b> records if the <b>org.openzfs:zilsaxattr</b> feature is enabled on the pool. This would only be necessary to work around bugs in the ZIL logging or replay code for this record type. The tunable has no effect if the feature is disabled.</dd> 
<dt><b>zfs_embedded_slog_min_ms</b>=<b>64</b> (uint)</dt> 
<dd>Usually, one metaslab from each normal and special class vdev is dedicated for use by the ZIL to log synchronous writes. However, if there are fewer than <b>zfs_embedded_slog_min_ms</b> metaslabs in the vdev, this functionality is disabled. This ensures that we don't set aside an unreasonable amount of space for the ZIL.</dd> 
<dt><b>zstd_earlyabort_pass</b>=<b>1</b> (uint)</dt> 
<dd>Whether heuristic for detection of incompressible data with zstd levels &gt;= 3 using LZ4 and zstd-1 passes is enabled.</dd> 
<dt><b>zstd_abort_size</b>=<b>131072</b> (uint)</dt> 
<dd>Minimal uncompressed size (inclusive) of a record before the early abort heuristic will be attempted.</dd> 
<dt><b>zio_deadman_log_all</b>=<b>0</b>|1 (int)</dt> 
<dd>If non-zero, the zio deadman will produce debugging messages (see <b>zfs_dbgmsg_enable</b>) for all zios, rather than only for leaf zios possessing a vdev. This is meant to be used by developers to gain diagnostic information for hang conditions which don't involve a mutex or other locking primitive: typically conditions in which a thread in the zio pipeline is looping indefinitely.</dd> 
<dt><b>zio_slow_io_ms</b>=<b>30000</b>ms (30 s) (int)</dt> 
<dd>When an I/O operation takes more than this much time to complete, it's marked as slow. Each slow operation causes a delay zevent. Slow I/O counters can be seen with <code>zpool</code> <code>status</code> <code>-s</code>.</dd> 
<dt><b>zio_dva_throttle_enabled</b>=<b>1</b>|0 (int)</dt> 
<dd>Throttle block allocations in the I/O pipeline. This allows for dynamic allocation distribution based on device performance.</dd> 
<dt><b>zfs_xattr_compat</b>=0|1 (int)</dt> 
<dd>Control the naming scheme used when setting new xattrs in the user namespace. If <b>0</b> (the default on Linux), user namespace xattr names are prefixed with the namespace, to be backwards compatible with previous versions of ZFS on Linux. If <b>1</b> (the default on FreeBSD), user namespace xattr names are not prefixed, to be backwards compatible with previous versions of ZFS on illumos and FreeBSD. <p>Either naming scheme can be read on this and future versions of ZFS, regardless of this tunable, but legacy ZFS on illumos or FreeBSD are unable to read user namespace xattrs written in the Linux format, and legacy versions of ZFS on Linux are unable to read user namespace xattrs written in the legacy ZFS format.</p> <p>An existing xattr with the alternate naming scheme is removed when overwriting the xattr so as to not accumulate duplicates.</p> </dd> 
<dt><b>zio_requeue_io_start_cut_in_line</b>=<b>0</b>|1 (int)</dt> 
<dd>Prioritize requeued I/O.</dd> 
<dt><b>zfs_delete_inode</b>=<b>0</b>|1 (int)</dt> 
<dd>Sets whether the kernel should free an inode structure when the last reference is released, or cache it in memory. Intended for testing/debugging. <p>A live inode structure &quot;pins&quot; versious internal OpenZFS structures in memory, which can result in large amounts of &quot;unusable&quot; memory on systems with lots of infrequently-accessed files, until the kernel's memory pressure mechanism asks OpenZFS to release them.</p> <p>The default value of <b>0</b> always caches inodes that appear to still exist on disk. Setting it to <b>1</b> will immediately release unused inodes and their associated memory back to the dbuf cache or the ARC for reuse, but may reduce performance if inodes are frequently evicted and reloaded.</p> <p>This parameter is only available on Linux.</p> </dd> 
<dt><b>zfs_delete_dentry</b>=<b>0</b>|1 (int)</dt> 
<dd>Sets whether the kernel should free a dentry structure when it is no longer required, or hold it in the dentry cache. Intended for testing/debugging. Since a dentry structure holds an inode reference, a cached dentry can &quot;pin&quot; an inode in memory indefinitely, along with associated OpenZFS structures (See <b>zfs_delete_inode</b>). <p>The default value of <b>0</b> instructs the kernel to cache entries and their associated inodes when they are no longer directly referenced. They will be reclaimed as part of the kernel's normal cache management processes. Setting it to <b>1</b> will instruct the kernel to release directory entries and their inodes as soon as they are no longer referenced by the filesystem.</p> <p>This parameter is only available on Linux.</p> </dd> 
<dt><b>zio_taskq_batch_pct</b>=<b>80</b>% (uint)</dt> 
<dd>Percentage of online CPUs which will run a worker thread for I/O. These workers are responsible for I/O work such as compression, encryption, checksum and parity calculations. Fractional number of CPUs will be rounded down. <p>The default value of <b>80%</b> was chosen to avoid using all CPUs which can result in latency issues and inconsistent application performance, especially when slower compression and/or checksumming is enabled. Set value only applies to pools imported/created after that.</p> </dd> 
<dt><b>zio_taskq_batch_tpq</b>=<b>0</b> (uint)</dt> 
<dd>Number of worker threads per taskq. Higher values improve I/O ordering and CPU utilization, while lower reduce lock contention. Set value only applies to pools imported/created after that. <p>If <b>0</b>, generate a system-dependent value close to 6 threads per taskq. Set value only applies to pools imported/created after that.</p> </dd> 
<dt><b>zio_taskq_write_tpq</b>=<b>16</b> (uint)</dt> 
<dd>Determines the minimum number of threads per write issue taskq. Higher values improve CPU utilization on high throughput, while lower reduce taskq locks contention on high IOPS. Set value only applies to pools imported/created after that.</dd> 
<dt><b>zio_taskq_read</b>=<b>fixed,1,8 null scale null</b> (charp)</dt> 
<dd>Set the queue and thread configuration for the IO read queues. This is an advanced debugging parameter. Don't change this unless you understand what it does. Each of the four values corresponds to the issue, issue high-priority, interrupt, and interrupt high-priority queues. Valid values are <b>fixed,N,M</b> (M queues with N threads each), <b>scale[,MIN]</b> (scale with CPUs, minimum MIN total threads), <b>sync</b>, and <b>null</b>. Set values only apply to pools imported/created after that.</dd> 
<dt><b>zio_taskq_write</b>=<b>sync null scale null</b> (charp)</dt> 
<dd>Set the queue and thread configuration for the IO write queues. This is an advanced debugging parameter. Don't change this unless you understand what it does. Each of the four values corresponds to the issue, issue high-priority, interrupt, and interrupt high-priority queues. Valid values are <b>fixed,N,M</b> (M queues with N threads each), <b>scale[,MIN]</b> (scale with CPUs, minimum MIN total threads), <b>sync</b>, and <b>null</b>. Set values only apply to pools imported/created after that.</dd> 
<dt><b>zio_taskq_free</b>=<b>scale,32 null null null</b> (charp)</dt> 
<dd>Set the queue and thread configuration for the IO free queues. This is an advanced debugging parameter. Don't change this unless you understand what it does. Each of the four values corresponds to the issue, issue high-priority, interrupt, and interrupt high-priority queues. Valid values are <b>fixed,N,M</b> (M queues with N threads each), <b>scale[,MIN]</b> (scale with CPUs, minimum MIN total threads), <b>sync</b>, and <b>null</b>. The default uses a minimum of 32 threads to improve parallelism for DDT and BRT metadata operations during frees. Set values only apply to pools imported/created after that.</dd> 
<dt><b>zvol_inhibit_dev</b>=<b>0</b>|1 (uint)</dt> 
<dd>Do not create zvol device nodes. This may slightly improve startup time on systems with a very large number of zvols.</dd> 
<dt><b>zvol_major</b>=<b>230</b> (uint)</dt> 
<dd>Major number for zvol block devices.</dd> 
<dt><b>zvol_max_discard_blocks</b>=<b>16384</b> (long)</dt> 
<dd>Discard (TRIM) operations done on zvols will be done in batches of this many blocks, where block size is determined by the <b>volblocksize</b> property of a zvol.</dd> 
<dt><b>zvol_prefetch_bytes</b>=<b>131072</b>B (128 KiB) (uint)</dt> 
<dd>When adding a zvol to the system, prefetch this many bytes from the start and end of the volume. Prefetching these regions of the volume is desirable, because they are likely to be accessed immediately by <a href="/docs/linux/man/8-blkid/">blkid</a>(8) or the kernel partitioner.</dd> 
<dt><b>zvol_request_sync</b>=<b>0</b>|1 (uint)</dt> 
<dd>When processing I/O requests for a zvol, submit them synchronously. This effectively limits the queue depth to <i>1</i> for each I/O submitter. When unset, requests are handled asynchronously by a thread pool. The number of requests which can be handled concurrently is controlled by <b>zvol_threads</b>. This parameter applies regardless of the <b>zvol_use_blk_mq</b> setting.</dd> 
<dt><b>zvol_num_taskqs</b>=<b>0</b> (uint)</dt> 
<dd>Number of zvol taskqs. If <b>0</b> (the default) then scaling is done internally to prefer 6 threads per taskq. This only applies on Linux.</dd> 
<dt><b>zvol_threads</b>=<b>0</b> (uint)</dt> 
<dd>The number of system wide threads to use for processing zvol block IOs. If <b>0</b> (the default) then internally set <b>zvol_threads</b> to the number of CPUs present or 32 (whichever is greater).</dd> 
<dt><b>zvol_blk_mq_threads</b>=<b>0</b> (uint)</dt> 
<dd>The number of threads per zvol to use for queuing IO requests. This parameter will only appear if your kernel supports <code>blk-mq</code> and is only read and assigned to a zvol at zvol load time. If <b>0</b> (the default) then internally set <b>zvol_blk_mq_threads</b> to the number of CPUs present.</dd> 
<dt><b>zvol_use_blk_mq</b>=<b>0</b>|1 (uint)</dt> 
<dd>Set to <b>1</b> to use the <code>blk-mq</code> API for zvols. Set to <b>0</b> (the default) to use the legacy zvol APIs. This setting can give better or worse zvol performance depending on the workload. This parameter will only appear if your kernel supports <code>blk-mq</code> and is only read and assigned to a zvol at zvol load time.</dd> 
<dt><b>zvol_blk_mq_blocks_per_thread</b>=<b>8</b> (uint)</dt> 
<dd>If <b>zvol_use_blk_mq</b> is enabled, then process this number of <b>volblocksize</b>-sized blocks per zvol thread. This tunable can be use to favor better performance for zvol reads (lower values) or writes (higher values). If set to <b>0</b>, then the zvol layer will process the maximum number of blocks per thread that it can. This parameter will only appear if your kernel supports <code>blk-mq</code> and is only applied at each zvol's load time.</dd> 
<dt><b>zvol_blk_mq_queue_depth</b>=<b>0</b> (uint)</dt> 
<dd>The queue_depth value for the zvol <code>blk-mq</code> interface. This parameter will only appear if your kernel supports <code>blk-mq</code> and is only applied at each zvol's load time. If <b>0</b> (the default) then use the kernel's default queue depth. Values are clamped to the kernel's <code>BLKDEV_MIN_RQ</code> and <code>BLKDEV_MAX_RQ</code>/<code>BLKDEV_DEFAULT_RQ</code> limits.</dd> 
<dt><b>zvol_volmode</b>=<b>1</b> (uint)</dt> 
<dd>Defines zvol block devices behavior when <b>volmode</b>=<b>default</b>: <dl> 
<dt><b>1</b></dt> 
<dd>equivalent to <b>full</b></dd> 
<dt><b>2</b></dt> 
<dd>equivalent to <b>dev</b></dd> 
<dt><b>3</b></dt> 
<dd>equivalent to <b>none</b></dd> </dl> </dd> 
<dt><b>zvol_enforce_quotas</b>=<b>0</b>|1 (uint)</dt> 
<dd>Enable strict ZVOL quota enforcement. The strict quota enforcement may have a performance impact.</dd>
</dl> <h2>ZFS I/O SCHEDULER</h2>
<p>ZFS issues I/O operations to leaf vdevs to satisfy and complete I/O operations. The scheduler determines when and in what order those operations are issued. The scheduler divides operations into five I/O classes, prioritized in the following order: sync read, sync write, async read, async write, and scrub/resilver. Each queue defines the minimum and maximum number of concurrent operations that may be issued to the device. In addition, the device has an aggregate maximum, <b>zfs_vdev_max_active</b>. Note that the sum of the per-queue minima must not exceed the aggregate maximum. If the sum of the per-queue maxima exceeds the aggregate maximum, then the number of active operations may reach <b>zfs_vdev_max_active</b>, in which case no further operations will be issued, regardless of whether all per-queue minima have been met.</p>
<p>For many physical devices, throughput increases with the number of concurrent operations, but latency typically suffers. Furthermore, physical devices typically have a limit at which more concurrent operations have no effect on throughput or can actually cause it to decrease.</p>
<p>The scheduler selects the next operation to issue by first looking for an I/O class whose minimum has not been satisfied. Once all are satisfied and the aggregate maximum has not been hit, the scheduler looks for classes whose maximum has not been satisfied. Iteration through the I/O classes is done in the order specified above. No further operations are issued if the aggregate maximum number of concurrent operations has been hit, or if there are no operations queued for an I/O class that has not hit its maximum. Every time an I/O operation is queued or an operation completes, the scheduler looks for new operations to issue.</p>
<p>In general, smaller <b>max_active</b>s will lead to lower latency of synchronous operations. Larger <b>max_active</b>s may lead to higher overall throughput, depending on underlying storage.</p>
<p>The ratio of the queues' <b>max_active</b>s determines the balance of performance between reads, writes, and scrubs. For example, increasing <b>zfs_vdev_scrub_max_active</b> will cause the scrub or resilver to complete more quickly, but reads and writes to have higher latency and lower throughput.</p>
<p>All I/O classes have a fixed maximum number of outstanding operations, except for the async write class. Asynchronous writes represent the data that is committed to stable storage during the syncing stage for transaction groups. Transaction groups enter the syncing state periodically, so the number of queued async writes will quickly burst up and then bleed down to zero. Rather than servicing them as quickly as possible, the I/O scheduler changes the maximum number of active async write operations according to the amount of dirty data in the pool. Since both throughput and latency typically increase with the number of concurrent operations issued to physical devices, reducing the burstiness in the number of simultaneous operations also stabilizes the response time of operations from other queues, in particular synchronous ones. In broad strokes, the I/O scheduler will issue more concurrent operations from the async write queue as there is more dirty data in the pool.</p> <h3>Async Writes</h3>
<p>The number of concurrent operations issued for the async write I/O class follows a piece-wise linear function defined by a few adjustable points:</p> <pre>       |              o---------| &lt;-- <b>zfs_vdev_async_write_max_active</b>
  ^    |             /^         |
  |    |            / |         |
active |           /  |         |
 I/O   |          /   |         |
count  |         /    |         |
       |        /     |         |
       |-------o      |         | &lt;-- <b>zfs_vdev_async_write_min_active</b>
      0|_______^______|_________|
       0%      |      |       100% of <b>zfs_dirty_data_max</b>
               |      |
               |      `-- <b>zfs_vdev_async_write_active_max_dirty_percent</b>
               `--------- <b>zfs_vdev_async_write_active_min_dirty_percent</b></pre> <p>Until the amount of dirty data exceeds a minimum percentage of the dirty data allowed in the pool, the I/O scheduler will limit the number of concurrent operations to the minimum. As that threshold is crossed, the number of concurrent operations issued increases linearly to the maximum at the specified maximum percentage of the dirty data allowed in the pool.</p>
<p>Ideally, the amount of dirty data on a busy pool will stay in the sloped part of the function between <b>zfs_vdev_async_write_active_min_dirty_percent</b> and <b>zfs_vdev_async_write_active_max_dirty_percent</b>. If it exceeds the maximum percentage, this indicates that the rate of incoming data is greater than the rate that the backend storage can handle. In this case, we must further throttle incoming writes, as described in the next section.</p> <h2>ZFS TRANSACTION DELAY</h2>
<p>We delay transactions when we've determined that the backend storage isn't able to accommodate the rate of incoming writes.</p>
<p>If there is already a transaction waiting, we delay relative to when that transaction will finish waiting. This way the calculated delay time is independent of the number of threads concurrently executing transactions.</p>
<p>If we are the only waiter, wait relative to when the transaction started, rather than the current time. This credits the transaction for &quot;time already served&quot;, e.g. reading indirect blocks.</p>
<p>The minimum time for a transaction to take is calculated as</p>
<p>min_time = min(<b>zfs_delay_scale</b> × (<b>dirty</b> - <b>min</b>) / (<b>max</b> - <b>dirty</b>), 100ms)</p>
<p>The delay has two degrees of freedom that can be adjusted via tunables. The percentage of dirty data at which we start to delay is defined by <b>zfs_delay_min_dirty_percent</b>. This should typically be at or above <b>zfs_vdev_async_write_active_max_dirty_percent</b>, so that we only start to delay after writing at full speed has failed to keep up with the incoming write rate. The scale of the curve is defined by <b>zfs_delay_scale</b>. Roughly speaking, this variable determines the amount of delay at the midpoint of the curve.</p> <pre>delay
 10ms +-------------------------------------------------------------*+
      |                                                             *|
  9ms +                                                             *+
      |                                                             *|
  8ms +                                                             *+
      |                                                            * |
  7ms +                                                            * +
      |                                                            * |
  6ms +                                                            * +
      |                                                            * |
  5ms +                                                           *  +
      |                                                           *  |
  4ms +                                                           *  +
      |                                                           *  |
  3ms +                                                          *   +
      |                                                          *   |
  2ms +                                              (midpoint) *    +
      |                                                  |    **     |
  1ms +                                                  v ***       +
      |             <b>zfs_delay_scale</b> ----------&gt;     ********         |
    0 +-------------------------------------*********----------------+
      0%                    &lt;- <b>zfs_dirty_data_max</b> -&gt;               100%</pre> <p>Note, that since the delay is added to the outstanding time remaining on the most recent transaction it's effectively the inverse of IOPS. Here, the midpoint of <i>500 us</i> translates to <i>2000 IOPS</i>. The shape of the curve was chosen such that small changes in the amount of accumulated dirty data in the first three quarters of the curve yield relatively small differences in the amount of delay.</p>
<p>The effects can be easier to understand when the amount of delay is represented on a logarithmic scale:</p> <pre>delay
100ms +-------------------------------------------------------------++
      +                                                              +
      |                                                              |
      +                                                             *+
 10ms +                                                             *+
      +                                                           ** +
      |                                              (midpoint)  **  |
      +                                                  |     **    +
  1ms +                                                  v ****      +
      +             <b>zfs_delay_scale</b> ----------&gt;        *****         +
      |                                             ****             |
      +                                          ****                +
100us +                                        **                    +
      +                                       *                      +
      |                                      *                       |
      +                                     *                        +
 10us +                                     *                        +
      +                                                              +
      |                                                              |
      +                                                              +
      +--------------------------------------------------------------+
      0%                    &lt;- <b>zfs_dirty_data_max</b> -&gt;               100%</pre> <p>Note here that only as the amount of dirty data approaches its limit does the delay start to increase rapidly. The goal of a properly tuned system should be to keep the amount of dirty data out of that range by first ensuring that the appropriate limits are set for the I/O scheduler to reach optimal throughput on the back-end storage, and then by changing the value of <b>zfs_delay_scale</b> to increase the steepness of the curve.</p>
