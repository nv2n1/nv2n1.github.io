---
title: "memleak-bpfcc(8)"
name: "memleak-bpfcc"
section: "8"
letter: "m"
url: "/docs/linux/man/8-memleak-bpfcc/"
description: "memleak – Print a summary of outstanding allocations and their call stacks to detect memory leaks. Uses Linux eBPF/bcc."
---

<p>memleak – Print a summary of outstanding allocations and their call stacks to detect memory leaks. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>memleak [-h] [-p PID] [-t] [-a] [-o OLDER] [-c COMMAND] [--combined-only] [--wa-missing-free] [-s SAMPLE_RATE] [-T TOP] [-z MIN_SIZE] [-Z MAX_SIZE] [-O OBJ] [INTERVAL] [COUNT]</code></pre><h2>DESCRIPTION</h2>
<p>memleak traces and matches memory allocation and deallocation requests, and collects call stacks for each allocation. memleak can then print a summary of which call stacks performed allocations that weren't subsequently freed.</p>
<p>When tracing a specific process, memleak instruments a list of allocation functions from libc, specifically: malloc, calloc, realloc, posix_memalign, valloc, memalign, pvalloc, aligned_alloc, and free. When tracing all processes, memleak instruments kmalloc/kfree, kmem_cache_alloc/kmem_cache_free, and also page allocations made by get_free_pages/free_pages.</p>
<p>memleak may introduce significant overhead when tracing processes that allocate and free many blocks very quickly. See the OVERHEAD section below.</p>
<p>This tool only works on Linux 4.6+. Stack traces are obtained using the new BPF_STACK_TRACE` APIs. For kernels older than 4.6, see the version under tools/old. Kernel memory allocations are intercepted through tracepoints, which are available on Linux 4.7+.</p>
 <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel). This traces libc allocator.</dd> 
<dt>-t</dt> 
<dd>Print a trace of all allocation and free requests and results.</dd> 
<dt>-a</dt> 
<dd>Print a list of allocations that weren't freed (and their sizes) in addition to their call stacks.</dd> 
<dt>-o OLDER</dt> 
<dd>Print only allocations older than OLDER milliseconds. Useful to remove false positives. The default value is 500 milliseconds.</dd> 
<dt>-c COMMAND</dt> 
<dd>Run the specified command and trace its allocations only. This traces libc allocator.</dd> 
<dt>--combined-only</dt> 
<dd>Use statistics precalculated in kernel space. Amount of data to be pulled from kernel significantly decreases, at the cost of losing capabilities of time-based false positives filtering (-o).</dd> 
<dt>--wa-missing-free</dt> 
<dd>Make up the action of free to alleviate misjudgments when free is missing.</dd> 
<dt>-s SAMPLE_RATE</dt> 
<dd>Record roughly every SAMPLE_RATE-th allocation to reduce overhead.</dd> 
<dt>-t TOP</dt> 
<dd>Print only the top TOP stacks (sorted by size). The default value is 10.</dd> 
<dt>-z MIN_SIZE</dt> 
<dd>Capture only allocations that are larger than or equal to MIN_SIZE bytes.</dd> 
<dt>-Z MAX_SIZE</dt> 
<dd>Capture only allocations that are smaller than or equal to MAX_SIZE bytes.</dd> 
<dt>-O OBJ</dt> 
<dd>Attach to allocation functions in specified object instead of resolving libc. Ignored when kernel allocations are profiled.</dd> 
<dt>INTERVAL</dt> 
<dd>Print a summary of outstanding allocations and their call stacks every INTERVAL seconds. The default interval is 5 seconds.</dd> 
<dt>COUNT</dt> 
<dd>Print the outstanding allocations summary COUNT times and then exit.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Print outstanding kernel allocation stacks every 3 seconds:</dt> 
<dd># <b>memleak 3</b></dd> 
<dt>Print user outstanding allocation stacks and allocation details for the process 1005:</dt> 
<dd># <b>memleak -p 1005 -a</b></dd> 
<dt>Sample roughly every 5th allocation (~20%) of the call stacks and print the top 5</dt> 
<dd>stacks 10 times before quitting. # <b>memleak -s 5 --top=5 10</b></dd> 
<dt>Run ./allocs and print outstanding allocation stacks for that process:</dt> 
<dd># <b>memleak -c ./allocs</b></dd> 
<dt>Capture only allocations between 16 and 32 bytes in size:</dt> 
<dd># <b>memleak -z 16 -Z 32</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>memleak can have significant overhead if the target process or kernel performs allocations at a very high rate. Pathological cases may exhibit up to 100x degradation in running time. Most of the time, however, memleak shouldn't cause a significant slowdown. You can use the -s switch to reduce the overhead further by capturing only every N-th allocation. The -z and -Z switches can also reduce overhead by capturing only allocations of specific sizes.</p>
<p>Additionally, option --combined-only saves processing time by reusing already calculated allocation statistics from kernel. It's faster, but lacks information about particular allocations.</p>
<p>Also, option --wa-missing-free makes memleak more accuracy in the complicated environment.</p>
<p>To determine the rate at which your application is calling malloc/free, or the rate at which your kernel is calling kmalloc/kfree, place a probe with perf and collect statistics. For example, to determine how many calls to __kmalloc are placed in a typical period of 10 seconds:</p>
<p># <b>perf probe '__kmalloc'</b></p>
<p># <b>perf stat -a -e 'probe:__kmalloc' -- sleep 10</b></p>
 <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p>
