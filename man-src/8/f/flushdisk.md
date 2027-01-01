---
title: "flushdisk(8)"
name: "flushdisk"
section: "8"
letter: "f"
url: "/docs/linux/man/8-flushdisk/"
description: "lmbench – system benchmarks"
---

<p>lmbench – system benchmarks</p> <h2>DESCRIPTION</h2>
<p><b>lmbench</b> is a series of micro benchmarks intended to measure basic operating system and hardware system metrics. The benchmarks fall into three general classes: bandwidth, latency, and ``other''.</p>
<p>Most of the <i>lmbench</i> benchmarks use a standard timing harness described in timing(3) and have a few standard options: <i>parallelism</i>, <i>warmup</i>, and <i>repetitions</i>. <i>Parallelism</i> specifies the number of benchmark processes to run in parallel. This is primarily useful when measuring the performance of SMP or distributed computers and can be used to evaluate the system's performance scalability. <i>Warmup</i> is the number of minimum number of microseconds the benchmark should execute the benchmarked capability before it begins measuring performance. Again this is primarily useful for SMP or distributed systems and it is intended to give the process scheduler time to &quot;settle&quot; and migrate processes to other processors. By measuring performance over various <i>warmup</i> periods, users may evaulate the scheduler's responsiveness. <i>Repetitions</i> is the number of measurements that the benchmark should take. This allows lmbench to provide greater or lesser statistical strength to the results it reports. The default number of <i>repetitions</i> is 11.</p> <h2>BANDWIDTH MEASUREMENTS</h2>
<p>Data movement is fundamental to the performance on most computer systems. The bandwidth measurements are intended to show how the system can move data. The results of the bandwidth metrics can be compared but care must be taken to understand what it is that is being compared. The bandwidth benchmarks can be reduced to two main components: operating system overhead and memory speeds. The bandwidth benchmarks report their results as megabytes moved per second but please note that the data moved is <b>not</b> necessarily the same as the memory bandwidth used to move the data. Consult the individual man pages for more information.</p>
<p>Each of the bandwidth benchmarks is listed below with a brief overview of the intent of the benchmark.</p>
<dl> 
<dt>bw_file_rd</dt> 
<dd>reading and summing of a file via the <a href="/docs/linux/man/2-read/">read</a>(2) interface.</dd> 
<dt>bw_mem_cp</dt> 
<dd>memory copy.</dd> 
<dt>bw_mem_rd</dt> 
<dd>memory reading and summing.</dd> 
<dt>bw_mem_wr</dt> 
<dd>memory writing.</dd> 
<dt>bw_mmap_rd</dt> 
<dd>reading and summing of a file via the memory mapping <a href="/docs/linux/man/2-mmap/">mmap</a>(2) interface.</dd> 
<dt>bw_pipe</dt> 
<dd>reading of data via a pipe.</dd> 
<dt>bw_tcp</dt> 
<dd>reading of data via a TCP/IP socket.</dd> 
<dt>bw_unix</dt> 
<dd>reading data from a UNIX socket.</dd>
</dl> <h2>LATENCY MEASUREMENTS</h2>
<p>Control messages are also fundamental to the performance on most computer systems. The latency measurements are intended to show how fast a system can be told to do some operation. The results of the latency metrics can be compared to each other for the most part. In particular, the pipe, rpc, tcp, and udp transactions are all identical benchmarks carried out over different system abstractions.</p>
<p>Latency numbers here should mostly be in microseconds per operation.</p>
<dl> 
<dt>lat_connect</dt> 
<dd>the time it takes to establish a TCP/IP connection.</dd> 
<dt>lat_ctx</dt> 
<dd>context switching; the number and size of processes is varied.</dd> 
<dt>lat_fcntl</dt> 
<dd>fcntl file locking.</dd> 
<dt>lat_fifo</dt> 
<dd>``hot potato'' transaction through a UNIX FIFO.</dd> 
<dt>lat_fs</dt> 
<dd>creating and deleting small files.</dd> 
<dt>lat_pagefault</dt> 
<dd>the time it takes to fault in a page from a file.</dd> 
<dt>lat_mem_rd</dt> 
<dd>memory read latency (accurate to the ~2-5 nanosecond range, reported in nanoseconds).</dd> 
<dt>lat_mmap</dt> 
<dd>time to set up a memory mapping.</dd> 
<dt>lat_ops</dt> 
<dd>basic processor operations, such as integer XOR, ADD, SUB, MUL, DIV, and MOD, and float ADD, MUL, DIV, and double ADD, MUL, DIV.</dd> 
<dt>lat_pipe</dt> 
<dd>``hot potato'' transaction through a Unix pipe.</dd> 
<dt>lat_proc</dt> 
<dd>process creation times (various sorts).</dd> 
<dt>lat_rpc</dt> 
<dd>``hot potato'' transaction through Sun RPC over UDP or TCP.</dd> 
<dt>lat_select</dt> 
<dd>select latency</dd> 
<dt>lat_sig</dt> 
<dd>signal installation and catch latencies. Also protection fault signal latency.</dd> 
<dt>lat_syscall</dt> 
<dd>non trivial entry into the system.</dd> 
<dt>lat_tcp</dt> 
<dd>``hot potato'' transaction through TCP.</dd> 
<dt>lat_udp</dt> 
<dd>``hot potato'' transaction through UDP.</dd> 
<dt>lat_unix</dt> 
<dd>``hot potato'' transaction through UNIX sockets.</dd> 
<dt>lat_unix_connect</dt> 
<dd>the time it takes to establish a UNIX socket connection.</dd>
</dl> <h2>OTHER MEASUREMENTS</h2>
<dl> 
<dt>mhz</dt> 
<dd>processor cycle time</dd> 
<dt>tlb</dt> 
<dd>TLB size and TLB miss latency</dd> 
<dt>line</dt> 
<dd>cache line size (in bytes)</dd> 
<dt>cache</dt> 
<dd>cache statistics, such as line size, cache sizes, memory parallelism.</dd> 
<dt>stream</dt> 
<dd>John McCalpin's stream benchmark</dd> 
<dt>par_mem</dt> 
<dd>memory subsystem parallelism. How many requests can the memory subsystem service in parallel, which may depend on the location of the data in the memory hierarchy.</dd> 
<dt>par_ops</dt> 
<dd>basic processor operation parallelism.</dd>
</dl> <h2>SEE ALSO</h2>
<p>bargraph(1), <a href="/docs/linux/man/1-graph/">graph</a>(1), lmbench(3), <a href="/docs/linux/man/3-results/">results</a>(3), timing(3), bw_file_rd(8), bw_mem_cp(8), bw_mem_wr(8), bw_mmap_rd(8), bw_pipe(8), bw_tcp(8), bw_unix(8), lat_connect(8), lat_ctx(8), lat_fcntl(8), lat_fifo(8), lat_fs(8), lat_http(8), lat_mem_rd(8), lat_mmap(8), lat_ops(8), lat_pagefault(8), lat_pipe(8), lat_proc(8), lat_rpc(8), lat_select(8), lat_sig(8), lat_syscall(8), lat_tcp(8), lat_udp(8), lmdd(8), par_ops(8), par_mem(8), mhz(8), tlb(8), line(8), cache(8), stream(8)</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of these tools was provided by Sun Microsystems Computer Corporation.</p>
<p>A large number of people have contributed to the testing and development of lmbench.</p> <h2>COPYING</h2>
<p>The benchmarking code is distributed under the GPL with additional restrictions, see the COPYING file.</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
