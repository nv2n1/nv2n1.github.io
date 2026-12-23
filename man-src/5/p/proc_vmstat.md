---
title: "proc_vmstat(5)"
name: "proc_vmstat"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_vmstat/"
description: "/proc/vmstat – virtual memory statistics"
---

<p>/proc/vmstat – virtual memory statistics</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/vmstat</i> (since Linux 2.6.0)</dt> 
<dd>This file displays various virtual memory statistics. Each line of this file contains a single name-value pair, delimited by white space. Some lines are present only if the kernel was configured with suitable options. (In some cases, the options required for particular files have changed across kernel versions, so they are not listed here. Details can be found by consulting the kernel source code.) The following fields may be present:</dd>
</dl> <dl> 
<dt><i>nr_free_pages</i> (since Linux 2.6.31)</dt> 
 
<dt><i>nr_alloc_batch</i> (since Linux 3.12)</dt> 
 
<dt><i>nr_inactive_anon</i> (since Linux 2.6.28)</dt> 
 
<dt><i>nr_active_anon</i> (since Linux 2.6.28)</dt> 
 
<dt><i>nr_inactive_file</i> (since Linux 2.6.28)</dt> 
 
<dt><i>nr_active_file</i> (since Linux 2.6.28)</dt> 
 
<dt><i>nr_unevictable</i> (since Linux 2.6.28)</dt> 
 
<dt><i>nr_mlock</i> (since Linux 2.6.28)</dt> 
 
<dt><i>nr_anon_pages</i> (since Linux 2.6.18)</dt> 
 
<dt><i>nr_mapped</i> (since Linux 2.6.0)</dt> 
 
<dt><i>nr_file_pages</i> (since Linux 2.6.18)</dt> 
 
<dt><i>nr_dirty</i> (since Linux 2.6.0)</dt> 
 
<dt><i>nr_writeback</i> (since Linux 2.6.0)</dt> 
 
<dt><i>nr_slab_reclaimable</i> (since Linux 2.6.19)</dt> 
 
<dt><i>nr_slab_unreclaimable</i> (since Linux 2.6.19)</dt> 
 
<dt><i>nr_page_table_pages</i> (since Linux 2.6.0)</dt> 
 
<dt><i>nr_kernel_stack</i> (since Linux 2.6.32)</dt> 
<dd>Amount of memory allocated to kernel stacks.</dd> 
<dt><i>nr_unstable</i> (since Linux 2.6.0)</dt> 
 
<dt><i>nr_bounce</i> (since Linux 2.6.12)</dt> 
 
<dt><i>nr_vmscan_write</i> (since Linux 2.6.19)</dt> 
 
<dt><i>nr_vmscan_immediate_reclaim</i> (since Linux 3.2)</dt> 
 
<dt><i>nr_writeback_temp</i> (since Linux 2.6.26)</dt> 
 
<dt><i>nr_isolated_anon</i> (since Linux 2.6.32)</dt> 
 
<dt><i>nr_isolated_file</i> (since Linux 2.6.32)</dt> 
 
<dt><i>nr_shmem</i> (since Linux 2.6.32)</dt> 
<dd>Pages used by shmem and <b>tmpfs</b>(5).</dd> 
<dt><i>nr_dirtied</i> (since Linux 2.6.37)</dt> 
 
<dt><i>nr_written</i> (since Linux 2.6.37)</dt> 
 
<dt><i>nr_pages_scanned</i> (since Linux 3.17)</dt> 
 
<dt><i>numa_hit</i> (since Linux 2.6.18)</dt> 
 
<dt><i>numa_miss</i> (since Linux 2.6.18)</dt> 
 
<dt><i>numa_foreign</i> (since Linux 2.6.18)</dt> 
 
<dt><i>numa_interleave</i> (since Linux 2.6.18)</dt> 
 
<dt><i>numa_local</i> (since Linux 2.6.18)</dt> 
 
<dt><i>numa_other</i> (since Linux 2.6.18)</dt> 
 
<dt><i>workingset_refault</i> (since Linux 3.15)</dt> 
 
<dt><i>workingset_activate</i> (since Linux 3.15)</dt> 
 
<dt><i>workingset_nodereclaim</i> (since Linux 3.15)</dt> 
 
<dt><i>nr_anon_transparent_hugepages</i> (since Linux 2.6.38)</dt> 
 
<dt><i>nr_free_cma</i> (since Linux 3.7)</dt> 
<dd>Number of free CMA (Contiguous Memory Allocator) pages.</dd> 
<dt><i>nr_dirty_threshold</i> (since Linux 2.6.37)</dt> 
 
<dt><i>nr_dirty_background_threshold</i> (since Linux 2.6.37)</dt> 
 
<dt><i>pgpgin</i> (since Linux 2.6.0)</dt> 
 
<dt><i>pgpgout</i> (since Linux 2.6.0)</dt> 
 
<dt><i>pswpin</i> (since Linux 2.6.0)</dt> 
 
<dt><i>pswpout</i> (since Linux 2.6.0)</dt> 
 
<dt><i>pgalloc_dma</i> (since Linux 2.6.5)</dt> 
 
<dt><i>pgalloc_dma32</i> (since Linux 2.6.16)</dt> 
 
<dt><i>pgalloc_normal</i> (since Linux 2.6.5)</dt> 
 
<dt><i>pgalloc_high</i> (since Linux 2.6.5)</dt> 
 
<dt><i>pgalloc_movable</i> (since Linux 2.6.23)</dt> 
 
<dt><i>pgfree</i> (since Linux 2.6.0)</dt> 
 
<dt><i>pgactivate</i> (since Linux 2.6.0)</dt> 
 
<dt><i>pgdeactivate</i> (since Linux 2.6.0)</dt> 
 
<dt><i>pgfault</i> (since Linux 2.6.0)</dt> 
 
<dt><i>pgmajfault</i> (since Linux 2.6.0)</dt> 
 
<dt><i>pgrefill_dma</i> (since Linux 2.6.5)</dt> 
 
<dt><i>pgrefill_dma32</i> (since Linux 2.6.16)</dt> 
 
<dt><i>pgrefill_normal</i> (since Linux 2.6.5)</dt> 
 
<dt><i>pgrefill_high</i> (since Linux 2.6.5)</dt> 
 
<dt><i>pgrefill_movable</i> (since Linux 2.6.23)</dt> 
 
<dt><i>pgsteal_kswapd_dma</i> (since Linux 3.4)</dt> 
 
<dt><i>pgsteal_kswapd_dma32</i> (since Linux 3.4)</dt> 
 
<dt><i>pgsteal_kswapd_normal</i> (since Linux 3.4)</dt> 
 
<dt><i>pgsteal_kswapd_high</i> (since Linux 3.4)</dt> 
 
<dt><i>pgsteal_kswapd_movable</i> (since Linux 3.4)</dt> 
 
<dt><i>pgsteal_direct_dma</i></dt> 
 
<dt><i>pgsteal_direct_dma32</i> (since Linux 3.4)</dt> 
 
<dt><i>pgsteal_direct_normal</i> (since Linux 3.4)</dt> 
 
<dt><i>pgsteal_direct_high</i> (since Linux 3.4)</dt> 
 
<dt><i>pgsteal_direct_movable</i> (since Linux 2.6.23)</dt> 
 
<dt><i>pgscan_kswapd_dma</i></dt> 
 
<dt><i>pgscan_kswapd_dma32</i> (since Linux 2.6.16)</dt> 
 
<dt><i>pgscan_kswapd_normal</i> (since Linux 2.6.5)</dt> 
 
<dt><i>pgscan_kswapd_high</i></dt> 
 
<dt><i>pgscan_kswapd_movable</i> (since Linux 2.6.23)</dt> 
 
<dt><i>pgscan_direct_dma</i></dt> 
 
<dt><i>pgscan_direct_dma32</i> (since Linux 2.6.16)</dt> 
 
<dt><i>pgscan_direct_normal</i></dt> 
 
<dt><i>pgscan_direct_high</i></dt> 
 
<dt><i>pgscan_direct_movable</i> (since Linux 2.6.23)</dt> 
 
<dt><i>pgscan_direct_throttle</i> (since Linux 3.6)</dt> 
 
<dt><i>zone_reclaim_failed</i> (since linux 2.6.31)</dt> 
 
<dt><i>pginodesteal</i> (since linux 2.6.0)</dt> 
 
<dt><i>slabs_scanned</i> (since linux 2.6.5)</dt> 
 
<dt><i>kswapd_inodesteal</i> (since linux 2.6.0)</dt> 
 
<dt><i>kswapd_low_wmark_hit_quickly</i> (since Linux 2.6.33)</dt> 
 
<dt><i>kswapd_high_wmark_hit_quickly</i> (since Linux 2.6.33)</dt> 
 
<dt><i>pageoutrun</i> (since Linux 2.6.0)</dt> 
 
<dt><i>allocstall</i> (since Linux 2.6.0)</dt> 
 
<dt><i>pgrotated</i> (since Linux 2.6.0)</dt> 
 
<dt><i>drop_pagecache</i> (since Linux 3.15)</dt> 
 
<dt><i>drop_slab</i> (since Linux 3.15)</dt> 
 
<dt><i>numa_pte_updates</i> (since Linux 3.8)</dt> 
 
<dt><i>numa_huge_pte_updates</i> (since Linux 3.13)</dt> 
 
<dt><i>numa_hint_faults</i> (since Linux 3.8)</dt> 
 
<dt><i>numa_hint_faults_local</i> (since Linux 3.8)</dt> 
 
<dt><i>numa_pages_migrated</i> (since Linux 3.8)</dt> 
 
<dt><i>pgmigrate_success</i> (since Linux 3.8)</dt> 
 
<dt><i>pgmigrate_fail</i> (since Linux 3.8)</dt> 
 
<dt><i>compact_migrate_scanned</i> (since Linux 3.8)</dt> 
 
<dt><i>compact_free_scanned</i> (since Linux 3.8)</dt> 
 
<dt><i>compact_isolated</i> (since Linux 3.8)</dt> 
 
<dt><i>compact_stall</i> (since Linux 2.6.35)</dt> 
<dd>See the kernel source file <i>Documentation/admin-guide/mm/transhuge.rst</i>.</dd> 
<dt><i>compact_fail</i> (since Linux 2.6.35)</dt> 
<dd>See the kernel source file <i>Documentation/admin-guide/mm/transhuge.rst</i>.</dd> 
<dt><i>compact_success</i> (since Linux 2.6.35)</dt> 
<dd>See the kernel source file <i>Documentation/admin-guide/mm/transhuge.rst</i>.</dd> 
<dt><i>htlb_buddy_alloc_success</i> (since Linux 2.6.26)</dt> 
 
<dt><i>htlb_buddy_alloc_fail</i> (since Linux 2.6.26)</dt> 
 
<dt><i>unevictable_pgs_culled</i> (since Linux 2.6.28)</dt> 
 
<dt><i>unevictable_pgs_scanned</i> (since Linux 2.6.28)</dt> 
 
<dt><i>unevictable_pgs_rescued</i> (since Linux 2.6.28)</dt> 
 
<dt><i>unevictable_pgs_mlocked</i> (since Linux 2.6.28)</dt> 
 
<dt><i>unevictable_pgs_munlocked</i> (since Linux 2.6.28)</dt> 
 
<dt><i>unevictable_pgs_cleared</i> (since Linux 2.6.28)</dt> 
 
<dt><i>unevictable_pgs_stranded</i> (since Linux 2.6.28)</dt> 
 
<dt><i>thp_fault_alloc</i> (since Linux 2.6.39)</dt> 
<dd>See the kernel source file <i>Documentation/admin-guide/mm/transhuge.rst</i>.</dd> 
<dt><i>thp_fault_fallback</i> (since Linux 2.6.39)</dt> 
<dd>See the kernel source file <i>Documentation/admin-guide/mm/transhuge.rst</i>.</dd> 
<dt><i>thp_collapse_alloc</i> (since Linux 2.6.39)</dt> 
<dd>See the kernel source file <i>Documentation/admin-guide/mm/transhuge.rst</i>.</dd> 
<dt><i>thp_collapse_alloc_failed</i> (since Linux 2.6.39)</dt> 
<dd>See the kernel source file <i>Documentation/admin-guide/mm/transhuge.rst</i>.</dd> 
<dt><i>thp_split</i> (since Linux 2.6.39)</dt> 
<dd>See the kernel source file <i>Documentation/admin-guide/mm/transhuge.rst</i>.</dd> 
<dt><i>thp_zero_page_alloc</i> (since Linux 3.8)</dt> 
<dd>See the kernel source file <i>Documentation/admin-guide/mm/transhuge.rst</i>.</dd> 
<dt><i>thp_zero_page_alloc_failed</i> (since Linux 3.8)</dt> 
<dd>See the kernel source file <i>Documentation/admin-guide/mm/transhuge.rst</i>.</dd> 
<dt><i>balloon_inflate</i> (since Linux 3.18)</dt> 
 
<dt><i>balloon_deflate</i> (since Linux 3.18)</dt> 
 
<dt><i>balloon_migrate</i> (since Linux 3.18)</dt> 
 
<dt><i>nr_tlb_remote_flush</i> (since Linux 3.12)</dt> 
 
<dt><i>nr_tlb_remote_flush_received</i> (since Linux 3.12)</dt> 
 
<dt><i>nr_tlb_local_flush_all</i> (since Linux 3.12)</dt> 
 
<dt><i>nr_tlb_local_flush_one</i> (since Linux 3.12)</dt> 
 
<dt><i>vmacache_find_calls</i> (since Linux 3.16)</dt> 
 
<dt><i>vmacache_find_hits</i> (since Linux 3.16)</dt> 
 
<dt><i>vmacache_full_flushes</i> (since Linux 3.19)</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
