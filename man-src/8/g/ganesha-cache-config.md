---
title: "ganesha-cache-config(8)"
name: "ganesha-cache-config"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganesha-cache-config/"
description: "ganesha-cache-config – NFS Ganesha Cache Configuration File"
---

<p>ganesha-cache-config – NFS Ganesha Cache Configuration File</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ganesha/ganesha.conf</code></pre><h2>DESCRIPTION</h2>
<p>NFS-Ganesha reads the configuration data from: | /etc/ganesha/ganesha.conf</p>
<p>This file lists NFS-Ganesha Cache config options.</p> <h3>MDCACHE {}</h3> <dl> 
<dt><b>NParts (uint32, range 1 to 32633, default 7)</b></dt> 
<dd>Partitions in the MDCACHE tree.</dd> 
<dt><b>Cache_Size(uint32, range 1 to UINT32_MAX, default 32633)</b></dt> 
<dd>Per-partition hash table size.</dd> 
<dt><b>Use_Getattr_Directory_Invalidation(bool, default false)</b></dt> 
<dd>Use getattr for directory invalidation.</dd> 
<dt><b>Dir_Chunk_Enable(bool, default true)</b></dt> 
<dd>Enable or disable directory chunking. Set this false in preference to setting Dir_Chunk to 0.</dd> 
<dt><b>Dir_Chunk(uint32, range 0 to UINT32_MAX, default 128)</b></dt> 
<dd>Size of per-directory dirent cache chunks, 0 means directory chunking is not enabled. Dir_Chunk should always be enabled. Most FSAL modules especially FSAL_RGW/FSAL_GLUSTER need it to make readdir work well. Note that if set to 0, Dir_Chunk_Enable will be set to false and Dir_Chunk will be set to the default of 128.</dd> 
<dt><b>Detached_Mult(uint32, range 1 to UINT32_MAX, default 1)</b></dt> 
<dd>Max number of detached directory entries expressed as a multiple of the chunk size.</dd> 
<dt><b>Entries_HWMark(uint32, range 1 to UINT32_MAX, default 100000)</b></dt> 
<dd>The point at which object cache entries will start being reused.</dd> 
<dt><b>Entries_Release_Size(uint32, range 0 to UINT32_MAX, default 100)</b></dt> 
<dd>The number of entries attempted to release each time when the handle cache has exceeded the entries high water mark.</dd> 
<dt><b>Chunks_HWMark(uint32, range 1 to UINT32_MAX, default 1000)</b></dt> 
<dd>The point at which dirent cache chunks will start being reused.</dd> 
<dt><b>Chunks_LWMark(uint32, range 1 to UINT32_MAX, default 1000)</b></dt> 
<dd>The target for reaping dirent cache chunks to drain the cache. <p>Entries_HWMark, Dir_Chunk, Chunks_HWMark, Chunks_LWMark all play together. While a dirent chunk is cached, the object cache entries that are part of that dirent chunk will be retained in the cache indefinitely. Note that this means that possibly Chunks_LWMark * Dir_Chunk entries will be retained. If this is larger than Entries_HWMark, then the object cache may end up remaining above Entries_HWMark for a significant time. Consider the average size of the directories and the number of directories desired to be maintained in the cache and set Chunks_LWMark appropriately.</p> <p>Note that the Chunks_LWMark defaults to the same value as Chunks_HWMark and these are set to 1/100 of Entries_HWMark suggesting an average directory size of 100. It may be desirable to set Chunks_LWMark less than Chunks_HWMark if it is desirable to allow large directory chunks to not immediately be re-used, but it is desirable to in the short term drain the dirent cache down to a smaller number.</p> </dd> 
<dt><b>LRU_Run_Interval(uint32, range 1 to 24 * 3600, default 90)</b></dt> 
<dd>Base interval in seconds between runs of the LRU cleaner thread.</dd> 
<dt><b>Cache_FDs(bool, default true)</b></dt> 
<dd>If &quot;Cache_FDs&quot; is set to false, the reaper thread aggressively closes FDs , significantly reducing the number of open FDs. This will help to maintain a minimal number of open FDs. <p>If &quot;Cache_FDs&quot; is set to true (default), FDs are cached, and the LRU reaper thread closes FDs only when the current open FD count reaches or exceeds the &quot;fds_lowat&quot; threshold.</p> <p>Note, this setting has no effect when Close_Fast is set to true.</p> </dd> 
<dt><b>Close_Fast(bool, default false)</b></dt> 
<dd>Whether to close files immediately after opening files and using them for read/write/commit.</dd> 
<dt><b>FD_Limit_Percent(uint32, range 0 to 100, default 99)</b></dt> 
<dd>The percentage of the system-imposed maximum of file descriptors at which Ganesha will deny requests.</dd> 
<dt><b>FD_HWMark_Percent(uint32, range 0 to 100, default 90)</b></dt> 
<dd>The percentage of the system-imposed maximum of file descriptors above which Ganesha will make greater efforts at reaping.</dd> 
<dt><b>FD_LWMark_Percent(uint32, range 0 to 100, default 50)</b></dt> 
<dd>The percentage of the system-imposed maximum of file descriptors below which Ganesha will not reap file descriptors.</dd> 
<dt><b>Reaper_Work(uint32, range 1 to 2000, default 0)</b></dt> 
<dd>Roughly, the amount of work to do on each pass through the thread under normal conditions. (Ideally, a multiple of the number of lanes.) <i>This</i> <i>setting is deprecated. Please use Reaper_Work_Per_Lane</i></dd> 
<dt><b>Reaper_Work_Per_Lane(uint32, range 1 to UINT32_MAX, default 50)</b></dt> 
<dd>This is the number of handles per lane to scan when performing LRU maintenance. This task is performed by the Reaper thread.</dd> 
<dt><b>Biggest_Window(uint32, range 1 to 100, default 40)</b></dt> 
<dd>The largest window (as a percentage of the system-imposed limit on FDs) of work that we will do in extremis.</dd> 
<dt><b>Required_Progress(uint32, range 1 to 50, default 5)</b></dt> 
<dd>Percentage of progress toward the high water mark required in in a pass through the thread when in extremis</dd> 
<dt><b>Futility_Count(uint32, range 1 to 50, default 8)</b></dt> 
<dd>Number of failures to approach the high watermark before we disable caching, when in extremis.</dd> 
<dt><b>Dirmap_HWMark(uint32, range 1 to UINT32_MAX, default 10000)</b></dt> 
<dd>The point at which dirmap entries are reused. This puts a practical limit on the number of simultaneous readdirs that may be in progress on an export for a whence-is-name FSAL (currently only FSAL_RGW)</dd> 
<dt><b>Files_Delegatable_Percent(int32, range 10 to 90, default 90)</b></dt> 
<dd>Total number of files ganesha can delegate to clients as a percent of Entries_HWMark</dd> 
<dt><b>Use_Cached_Owner_On_Owner_Override(bool, true)</b></dt> 
<dd>This option allows mdcache_test_access to use the cached owner value for an object in case of owner override, even if the cache entry is not up to date. This could potentially lead to the wrong result, but can significantly improve performance saving the need to update attributes on many read/write operations.</dd>
</dl><h2>SEE ALSO</h2>
<p>ganesha-config(8)</p>
