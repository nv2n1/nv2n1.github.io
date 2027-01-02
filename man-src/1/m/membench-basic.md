---
title: "membench-basic(1)"
name: "membench-basic"
section: "1"
letter: "m"
url: "/docs/linux/man/1-membench-basic/"
description: "membench – modern memory bandwidth and latency benchmarks"
---

<p>membench – modern memory bandwidth and latency benchmarks</p> <h2>SYNOPSIS</h2>
<pre><code>membench [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>membench</b> command.</p>
<p><b>membench</b> is a portable, multi-platform memory bandwidth benchmark designed for comprehensive system analysis. <br/> Latency measurement uses linked list traversal with random node order to defeat prefetchers. Statistical validity ensured via multiple samples until coefficient of variation &lt; 5% or max samples reached.</p>
<dl> 
<dt>Memory model: each thread gets its own buffer.</dt> 
 
<dt>Total memory = size_kb × threads (×2 for copy: src + dst).</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help</dd> 
<dt><b>-V</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output (use -vv for more detail)</dd> 
<dt><b>-s SIZE_KB</b></dt> 
<dd>Test only this buffer size (in KB), e.g. -s 1024 for 1MB</dd> 
<dt><b>-f</b></dt> 
<dd>Full sweep (test all sizes up to memory limit) <br/> Default: test up to 512 MB per thread</dd> 
<dt><b>-p THREADS</b></dt> 
<dd>Use exactly this many threads (default: num_cpus)</dd> 
<dt><b>-a</b></dt> 
<dd>Auto-scaling: try different thread counts to find best <br/> (slower but finds optimal thread count per buffer size)</dd> 
<dt><b>-t SECONDS</b></dt> 
<dd>Maximum runtime, 0 = unlimited (default: unlimited)</dd> 
<dt><b>-r TRIES</b></dt> 
<dd>Repeat each test N times, report best (default: 3)</dd> 
<dt><b>-o OP</b></dt> 
<dd>Run only this operation: read, write, copy, or latency <br/> Can be specified multiple times (default: all)</dd> 
<dt><b>-H</b></dt> 
<dd>Enable huge pages for large buffers (&gt;= 4MB) <br/> Uses THP (no setup needed) or explicit 2MB pages <br/> Automatically skipped for small buffers</dd> 
<dt><b>-R</b></dt> 
<dd>Human-readable output with summary (default: CSV)  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>OpenMP Thread Affinity (environment variables): <br/> OMP_PROC_BIND=spread Spread threads across NUMA nodes (default) <br/> OMP_PLACES=cores One thread per physical core <br/> OMP_NUM_THREADS=N Override thread count</p> <h2>CSV OUTPUT</h2>
<p>Output: CSV to stdout with columns: <br/> size_kb - Per-thread buffer size (KB) <br/> operation - read, write, copy, or latency <br/> bandwidth_mb_s - Aggregate bandwidth in MB/s (0 for latency) <br/> latency_ns - Median memory latency in ns (0 for bandwidth) <br/> latency_stddev_ns - Latency standard deviation in ns (0 for bandwidth) <br/> latency_samples - Number of samples for latency measurement <br/> threads - Thread count used <br/> iterations - Iterations performed <br/> elapsed_s - Elapsed time in seconds</p>
 <h2>SEE ALSO</h2>
<p><b>tinymembench</b>(1), <b><a href="/docs/linux/man/8-memtester/">memtester</a></b>(8).</p>
