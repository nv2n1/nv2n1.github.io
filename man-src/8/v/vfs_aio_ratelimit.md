---
title: "vfs_aio_ratelimit(8)"
name: "vfs_aio_ratelimit"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_aio_ratelimit/"
description: "vfs_aio_ratelimit – Implement async-I/O rate-limiting for Samba"
---

<p>vfs_aio_ratelimit – Implement async-I/O rate-limiting for Samba</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = aio_ratelimit</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The aio_ratelimit VFS module enables run-time rate-limiting on specific shares by enforcing upper limit on async I/O operations. An administrator may define this limit as operations per-second or bytes-per-second. When one of those limits is exceeded, a delay value (in microseconds) is calculated based on current I/O load and injected to async I/O operations, yielding an implicit throughput ceiling.</p>
<p>A configurable burst allowance is supported via a burst multiplier, allowing short-term bursts above the steady-state rate while still enforcing a long-term ceiling. Rate-limiter state is periodically persisted to a local TDB, allowing limits to be enforced consistently across client reconnects and smbd restarts.</p>
<p>This module operates only on asynchronous VFS READ/WRITE operation.</p>
<p>This module is stackable.</p> <h2>CONFIGURATION</h2>
<p>Straight forward use:</p>
 <pre>	<i>[share]</i>
	<b>path = /path/to/share</b>
	<b>vfs objects = aio_ratelimit</b></pre> <h2>OPTIONS</h2>
<p>aio_ratelimit:read_iops_limit = count</p>
<p>Upper limit of READ operations-per-second before injecting delays. Zero value implies no limit.</p><p>Default: 0, Max: 1000000</p>
<p>Example: aio_ratelimit:read_iops_limit = 1000</p> <p>aio_ratelimit:read_bw_limit = count</p>
<p>Upper limit of READ bandwidth (bytes-per-second) before injecting delays. Zero value implies no limit. Supports size suffixes (K, M, G, T).</p><p>Default: 0, Max: 1T</p>
<p>Example: aio_ratelimit:read_bw_limit = 2M</p> <p>aio_ratelimit:read_burst_mult = value</p>
<p>Burst multiplier for READ operations, expressed in tenths (e.g., 15 = 1.5x). Defines the token bucket capacity as a multiple of the rate limit, allowing short-term bursts above the steady-state rate.</p><p>Default: 15 (1.5x), Max: 100 (10x)</p>
<p>Example: aio_ratelimit:read_burst_mult = 20</p> <p>aio_ratelimit:write_iops_limit = count</p>
<p>Upper limit of WRITE operations-per-second before injecting delays. Zero value implies no limit.</p><p>Default: 0, Max: 1000000</p>
<p>Example: aio_ratelimit:write_iops_limit = 1000</p> <p>aio_ratelimit:write_bw_limit = count</p>
<p>Upper limit of WRITE bandwidth (bytes-per-second) before injecting delays. Zero value implies no limit. Supports size suffixes (K, M, G, T).</p><p>Default: 0, Max: 1T</p>
<p>Example: aio_ratelimit:write_bw_limit = 1M</p> <p>aio_ratelimit:write_burst_mult = value</p>
<p>Burst multiplier for WRITE operations, expressed in tenths (e.g., 15 = 1.5x). Defines the token bucket capacity as a multiple of the rate limit, allowing short-term bursts above the steady-state rate.</p><p>Default: 15 (1.5x), Max: 100 (10x)</p>
<p>Example: aio_ratelimit:write_burst_mult = 15</p> <h2>BURST BEHAVIOR</h2>
<p>The read_burst_mult and write_burst_mult parameters control the maximum burst capacity of the rate limiter relative to the configured rate limits. The effective burst capacity is calculated as: <i>rate_limit * (burst_mult / 10)</i>.</p>
<p>For example, with read_iops_limit = 1000 and read_burst_mult = 15, the burst capacity is 1000 * 1.5 = 1500 IOPS.</p>
<p>This allows short-term I/O bursts above the steady-state rate while still enforcing the configured long-term limit.</p>
<p>The appropriate burst multiplier depends on workload characteristics. Workloads with larger or more variable asynchronous I/O requests may require a higher burst value to avoid premature throttling, while smaller or latency-sensitive workloads may benefit from lower values.</p>

<p><br/>
<b>Note</b>
</p><p>The read_burst_mult and write_burst_mult parameters do not change the long-term average throughput, which remains limited by read_iops_limit/read_bw_limit and write_iops_limit/write_bw_limit respectively. Higher burst values only affect initial acceleration and recovery from idle periods.</p>
 <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
