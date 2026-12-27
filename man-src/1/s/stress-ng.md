---
title: "stress-ng(1)"
name: "stress-ng"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stress-ng/"
description: "stress-ng – stress \"next generation\", a tool to load and stress a computer system"
---

<p>stress-ng – stress &quot;next generation&quot;, a tool to load and stress a computer system</p>
 <h2>SYNOPSIS</h2>
<pre><code>stress-ng [OPTION [ARG]] ...</code></pre><h2>DESCRIPTION</h2>
<p>stress-ng will stress test a computer system in various selectable ways. It was designed to exercise physical subsystems of a computer as well as operating system kernel interfaces. stress-ng also has a wide range of CPU specific stress tests that exercise floating point, integer, bit manipulation, cache, vector instructions and control flow.</p>
<p>stress-ng was originally intended to make a machine work hard and trip hardware issues such as thermal overruns as well as operating system bugs that only occur when a system is being thrashed hard. Use stress-ng with caution as some of the tests can make a system run hot on poorly designed hardware and also can cause excessive system thrashing which may be difficult to stop.</p>
<p>stress-ng can also measure test throughput rates; this can be useful to observe performance changes across different operating system releases or types of hardware. However, it has never been intended to be used as a precise benchmark test suite, so do NOT use it in this manner.</p>
<p>Running stress-ng with root privileges will adjust out of memory settings on Linux systems to make the stressors unkillable in low memory situations, so use this judiciously. With the appropriate privilege, stress-ng can allow the ionice class and ionice levels to be adjusted, again, this should be used with care.</p>
<p>One can specify the number of processes to invoke per type of stress test; specifying a zero value will select the number of processors available as defined by sysconf(_SC_NPROCESSORS_CONF), if that can't be determined then the number of online CPUs is used. If the value is less than zero then the number of online CPUs is used. Specifying the number as a percentage will select the percentage of configured CPUs (truncated down to nearest whole number).</p> <h2>OPTIONS</h2>
<p><b>General stress-ng control options:</b></p>
<dl> 
<dt><b>--abort</b></dt> 
<dd>this option will force all running stressors to abort (terminate) if any other stressor terminates prematurely because of a failure.</dd> 
<dt><b>-A, --aggressive</b></dt> 
<dd>enables more swap, cache and memory aggressive options as well as forcing CPU affinity changes and maximizing CPU speed. This may slow memory based tests down, consume more power as well as changing the balance of user time verses system time used depending on the type of stressor being used. Specifically, this option enables random madvise for memory mappings/unmappings (potentially causing excess swap activity), force memory mapped pages to be physically resident, change CPU affinity of stressor processes and where possible maximimize CPU P-states and CPU frequencies.</dd> 
<dt><b>-a N, --all N, --parallel N</b></dt> 
<dd>start N instances of all stressors in parallel. If N is less than zero, then the number of CPUs online is used for the number of instances. If N is zero, then the number of configured CPUs in the system is used. Specifying N as a percentage will select the percentage of configured CPUs (truncated down to nearest whole number).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--autogroup</b></dt> 
<dd>with this option any successful <a href="/docs/linux/man/2-nice/">nice</a>(2) call will attempt to also set the /proc/self/autogroup setting to the niceness level of the calling process. This is a Linux only option for the CFS scheduler when CONFIG_SCHED_AUTOGROUP is enabled, see <a href="/docs/linux/man/7-sched/">sched</a>(7) for more details on how this affects interactive scheduling behaviour. Linux only.</dd> 
<dt><b>-b N, --backoff N</b></dt> 
<dd>wait N microseconds between the start of each stress worker process. This allows one to ramp up the stress tests over time.</dd> 
<dt><b>--buddystat S</b></dt> 
<dd>every S seconds show buddy allocator free memory sizes and percentage estimation of fragmentation for memory regions zones. Linux only.</dd> 
<dt><b>--buildinfo</b></dt> 
<dd>report build information such as build date and time, compiler used, compilation and linker flags, standard C version used.</dd> 
<dt><b>--c-states</b></dt> 
<dd>report CPU C-state residencies.</dd> 
<dt><b>--change-cpu</b></dt> 
<dd>this forces child processes of some stressors to change to a different CPU from the parent on startup. Note that during the execution of the stressor the scheduler may choose to move the parent onto the same CPU as the child. The stressors affected by this option are client/server style stressors, such as the network stressors (sock, sockmany, udp, etc) or context switching stressors (switch, pipe, etc).</dd> 
<dt><b>--class name</b></dt> 
<dd>specify the class of stressors to run. Stressors are classified into one or more of the following classes: compute, cpu, cpu-cache, device, fp, gpu, hot, interrupt, integer, ipc, io, filesystem, memory, network, os, pipe, scheduler, search, signal, sort, tlb, vector and vm. Some stressors fall into just one class. For example the `get' stressor is just in the `os' class. Other stressors fall into more than one class, for example, the `lsearch' stressor falls into the `cpu', `cpu-cache', `memory' and `search' classes as it exercises all these four. Selecting a specific class will run all the stressors that fall into that class only when run with the --sequential option. <p>Specifying a name followed by an escaped question mark (for example --class vm\?) will print out all the stressors in that specific class.</p> </dd> 
<dt><b>--compact-memory</b></dt> 
<dd>compact memory at the start of each stressor invocation to reduce memory fragmentation, requires root capability (Linux only).</dd> 
<dt><b>--config</b></dt> 
<dd>print out the configuration used to build stress-ng.</dd> 
<dt><b>-n, --dry-run</b></dt> 
<dd>parse options, but do not run stress tests. A no-op.</dd> 
<dt><b>--dentrystat S</b></dt> 
<dd>every S seconds show number of allocated directory entries, number of negative directory entries in use and pages requested. Linux only.</dd> 
<dt><b>--exercised</b></dt> 
<dd>show the features, libraries and system calls exercised by the core of each stressor</dd> 
<dt><b>--exercise-feature list</b></dt> 
<dd>enable stressors that exercises one or more stressor features specified in the given list, for example: --exercise-features branch,registers to exercise branching and processor registers. Use the --all, --permute or --seq options to specify how to run the stessors. The features available are as follows:  <table> <tr> <td><b>Feature</b></td> <td><b>Explanation</b></td> </tr> <tr> <td>\?</td> <td>show per stressor features</td> </tr> <tr> <td>atomic</td> <td>atomic operations</td> </tr> <tr> <td>backend-bound-rob</td> <td>reorder buffer full of in-flight instructions causing execution stalls</td> </tr> <tr> <td>bogo-ops-stable</td> <td>bogo-ops are reliably stable and can be trusted for benchmarking</td> </tr> <tr> <td>branch</td> <td>intensive branch operations</td> </tr> <tr> <td>branch-miss</td> <td>CPU branch misses</td> </tr> <tr> <td>bus-lock</td> <td>high split lock or locked access operations</td> </tr> <tr> <td>chaotic-load</td> <td>generate chaotic system load</td> </tr> <tr> <td>cipher</td> <td>cipher computation</td> </tr> <tr> <td>context-switches</td> <td>exercise high context switch rate</td> </tr> <tr> <td>cpu-shift</td> <td>CPU left/right shift/rotate operations</td> </tr> <tr> <td>cpu-bit</td> <td>CPU logical bit-wise operations (and, or, xor, not)</td> </tr> <tr> <td>cpu-heavy-ops</td> <td>execution pipeline saturated with heavy operations</td> </tr> <tr> <td>cpu-instructions</td> <td>exercise higher than normal instruction rate</td> </tr> <tr> <td>cpu-migrations</td> <td>generate migrations of stressors between CPUs</td> </tr> <tr> <td>cpu-opcode</td> <td>exercise unusual, invalid / privileged instruction opcodes</td> </tr> <tr> <td>cpu-vector</td> <td>exercise CPU vector operations</td> </tr> <tr> <td>crypto</td> <td>cryptography computation</td> </tr> <tr> <td>d-cache</td> <td>data cache operations</td> </tr> <tr> <td>d-cache-l1-read</td> <td>data cache level 1 read operations</td> </tr> <tr> <td>d-cache-l1-write</td> <td>data cache level 1 write operations</td> </tr> <tr> <td>d-cache-ll-read</td> <td>data cache lowest level read operations</td> </tr> <tr> <td>d-cache-ll-write</td> <td>data cache lowest level write operations</td> </tr> <tr> <td>d-cache-miss</td> <td>data cache miss (read or write)</td> </tr> <tr> <td>d-cache-prefetch</td> <td>data cache prefetch (if available)</td> </tr> <tr> <td>d-cache-read-miss</td> <td>data cache read miss</td> </tr> <tr> <td>d-cache-write-miss</td> <td>data cache write miss</td> </tr> <tr> <td>d-tlb-read-miss</td> <td>data cache TLB (translation lookaside buffer) read miss</td> </tr> <tr> <td>d-tlb-write-miss</td> <td>data cache TLB (translation lookaside buffer) write miss</td> </tr> <tr> <td>directory</td> <td>file system directory operations</td> </tr> <tr> <td>file-lock</td> <td>file lock operations</td> </tr> <tr> <td>frontend-decoder</td> <td>exercise CPU instruction frontend decoder</td> </tr> <tr> <td>filemap-page-cache</td> <td>kernel filemap page cache hit/miss</td> </tr> <tr> <td>fp</td> <td>floating point operations</td> </tr> <tr> <td>fp-complex</td> <td>complex floating point operations</td> </tr> <tr> <td>fp-decimal</td> <td>decimal floating point operations</td> </tr> <tr> <td>fp-division</td> <td>floating point division operations</td> </tr> <tr> <td>fp-ops</td> <td>relatively high floating point operation rate</td> </tr> <tr> <td>frontend-bound-bandwidth</td> <td>front end fetches and decodes instructions at a slower rate than the back end is capable if executing them</td> </tr> <tr> <td>hash</td> <td>hash computation</td> </tr> <tr> <td>heap</td> <td>exercise memory allocation via the heap</td> </tr> <tr> <td>hot-package</td> <td>hot processor package</td> </tr> <tr> <td>hotplug</td> <td>hardware hotplugging (e.g. CPUs, memory)</td> </tr> <tr> <td>i-cache</td> <td>instruction cache operations</td> </tr> <tr> <td>i-tlb-read-miss</td> <td>instruction cache TLB (translation lookaside buffer) read miss</td> </tr> <tr> <td>integer</td> <td>integer operations</td> </tr> <tr> <td>integer-division</td> <td>integer point division operations</td> </tr> <tr> <td>integer-ops</td> <td>relatively high integer operation rate</td> </tr> <tr> <td>hash</td> <td>hash computation</td> </tr> <tr> <td>heap</td> <td>exercise memory allocation via the heap</td> </tr> <tr> <td>hot-package</td> <td>hot processor package</td> </tr> <tr> <td>interrupt</td> <td>high interrupt rate</td> </tr> <tr> <td>io-async</td> <td>asynchronous file I/O operations</td> </tr> <tr> <td>io-read</td> <td>relatively high I/O read operations</td> </tr> <tr> <td>io-therm</td> <td>I/O operations can noticeably raise I/O device temperature</td> </tr> <tr> <td>io-wait</td> <td>majority of run time is waiting on I/O to complete</td> </tr> <tr> <td>io-write</td> <td>relatively high I/O write operations</td> </tr> <tr> <td>ioport-read</td> <td>ioport read operations</td> </tr> <tr> <td>ioport-write</td> <td>ioport write operations</td> </tr> <tr> <td>ipc</td> <td>inter-process communication primitives</td> </tr> <tr> <td>kmalloc</td> <td>kernel physical contiguous memory allocation</td> </tr> <tr> <td>load-average</td> <td>high load average (typically at least 4 times more than number of stressor instances)</td> </tr> <tr> <td>lock-contention</td> <td>kernel lock contention</td> </tr> <tr> <td>maple-tree-read</td> <td>kernel maple tree read (non-overlapping data range tree)</td> </tr> <tr> <td>maple-tree-write</td> <td>kernel maple tree write (non-overlapping data range tree)</td> </tr> <tr> <td>memory-bus</td> <td>potentially heavy memory bus exercising</td> </tr> <tr> <td>memory-bound</td> <td>memory bandwidth saturation and/or cache misses</td> </tr> <tr> <td>memory-cmp</td> <td>memory comparison operations (in searching and sorting)</td> </tr> <tr> <td>memory-copy</td> <td>memory copy operations</td> </tr> <tr> <td>memory-load</td> <td>relatively heavy memory load operations</td> </tr> <tr> <td>memory-stall</td> <td>pauses in execution pipe line due to memory waits</td> </tr> <tr> <td>memory-store</td> <td>relatively heavy memory store operations</td> </tr> <tr> <td>memory-stream</td> <td>streaming memory read and/or write operations</td> </tr> <tr> <td>memory-misaligned</td> <td>memory misaligned reads/writes</td> </tr> <tr> <td>mmap-lock</td> <td>kernel memory mapping lock</td> </tr> <tr> <td>oom</td> <td>force out-of-memory failures</td> </tr> <tr> <td>page-faults-kernel</td> <td>kernel space page faults</td> </tr> <tr> <td>page-faults-major</td> <td>user space major page faults</td> </tr> <tr> <td>page-faults-minor</td> <td>user space minor page faults</td> </tr> <tr> <td>page-faults-user</td> <td>user space page faults</td> </tr> <tr> <td>power-core</td> <td>processor core high power consumption</td> </tr> <tr> <td>power-package</td> <td>processor package high power consumption</td> </tr> <tr> <td>power-uncore</td> <td>processor uncore high power consumption</td> </tr> <tr> <td>registers</td> <td>CPU registers exercising</td> </tr> <tr> <td>speculation-mispredict</td> <td>trigger CPU execution speculation misprediction</td> </tr> <tr> <td>stack</td> <td>process stack memory operations</td> </tr> <tr> <td>string</td> <td>string operations</td> </tr> <tr> <td>swap</td> <td>page swapping (swapfile) exercising</td> </tr> <tr> <td>syscall-rate</td> <td>high rate of system calls per second</td> </tr> <tr> <td>system-time</td> <td>around 90% or more execution time in kernel space</td> </tr> <tr> <td>timer</td> <td>clocks, alarms and timers exercising</td> </tr> <tr> <td>tlb</td> <td>translation lookaside buffer exercising</td> </tr> <tr> <td>tlb-flush</td> <td>translation lookaside buffer flushes</td> </tr> <tr> <td>user-time</td> <td>around 99% or more execution time in user space</td> </tr> <tr> <td>virt</td> <td>virtual machine operations</td> </tr> <tr> <td>vmalloc</td> <td>heavy vmalloc kernel memory allocation exercising</td> </tr> <tr> <td>writeback-dirty-folio</td> <td>dirty file folio pages written back to storage</td> </tr> <tr> <td>writeback-dirty-inode</td> <td>dirty file inodes written back to storage</td> </tr> </table> </dd> 
<dt><b>--exercise-library list</b></dt> 
<dd>enable stressors that exercises one or more libraries specified in the given list, for example: --exercise-library pthread,z for libpthread and libz libraries. Use the --all, --permute or --seq options to specify how to run the stessors. The libraries available are as follows:  <table> <tr> <td><b>Library</b></td> <td><b>Explanation</b></td> </tr> <tr> <td>\?</td> <td>show per stressor libraries used</td> </tr> <tr> <td>acl</td> <td>libacl (access control lists)</td> </tr> <tr> <td>aio</td> <td>libaio (asynchronous I/O)</td> </tr> <tr> <td>apparmor</td> <td>libapparmor (AppArmor)</td> </tr> <tr> <td>bsd</td> <td>libbsd (various BSD C library functions)</td> </tr> <tr> <td>crypt</td> <td>libcrypt (crypto library)</td> </tr> <tr> <td>dl</td> <td>libdl (dynamic object linking)</td> </tr> <tr> <td>egl</td> <td>libegl (vendor-neutral dispatch layer for arbitrating OpenGL API calls)</td> </tr> <tr> <td>gbm</td> <td>libgbm (generic buffer management API)</td> </tr> <tr> <td>glesv2</td> <td>libglesv2 (OpenGL ES 2.0)</td> </tr> <tr> <td>gmp</td> <td>libgmp (GNU multi-precision numbers)</td> </tr> <tr> <td>IPSec_MB</td> <td>libIPSec_MB (Intel ® Multi-Buffer Crypto for IPSec)</td> </tr> <tr> <td>jpeg</td> <td>libjpeg (JPEG image codec)</td> </tr> <tr> <td>judy</td> <td>libjudy (dynamic arrays)</td> </tr> <tr> <td>lzma</td> <td>liblzma (lzma compression/decompression)</td> </tr> <tr> <td>m</td> <td>libm (math functions)</td> </tr> <tr> <td>md</td> <td>libmd (BSD message digest)</td> </tr> <tr> <td>mpfr</td> <td>libmpfr (GNU multi-precision floating-point)</td> </tr> <tr> <td>nl</td> <td>libnl (Netlink protocol)</td> </tr> <tr> <td>pthread</td> <td>libpthread (POSIX threading)</td> </tr> <tr> <td>rt</td> <td>librt (POSIX real-time)</td> </tr> <tr> <td>sctp</td> <td>libsctp (SCTP socket interface)</td> </tr> <tr> <td>xxhash</td> <td>libxxhash (extremely fast hash)</td> </tr> <tr> <td>z</td> <td>libz (z compression/decompression)</td> </tr> </table> </dd> 
<dt><b>--exercise-syscall list</b></dt> 
<dd>enable stressors that exercises one or more system calls specified in the given list, for example: --exercise-syscall mmap,fork for the mmap and fork system calls. Using \? as the list option will show system calls used by each stressor. Use the --all, --permute or --seq options to specify how to run the stessors.</dd> 
<dt><b>--ftrace</b></dt> 
<dd>enable kernel function call tracing (Linux only). This will use the kernel debugfs ftrace mechanism to record all the kernel functions used on the system while stress-ng is running. This is only as accurate as the kernel ftrace output, so there may be some variability on the data reported.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show help.</dd> 
<dt><b>--ignite-cpu</b></dt> 
<dd>alter kernel controls to try and maximize the CPU. This requires root privilege to alter various /sys interface controls. Currently this only works for Intel P-State enabled x86 systems on Linux.</dd> 
<dt><b>--interrupts</b></dt> 
<dd>check for any system management interrupts or error interrupts that occur, for example thermal overruns, machine check exceptions, etc. Note that the interrupts are accounted for by all the concurrently running stressors, so the total count for all stressors is over accounted.</dd> 
<dt><b>--ionice-class class</b></dt> 
<dd>specify ionice class (only on Linux). Can be idle (default), besteffort, be, realtime, rt.</dd> 
<dt><b>--ionice-level level</b></dt> 
<dd>specify ionice level (only on Linux). For idle, 0 is the only possible option. For besteffort or realtime values 0 (highest priority) to 7 (lowest priority). See <a href="/docs/linux/man/1-ionice/">ionice</a>(1) for more details.</dd> 
<dt><b>--ios</b></dt> 
<dd>report I/O average read/write rates (Linux only)</dd> 
<dt><b>-I S, --iostat S</b></dt> 
<dd>every S seconds show I/O statistics on the device that stores the stress-ng temporary files. This is either the device of the current working directory or the --temp-path specified path. Currently a Linux only option. The fields output are:  <table> <tr> <td><b>Column Heading</b></td> <td><b>Explanation</b></td> </tr> <tr> <td>Inflight</td> <td>number of I/O requests that have been issued to the device driver but have not yet completed</td> </tr> <tr> <td>Rd K/s</td> <td>read rate in 1024 bytes per second</td> </tr> <tr> <td>Wr K/s</td> <td>write rate in 1024 bytes per second</td> </tr> <tr> <td>Rd/s</td> <td>reads per second</td> </tr> <tr> <td>Wr/s</td> <td>writes per second</td> </tr> </table> </dd> 
<dt><b>-j jobfile, --job jobfile</b></dt> 
<dd>run stressors using a jobfile. The jobfile is essentially a file containing stress-ng options (without the leading --) with one option per line. Lines may have comments with comment text proceeded by the # character. A simple example is as follows:</dd>
</dl>
 <pre>run sequential   # run stressors sequentially
verbose          # verbose output
metrics-brief    # show metrics at end of run
timeout 60s      # stop each stressor after 60 seconds
#
# vm stressor options:
#
vm 2             # 2 vm stressors
vm-bytes 128M    # 128 MB available memory shared by 2 vm stressors
vm-keep          # keep vm mapping
vm-populate      # populate memory
#
# memcpy stressor options:
#
memcpy 5         # 5 memcpy stressors
</pre> <p>The job file introduces the run command that specifies how to run the stressors:</p>
<p>run sequential - run stressors sequentially <br/> run parallel - run stressors together in parallel</p>
<p>Note that `run parallel' is the default.</p> <dl> 
<dt><b>--keep-files</b></dt> 
<dd>do not remove files and directories created by the stressors. This can be useful for debugging purposes. Not generally recommended as it can fill up a file system.</dd> 
<dt><b>-k, --keep-name</b></dt> 
<dd>by default, stress-ng will attempt to change the name of the stress processes according to their functionality; this option disables this and keeps the process names to be the name of the parent process, that is, stress-ng.</dd> 
<dt><b>-K, --klog-check</b></dt> 
<dd>check the kernel log for kernel error and warning messages and report these as soon as they are detected. Linux only and requires root capability to read the kernel log.</dd> 
<dt><b>--ksm</b></dt> 
<dd>enable kernel samepage merging (Linux only). This is a memory-saving de-duplication feature for merging anonymous (private) pages.</dd> 
<dt><b>--limit-as</b></dt> 
<dd>set the stressor process's maximum size of the virtual memory (address space), see rlimit(2) RLIMIT_AS. The parameter can be specified as an absolute number of bytes (e.g. 1G for 1 GB) or a percentage of the current free memory, e.g. 20%</dd> 
<dt><b>--limit-data</b></dt> 
<dd>set the stressor process's maximum size of the data segment (initialized data, uninitialized data, and heap), see rlimit(2) RLIMIT_DATA. The parameter can be specified as an absolute number of bytes (e.g. 128M for 128 MB) or a percentage of the current free memory, e.g. 5%</dd> 
<dt><b>--limit-stack</b></dt> 
<dd>set the stressor process's maximum size of the stack, see rlimit(2) RLIMIT_STACK. The parameter can be specified as an absolute number of bytes (e.g. 2M for 2 MB) or a percentage of the current free memory, e.g. 1%</dd> 
<dt><b>--log-brief</b></dt> 
<dd>by default stress-ng will report the name of the program, the message type and the process id as a prefix to all output. The --log-brief option will output messages without these fields to produce a less verbose output.</dd> 
<dt><b>-L filename, --log-file filename</b></dt> 
<dd>write messages to the specified log file, this does not replace the output from stdout, but creates a logged copy of it in the specified file. Lines of output are automatically fsync'd to the log file to try to reduce data loss.</dd> 
<dt><b>--log-lockless</b></dt> 
<dd>log messages use a lock to avoid intermingling of blocks of stressor messages, however this may cause contention when emitting a high rate of logging messages in verbose mode with many stressors are running, for example when testing CPU scaling with many processes on many CPUs. This option disables log message locking.</dd> 
<dt><b>--make-it-fail</b></dt> 
<dd>enable fault injection on stressor processes (Linux only, needs to run with root permission to write to /proc/self/make-it-fail). The appropriate Linux kernel /sys/kernel/debug fault injection sysfs interfaces need to be set in conjunction when using this option and the kernel requires fault injection to be enabled.</dd> 
<dt><b>--maximize</b></dt> 
<dd>overrides the default stressor settings and instead sets these to the maximum settings allowed. These defaults can always be overridden by the per stressor settings options if required.</dd> 
<dt><b>--max-fd N</b></dt> 
<dd>set the maximum limit on file descriptors (value or a % of system allowed maximum). By default, stress-ng can use all the available file descriptors; this option sets the limit in the range from 10 up to the maximum limit of RLIMIT_NOFILE. One can use a % setting too, e.g. 50% is half the maximum allowed file descriptors. Note that stress-ng will use about 5 of the available file descriptors so take this into consideration when using this setting.</dd> 
<dt><b>--mbind list</b></dt> 
<dd>set strict NUMA memory allocation based on the list of NUMA nodes provided; page allocations will come from the node with sufficient free memory closest to the specified node(s) where the allocation takes place. This uses the Linux <a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a>(2) call using the MPOL_BIND mode. The NUMA nodes to be used are specified by a comma separated list of nodes (0 to N − 1). One can specify a range of NUMA nodes using `-', for example: --mbind 0,2-3,6,7-11</dd> 
<dt><b>-M, --metrics</b></dt> 
<dd>output number of bogo operations in total performed by the stress processes. Note that these are <b>not a reliable metric of performance or throughput</b> and <b>have not been designed to be used for benchmarking whatsoever.</b> Some stressors have additional metrics that are more useful than bogo-ops, and these are generally more useful for observing how a system behaves when under various kinds of load.</dd>
</dl> <p>The following columns of information are output:</p>

<table> <tr> <td><b>Column Heading</b></td> <td><b>Explanation</b></td> </tr> <tr> <td>bogo ops</td> <td>number of iterations of the stressor during the run. This is a metric of how much overall &quot;work&quot; has been achieved in bogo operations. Do not use this as a reliable measure of throughput for benchmarking.</td> </tr> <tr> <td>real time (secs)</td> <td>average wall clock duration (in seconds) of the stressor. This is the total wall clock time of all the instances of that particular stressor divided by the number of these stressors being run.</td> </tr> <tr> <td>usr time (secs)</td> <td>total user time (in seconds) consumed running all the instances of the stressor.</td> </tr> <tr> <td>sys time (secs)</td> <td>total system time (in seconds) consumed running all the instances of the stressor.</td> </tr> <tr> <td>bogo ops/s (real time)</td> <td>total bogo operations per second based on wall clock run time. The wall clock time reflects the apparent run time. The more processors one has on a system the more the work load can be distributed onto these and hence the wall clock time will reduce and the bogo ops rate will increase. This is essentially the &quot;apparent&quot; bogo ops rate of the system.</td> </tr> <tr> <td>bogo ops/s (usr+sys time)</td> <td>total bogo operations per second based on cumulative user and system time. This is the real bogo ops rate of the system taking into consideration the actual time execution time of the stressor across all the processors. Generally this will decrease as one adds more concurrent stressors due to contention on cache, memory, execution units, buses and I/O devices.</td> </tr> <tr> <td>CPU used per instance (%)</td> <td>total percentage of CPU used divided by number of stressor instances. 100% is 1 full CPU. Some stressors run multiple threads so it is possible to have a figure greater than 100%.</td> </tr> <tr> <td>RSS Max (KB)</td> <td>resident set size (RSS), the portion of memory (measured in Kilobytes) occupied by a process in main memory.</td> </tr>
</table> <dl> 
<dt><b>--metrics-brief</b></dt> 
<dd>show a shorter list of stressor metrics (no CPU used per instance).</dd> 
<dt><b>--minimize</b></dt> 
<dd>overrides the default stressor settings and instead sets these to the minimum settings allowed. These defaults can always be overridden by the per stressor settings options if required.</dd> 
<dt><b>--no-madvise</b></dt> 
<dd>from version 0.02.26 stress-ng automatically calls <a href="/docs/linux/man/2-madvise/">madvise</a>(2) with random madvise advice options before each <a href="/docs/linux/man/2-mmap/">mmap</a>(2) and <a href="/docs/linux/man/2-munmap/">munmap</a>(2) call to stress the vm subsystem a little harder. The --no-advise option turns this default off.</dd> 
<dt><b>--no-madvise-opts madvice-list</b></dt> 
<dd>specifiy one or more <a href="/docs/linux/man/2-madvise/">madvise</a>(2) advice options to not use. By default, stress-ng enables all the available madvise advice options for randomly selecting one before each <a href="/docs/linux/man/2-mmap/">mmap</a>(2) and <a href="/docs/linux/man/2-munmap/">munmap</a>(2) call., this option allow one or more of these to be disabled. Available advice options (depending on system) are as follows: cold, dodump, dofork, dontdump, dontfork, dontneed, free, hugepage, mergeable, nohugepage, normal, pageout, populate-read, populate-write, random, sequential, unmergeable and willneed.</dd> 
<dt><b>--no-oom-adjust</b></dt> 
<dd>disable any form of out-of-memory score adjustments, keep the system defaults. Normally stress-ng will adjust the out-of-memory scores on stressors to try to create more memory pressure. This option disables the adjustments.</dd> 
<dt><b>--no-rand-seed</b></dt> 
<dd>Do not seed the stress-ng pseudo-random number generator with a quasi random start seed, but instead seed it with constant values. This forces tests to run each time using the same start conditions which can be useful when one requires reproducible stress tests.</dd> 
<dt><b>--oom-avoid</b></dt> 
<dd>Attempt to avoid out-of-memory conditions that can lead to the Out-of-Memory (OOM) killer terminating stressors. This checks for low memory scenarios and swapping before making memory allocations and hence adds some overhead to the stressors and will slow down stressor allocation speeds.</dd> 
<dt><b>--oom-avoid-bytes N</b></dt> 
<dd>Specify a low memory threshold to avoid making any further memory allocations. The parameter can be specified as an absolute number of bytes (e.g. 2M for 2 MB) or a percentage of the current free memory, e.g. 5% (the default is 2.5%). This option implicitly enables --oom-avoid. The option allows the system to have enough free memory to try to avoid the out-of-memory killer terminating processes.</dd> 
<dt><b>--oom-no-child</b></dt> 
<dd>Disable running stressor as a child process with a parent that checks for Out-of-Memory (OOM) issues. This reduces additional child process overhead but indirectly also disables respawning of OOM'd stressors, OOM detection and may lead to bogo-op verification errors.</dd> 
<dt><b>-O, --oomable</b></dt> 
<dd>Do not respawn a stressor if it gets killed by the Out-of-Memory (OOM) killer. The default behaviour is to restart a new instance of a stressor if the kernel OOM killer terminates the process. This option disables this default behaviour.</dd> 
<dt><b>--page-in</b></dt> 
<dd>touch allocated pages that are not in core, forcing them to be paged back in. This is a useful option to force all the allocated pages to be paged in when using the bigheap, mmap and vm stressors. It will severely degrade performance when the memory in the system is less than the allocated buffer sizes. This uses <a href="/docs/linux/man/2-mincore/">mincore</a>(2) to determine the pages that are not in core and hence need touching to page them back in.</dd> 
<dt><b>--pathological</b></dt> 
<dd>enable stressors that are known to hang systems. Some stressors can rapidly consume resources that may hang a system, or perform actions that can lock a system up or cause it to reboot. These stressors are not enabled by default, this option enables them, but you probably don't want to do this. You have been warned. This option applies to the stressors: bad-ioctl, bind-mount, cpu-online, mlockmany, oom-pipe, smi, sysinval and watchdog.</dd> 
<dt><b>--pause T</b></dt> 
<dd>pause T seconds between each stressor. This is useful for allowing systems to cool down between each stressor invocation. By default this option is disabled.</dd> 
<dt><b>--perf</b></dt> 
<dd>measure processor and system activity using perf events. Linux only and caveat emptor, according to <a href="/docs/linux/man/2-perf_event_open/">perf_event_open</a>(2): &quot;Always double-check your results! Various generalized events have had wrong values&quot;. Note that with Linux 4.7 one needs to have CAP_SYS_ADMIN capabilities for this option to work, or adjust /proc/sys/kernel/perf_event_paranoid to below 2 to use this without CAP_SYS_ADMIN.</dd> 
<dt><b>--permute N</b></dt> 
<dd>run all permutations of the selected stressors with N instances of the permutated stressors per run. If N is less than zero, then the number of CPUs online is used for the number of instances. If N is zero, then the number of configured CPUs in the system is used. Specifying N as a percentage will select the percentage of configured CPUs (truncated down to nearest whole number). This will perform multiple runs with all the permutations of the stressors up to 2↑20 permutations. Use this in conjunction with the --with or --class option to specify the stressors to permute.</dd> 
<dt><b>--progress</b></dt> 
<dd>display the run progress when running stressors with the --sequential option.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>do not show any output.</dd> 
<dt><b>-r N, --random N</b></dt> 
<dd>start N random stress workers. If N is 0, then the number of configured processors is used for N.</dd> 
<dt><b>--randprocname</b></dt> 
<dd>enable random stressor process name generation. This scrambles the stressor process names to try to confuse process monitoring and potential smart process scheduling that uses process names to make system tuning changes.</dd> 
<dt><b>--rapl</b></dt> 
<dd>Report the Running Average Power Limit (RAPL) energy measurements of stressor instances. Currently Linux and x86 only, requires root access rights to read RAPL kernel interfaces. Note that the RAPL domains supported may vary between devices.</dd> 
<dt><b>--raplstat S</b></dt> 
<dd>every S seconds show RAPL energy measurements. Currently Linux and x86 only, requires root access rights to read RAPL kernel interfaces.</dd> 
<dt><b>--resctrl p1[,p2,..,pn],s1[,s2..,sm]</b></dt> 
<dd>specify resource control cache partitions and apply to stressor instances (ARM MPAM only)</dd>
<dd>p1..pn are a list of 1 to n cache partitioning definitions, where p1..pn are of the form:</dd> 
 
<dd>pN=node[:cachelevel]:hexbitmask:bandwidth</dd> 
 
<dd>where:</dd></dl>
<p>• pN is the partition definition name where N is a number, e.g. p1
<br/>
• node specifies cluster node of CPUs to use
<br/>
• cachelevel specifies the cache level to use (optional, the default is the MPAM default L3 level)
<br/>
• hexbitmask is a hexadecimal bitmask specifying cache portions to use
<br/>
• bandwidth is the bandwidth to use, for MPAM this is % utilization 1..100</p>
<dl> 
 
<dd>for example: p1=1:L3:fff:50</dd> 
 
<dd>s1..sm are a list of 1 to m of stressor instances that apply these cache partitioning settings of the form:</dd> 
 
<dd>stressor-name=stressor-instances@pN</dd> 
 
<dd>where:</dd>
</dl>
<p>• stressor-name is the name of a stressor
<br/>
• stressor-instances is a list of instances where cache partitioning setting pN is applied.
<br/>
• pN specifies the cache partition pN</p>
<dl> 
 
<dd>the following example applies resctrl partition p1 to the matrix stressor on instances 0, 1, 5, 8, 12, 13 and 14:</dd> 
 
<dd>matrix=0-1,5,8,12-14@p1</dd> 
 
<dd>The following example specifies two resctrl partitions, p1 uses cluster node 1, L3 cache, uses the first 3 cache portions and sets this to 10% utilisation. p2 uses cluster 1, the default L3 cache, all cache portions except the first 32 and sets this to 90% utilisation. The 3 stream stressor instances are run where stream stressor instances 0 to 1 use p1, and instance 2 uses p2.</dd>
</dl> 
<pre>sudo stress-ng --resctrl p1=1:l3:7:10,p2=1:ff8:90,\
stream=0-1@p1,stream=2@p2 --stream 3
</pre>
<p>Note that invalid resctrl parameters applied to the resctrl sysfs will generate EINVAL errors. They are not sanity checked during option parsing as these can only be determined at the time they are applied.</p> <dl> 
<dt><b>--sched scheduler</b></dt> 
<dd>select the named scheduler (only on Linux). To see the list of available schedulers use: stress-ng --sched which</dd> 
<dt><b>--sched-prio prio</b></dt> 
<dd>select the scheduler priority level (only on Linux). If the scheduler does not support this then the default priority level of 0 is chosen.</dd> 
<dt><b>--sched-period period</b></dt> 
<dd>select the period parameter for deadline scheduler (only on Linux). The default value is 0 (in nanoseconds).</dd> 
<dt><b>--sched-runtime runtime</b></dt> 
<dd>select the runtime parameter for deadline scheduler (only on Linux). The default value is 99999 (in nanoseconds).</dd> 
<dt><b>--sched-deadline deadline</b></dt> 
<dd>select the deadline parameter for deadline scheduler (only on Linux). The default value is 100000 (in nanoseconds).</dd> 
<dt><b>--sched-reclaim</b></dt> 
<dd>use CPU bandwidth reclaim feature for deadline scheduler (only on Linux).</dd> 
<dt><b>--seed N</b></dt> 
<dd>set the random number to generate a seed with a 64 bit value. Allows stressors to use the same random number generator sequences on each invocation.</dd> 
<dt><b>--settings</b></dt> 
<dd>show the various option settings.</dd> 
<dt><b>--sequential N</b></dt> 
<dd>sequentially run all the stressors one by one for a default of 60 seconds. The number of instances of each of the individual stressors to be started is N. If N is less than zero, then the number of CPUs online is used for the number of instances. If N is zero, then the number of CPUs in the system is used. Specifying N as a percentage will select the percentage of configured CPUs (truncated down to nearest whole number).</dd>
</dl> <h2>OPTIONS</h2>
<p>Use the --timeout option to specify the duration to run each stressor.</p>
<dl> 
<dt><b>--skip-silent</b></dt> 
<dd>silence messages that report that a stressor has been skipped because it requires features not supported by the system, such as unimplemented system calls, missing resources or processor specific features.</dd> 
<dt><b>--smart</b></dt> 
<dd>scan the block devices for changes S.M.A.R.T. statistics (Linux only). This requires root privileges to read the Self-Monitoring, Analysis and Reporting Technology data from all block devices and will report any changes in the statistics. One caveat is that device manufacturers provide different sets of data, the exact meaning of the data can be vague and the data may be inaccurate.</dd> 
<dt><b>--sn</b></dt> 
<dd>use scientific notation (e.g. 2.412e+01) for metrics.</dd> 
<dt><b>--status N</b></dt> 
<dd>report every N seconds the number of running, exiting, reaped and failed stressors, number of stressors that received SIGARLM termination signal as well as the current run duration.</dd> 
<dt><b>--stderr</b></dt> 
<dd>write messages to stderr. With version 0.15.08 output is written to stdout, previously due to a historical oversight output went to stderr. This option allows one to revert to the pre-0.15.08 behaviour.</dd> 
<dt><b>--stdout</b></dt> 
<dd>all output goes to stdout. This is the new default for version 0.15.08. Use the --stderr option for the original behaviour.</dd> 
<dt><b>--stressor-time</b></dt> 
<dd>(requires -v flag) log as debug the start and finish run times of each stressor instance, logged in the format: stressor [start|finish] HR:MN:SS.HS YYYY:MM:DD where HR is hours, MN is minutes, SS is seconds, HS is hundredths of seconds, YYYY is years, MM is months, DD is day of the month. If localtime(2) is not supported the time is logged as seconds past the Epoch.</dd> 
<dt><b>--stressors</b></dt> 
<dd>output the names of the available stressors.</dd> 
<dt><b>--sync-start</b></dt> 
<dd>synchronize start, wait for stressors to be created and start all stressors once they are all in a ready to run state.</dd> 
<dt><b>--syslog</b></dt> 
<dd>log output (except for verbose -v messages) to the syslog.</dd> 
<dt><b>--taskset list</b></dt> 
<dd>set CPU affinity based on the list of CPUs provided; stress-ng is bound to just use these CPUs (for systems that provide <a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a>(2)). The CPUs to be used are specified by a comma separated list of CPU (0 to N − 1). One can specify a range of CPUs using `-', for example: --taskset 0,2-3,6,7-11 or the following keywords:  <table> <tr> <td><b>Keyword</b></td> <td><b>Description</b></td> </tr> <tr> <td>even</td> <td>even numbered CPUs</td> </tr> <tr> <td>odd</td> <td>odd numbered CPUs</td> </tr> <tr> <td>all</td> <td>all CPUs</td> </tr> <tr> <td>random</td> <td>random selection of CPUs</td> </tr> <tr> <td>packageN</td> <td>CPUs in package N as specified by /sys/devices/system/cpu/cpu*/topology/package_cpus_list</td> </tr> <tr> <td>clusterN</td> <td>CPUs in package N as specified by /sys/devices/system/cpu/cpu*/topology/cluster_cpus_list</td> </tr> <tr> <td>dieN</td> <td>CPUs in package N as specified by /sys/devices/system/cpu/cpu*/topology/die_cpus_list</td> </tr> <tr> <td>coreN</td> <td>CPUs in package N as specified by /sys/devices/system/cpu/cpu*/topology/core_cpus_list</td> </tr> </table> </dd> 
<dt><b>--taskset-random</b></dt> 
<dd>randomly change stressor CPU affinity at five times the clock tick rate (if defined) or at 400Hz while waiting for stressors to complete.</dd> 
<dt><b>--temp-path path</b></dt> 
<dd>specify a path for stress-ng temporary directories and temporary files; the default path is the current working directory. This path must have read and write access for the stress-ng stress processes.</dd> 
<dt><b>--thermalstat S</b></dt> 
<dd>every S seconds show CPU and thermal load statistics. This option shows average CPU frequency in GHz (average of online-CPUs), the minimum CPU frequency, the maximum CPU frequency, load averages (1 minute, 5 minute and 15 minutes) and available thermal zone temperatures in degrees Centigrade.</dd> 
<dt><b>--thrash</b></dt> 
<dd>This can only be used when running on Linux and with root privilege. This option starts a background thrasher process that works through all the processes on a system and tries to page-in as many pages in the processes as possible. It also periodically drops the page cache, frees reclaimable slab objects and pagecache as well as assigning pages to different NUMA nodes. This will cause a considerable amount of thrashing of swap on an over-committed system.</dd> 
<dt><b>-t N, --timeout T</b></dt> 
<dd>run each stress test for at least T seconds. One can also specify the units of time in seconds, minutes, hours, days or years with the suffix s, m, h, d or y. Each stressor will be sent a SIGALRM signal at the timeout time, however if the stress test is swapped out, in an uninterruptible system call or performing clean up (such as removing hundreds of test file) it may take a while to finally terminate. A 0 timeout will run stress-ng forever with no timeout. The default timeout is 24 hours.</dd> 
<dt><b>--timer-slack N</b></dt> 
<dd>adjust the per process timer slack to N nanoseconds (Linux only). Increasing the timer slack allows the kernel to coalesce timer events by adding some fuzziness to timer expiration times and hence reduce wakeups. Conversely, decreasing the timer slack will increase wakeups. A value of 0 for the timer-slack will set the system default of 50000 nanoseconds.</dd> 
<dt><b>--times</b></dt> 
<dd>show the cumulative user and system times of all the child processes at the end of the stress run. The percentage of utilisation of available CPU time is also calculated from the number of on-line CPUs in the system.</dd> 
<dt><b>--timestamp</b></dt> 
<dd>add a timestamp in hours, minutes, seconds and hundredths of a second to the log output.</dd> 
<dt><b>--tz</b></dt> 
<dd>collect temperatures from the available thermal zones on the machine (Linux only). Some devices may have one or more thermal zones, whereas others may have none.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>show all debug, warnings and normal information output.</dd> 
<dt><b>--verify</b></dt> 
<dd>verify results when a test is run. This is not available on all tests. This will sanity check the computations or memory contents from a test run and report with the `fail' tag failures that are detected.</dd> 
<dt><b>--verifiable</b></dt> 
<dd>print the names of stressors that can be verified with the --verify option.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>show version of stress-ng, version of toolchain used to build stress-ng and system information.</dd> 
<dt><b>--vmstat S</b></dt> 
<dd>every S seconds show statistics about processes, memory, paging, block I/O, interrupts, context switches, disks and CPU activity. The output is similar to the output from the <a href="/docs/linux/man/8-vmstat/">vmstat</a>(8) utility. Not fully supported on various UNIX systems.</dd> 
<dt><b>--vmstat-units [ k | m | g | t | p | e ]</b></dt> 
<dd>specify vmstat memory units in terms of kilobytes (k), megabytes (m), gigabytes (g), terabytes (t), petabytes (p) or exabytes (e). The default is in kilobytes.</dd> 
<dt><b>-w, --with list</b></dt> 
<dd>specify stressors to run when using the --all, --seq or --permute options. For example to run 5 instances of the cpu, hash, nop and vm stressors one after another (sequentially) for 1 minute per stressor use:</dd>
</dl>

<pre>stress-ng --seq 5 --with cpu,hash,nop,vm --timeout 1m
</pre><dl> 
<dt><b>-x, --exclude list</b></dt> 
<dd>specify a list of one or more stressors to exclude (that is, do not run them). This is useful to exclude specific stressors when one selects many stressors to run using the --class option, --sequential, --all and --random options. Example, run the CPU class stressors concurrently and exclude the numa and search stressors:</dd>
</dl>

<pre>stress-ng --class cpu --all 1 -x numa,bsearch,hsearch,lsearch
</pre><dl> 
<dt><b>-Y, --yaml filename</b></dt> 
<dd>output gathered statistics to a YAML formatted file named `filename'.  </dd>
</dl>
<p><b>Stressor specific options:</b></p>
<dl> 
<dt><b>Access stressor</b></dt> 

</dl> <dl> 
<dt><b>--access N</b></dt> 
<dd>start N workers that work through various settings of file mode bits (read, write, execute) for the file owner and check if the user permissions of the file using <a href="/docs/linux/man/2-access/">access</a>(2) and <a href="/docs/linux/man/2-faccessat/">faccessat</a>(2) are sane.</dd> 
<dt><b>--access-ops N</b></dt> 
<dd>stop access workers after N bogo access sanity checks.</dd>
</dl> <dl> 
<dt><b>Process accounting stressor</b></dt> 

</dl> <dl> 
<dt><b>--acct N</b></dt> 
<dd>start N workers that exercise the <a href="/docs/linux/man/2-acct/">acct</a>(2) accounting interface. An accounting file is opened and a child process is created and exited with the accounting data being read and sanity checked. The accounting file is limited to a maximum of 16MB in size. Linux only and requires CAP_SYS_PACCT capabilities.</dd> 
<dt><b>--acct-ops N</b></dt> 
<dd>stop after N bogo accounting records are read.</dd>
</dl> <dl> 
<dt><b>POSIX Access Control List stressor</b></dt> 

</dl> <dl> 
<dt><b>--acl N</b></dt> 
<dd>start N workers that exercise permutations of ACL access permission settings on user, group and other tags.</dd> 
<dt><b>--acl-rand</b></dt> 
<dd>randomize (by shuffling) the order of the ACL access permissions before exercising ACLs.</dd> 
<dt><b>--acl-ops N</b></dt> 
<dd>stop acl workers after N bogo acl settings have been set.</dd>
</dl> <dl> 
<dt><b>Affinity stressor</b></dt> 

</dl> <dl> 
<dt><b>--affinity N</b></dt> 
<dd>start N workers that run 16 processes that rapidly change CPU affinity (for systems that provide <a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a>(2)). Rapidly switching CPU affinity can contribute to poor cache behaviour and high context switch rate.</dd> 
<dt><b>--affinity-delay N</b></dt> 
<dd>delay for N nanoseconds before changing affinity to the next CPU. The delay will spin on CPU scheduling yield operations for N nanoseconds before the process is moved to another CPU. The default is 0 nanosconds.</dd> 
<dt><b>--affinity-ops N</b></dt> 
<dd>stop affinity workers after N bogo affinity operations.</dd> 
<dt><b>--affinity-pin</b></dt> 
<dd>pin all the 16 per stressor processes to a CPU. All 16 processes follow the CPU chosen by the main parent stressor, forcing heavy per CPU loading.</dd> 
<dt><b>--affinity-procs N</b></dt> 
<dd>specify number of processes per affinity instance to run, the range is 2 to 1024 with a default of 16.</dd> 
<dt><b>--affinity-rand</b></dt> 
<dd>switch CPU affinity randomly rather than the default of sequentially.</dd> 
<dt><b>--affinity-sleep N</b></dt> 
<dd>sleep for N nanoseconds before changing affinity to the next CPU.</dd>
</dl> <dl> 
<dt><b>Kernel crypto AF_ALG API stressor</b></dt> 

</dl> <dl> 
<dt><b>--af-alg N</b></dt> 
<dd>start N workers that exercise the AF_ALG socket domain by hashing and encrypting various sized random messages. This exercises the available hashes, ciphers, rng and aead crypto engines in the Linux kernel.</dd> 
<dt><b>--af-alg-dump</b></dt> 
<dd>dump the internal list representing cryptographic algorithms parsed from the /proc/crypto file to standard output (stdout).</dd> 
<dt><b>--af-alg-ops N</b></dt> 
<dd>stop af-alg workers after N AF_ALG messages are hashed.</dd> 
<dt><b>--af-alg-type [ all | ahash | shash | skcipher | rng | aead ]</b></dt> 
<dd>specify crypto type, `all' defaults to using all the types.</dd>
</dl> <dl> 
<dt><b>Asynchronous I/O stressor (POSIX AIO)</b></dt> 

</dl> <dl> 
<dt><b>--aio N</b></dt> 
<dd>start N workers that issue multiple small asynchronous I/O writes and reads on a relatively small temporary file using the POSIX aio interface. This will just hit the file system cache and soak up a lot of user and kernel time in issuing and handling I/O requests. By default, each worker process will handle 16 concurrent I/O requests.</dd> 
<dt><b>--aio-ops N</b></dt> 
<dd>stop POSIX asynchronous I/O workers after N bogo asynchronous I/O requests.</dd> 
<dt><b>--aio-requests N</b></dt> 
<dd>specify the number of POSIX asynchronous I/O requests each worker should issue, the default is 16; 1 to 4096 are allowed.</dd>
</dl> <dl> 
<dt><b>Asynchronous I/O stressor (Linux AIO)</b></dt> 

</dl> <dl> 
<dt><b>--aiol N</b></dt> 
<dd>start N workers that issue multiple 4 K random asynchronous I/O writes using the Linux aio system calls <a href="/docs/linux/man/2-io_setup/">io_setup</a>(2), <a href="/docs/linux/man/2-io_submit/">io_submit</a>(2), <a href="/docs/linux/man/2-io_getevents/">io_getevents</a>(2) and <a href="/docs/linux/man/2-io_destroy/">io_destroy</a>(2). By default, each worker process will handle 16 concurrent I/O requests.</dd> 
<dt><b>--aiol-ops N</b></dt> 
<dd>stop Linux asynchronous I/O workers after N bogo asynchronous I/O requests.</dd> 
<dt><b>--aiol-requests N</b></dt> 
<dd>specify the number of Linux asynchronous I/O requests each worker should issue, the default is 16; 1 to 4096 are allowed.</dd>
</dl> <dl> 
<dt><b>Alarm stressor</b></dt> 

</dl> <dl> 
<dt><b>--alarm N</b></dt> 
<dd>start N workers that exercise <a href="/docs/linux/man/2-alarm/">alarm</a>(2) with MAXINT, 0 and random alarm and sleep delays that get prematurely interrupted. Before each alarm is scheduled any previous pending alarms are cancelled with zero second alarm calls.</dd> 
<dt><b>--alarm-ops N</b></dt> 
<dd>stop after N alarm bogo operations.</dd>
</dl> <dl> 
<dt><b>AppArmor stressor</b></dt> 

</dl> <dl> 
<dt><b>--apparmor N</b></dt> 
<dd>start N workers that exercise various parts of the AppArmor interface. Currently one needs root permission to run this particular test. Only available on Linux systems with AppArmor support and requires the CAP_MAC_ADMIN capability.</dd> 
<dt><b>--apparmor-ops</b></dt> 
<dd>stop the AppArmor workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>Atomic stressor</b></dt> 

</dl> <dl> 
<dt><b>--atomic N</b></dt> 
<dd>start N workers that exercise various GCC __atomic_*() built in operations on 8, 16, 32 and 64 bit integers that are shared among the N workers. This stressor is only available for builds using GCC 4.7.4 or higher. The stressor forces many front end cache stalls and cache references. Note that 32 bit systems do not currently exercise 64 bit integers.</dd> 
<dt><b>--atomic-ops N</b></dt> 
<dd>stop the atomic workers after N bogo atomic operations.</dd>
</dl> <dl> 
<dt><b>Bad alternative stack stressor</b></dt> 

</dl> <dl> 
<dt><b>--bad-altstack N</b></dt> 
<dd>start N workers that create broken alternative signal stacks for SIGSEGV and SIGBUS handling that in turn create secondary SIGSEGV/SIGBUS errors. A variety of randomly selected nefarious methods are used to create the stacks:</dd>
</dl>
 <ul> <li>Unmapping the alternative signal stack, before triggering the signal handling.</li> <li>Changing the alternative signal stack to just being read only, write only, execute only.</li> <li>Using a NULL alternative signal stack.</li> <li>Using the signal handler object as the alternative signal stack.</li> <li>Unmapping the alternative signal stack during execution of the signal handler.</li> <li>Using a read-only text segment for the alternative signal stack.</li> <li>Using an undersized alternative signal stack.</li> <li>Using the VDSO as an alternative signal stack.</li> <li>Using an alternative stack mapped onto /dev/zero.</li> <li>Using an alternative stack mapped to a zero sized temporary file to generate a SIGBUS error.</li>
</ul> <dl> 
<dt><b>--bad-altstack-ops N</b></dt> 
<dd>stop the bad alternative stack stressors after N SIGSEGV bogo operations.</dd>
</dl> <dl> 
<dt><b>Bad ioctl stressor</b></dt> 

</dl> <dl> 
<dt><b>--bad-ioctl N</b></dt> 
<dd>start N workers that perform a range of illegal bad read <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls (using _IOR) and write ioctls (using _IOR with PROT_NONE mapped pages) across the device drivers. This exercises page size, 64 bit, 32 bit, 16 bit and 8 bit reads as well as NULL addresses, non-readable pages and PROT_NONE mapped pages. Currently only for Linux and requires the --pathological option.</dd> 
<dt><b>--bad-ioctl-alldev</b></dt> 
<dd>exercise ioctl calls on all devices; the default is just to exercise the first occurrence of a device (e.g. /dev/i2c-0), this option will exercise all devices (e.g. /dev/i2c-*) and hence will take far more time to work through all the devices.</dd> 
<dt><b>--bad-ioctl-method [ inc | random | random-inc | stride ]</b></dt> 
<dd>select the method of changing the ioctl command (number, type) tuple per iteration, the default is random-inc. Available bad-ioctl methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>inc</td> <td>increment ioctl command by 1</td> </tr> <tr> <td>random</td> <td>use a random ioctl command</td> </tr> <tr> <td>random-inc</td> <td>increment ioctl command by a random value</td> </tr> <tr> <td>random-stride</td> <td>increment ioctl command number by 1 and decrement command type by 3</td> </tr> </table> </dd> 
<dt><b>--bad-ioctl-ops N</b></dt> 
<dd>stop the bad ioctl stressors after N bogo ioctl operations.</dd>
</dl> <dl> 
<dt><b>Bessel functions</b></dt> 

</dl> <dl> 
<dt><b>--besselmath N</b></dt> 
<dd>start N workers that exercise various Bessel functions. Results are sanity checked to ensure no variation occurs after each round of 10000 computations.</dd> 
<dt><b>--besselmath-ops N</b></dt> 
<dd>stop after N bessel bogo-operation loops.</dd> 
<dt><b>--besselmath-method method</b></dt> 
<dd>specify a Bessel function to exercise. Available bessel stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below Bessel functions methods</td> </tr> <tr> <td>j0</td> <td>double precision Bessel function of the first kind of order 0</td> </tr> <tr> <td>j1</td> <td>double precision Bessel function of the first kind of order 1</td> </tr> <tr> <td>jn</td> <td>double precision Bessel function of the first kind of order n (where n = 5 for this test)</td> </tr> <tr> <td>j0f</td> <td>float precision Bessel function of the first kind of order 0</td> </tr> <tr> <td>j1f</td> <td>float precision Bessel function of the first kind of order 1</td> </tr> <tr> <td>jnf</td> <td>float precision Bessel function of the first kind of order n (where n = 5 for this test)</td> </tr> <tr> <td>j0l</td> <td>long double precision Bessel function of the first kind of order 0</td> </tr> <tr> <td>j1l</td> <td>long double precision Bessel function of the first kind of order 1</td> </tr> <tr> <td>jnl</td> <td>long double precision Bessel function of the first kind of order n (where n = 5 for this test)</td> </tr> <tr> <td>y0</td> <td>double precision Bessel function of the second kind of order 0</td> </tr> <tr> <td>y1</td> <td>double precision Bessel function of the second kind of order 1</td> </tr> <tr> <td>yn</td> <td>double precision Bessel function of the second kind of order n (where n = 5 for this test)</td> </tr> <tr> <td>y0f</td> <td>float precision Bessel function of the second kind of order 0</td> </tr> <tr> <td>y1f</td> <td>float precision Bessel function of the second kind of order 1</td> </tr> <tr> <td>ynf</td> <td>float precision Bessel function of the second kind of order n (where n = 5 for this test)</td> </tr> <tr> <td>y0l</td> <td>long double precision Bessel function of the second kind of order 0</td> </tr> <tr> <td>y1l</td> <td>long double precision Bessel function of the second kind of order 1</td> </tr> <tr> <td>ynl</td> <td>long double precision Bessel function of the second kind of order n (where n = 5 for this test)</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>Big heap stressor</b></dt> 

</dl> <dl> 
<dt><b>-B N, --bigheap N</b></dt> 
<dd>start N workers that grow their heaps by reallocating memory. If the out of memory killer (OOM) on Linux kills the worker or the allocation fails then the allocating process starts all over again. Note that the OOM adjustment for the worker is set so that the OOM killer will treat these workers as the first candidate processes to kill.</dd> 
<dt><b>--bigheap-bytes N</b></dt> 
<dd>maximum heap growth as N bytes per bigheap worker. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--bigheap-growth N</b></dt> 
<dd>specify the amount of memory to grow heap by per iteration. Size can be from 4 K to 64 MB. The default is 64 K.</dd> 
<dt><b>--bigheap-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) future allocated pages into memory causing more memory pressure. If mlock(MCL_FUTURE) is implemented then this will stop newly allocated pages from being swapped out.</dd> 
<dt><b>--bigheap-ops N</b></dt> 
<dd>stop the big heap workers after N bogo allocation operations are completed.</dd>
</dl> <dl> 
<dt><b>Binderfs stressor</b></dt> 

</dl> <dl> 
<dt><b>--binderfs N</b></dt> 
<dd>start N workers that mount, exercise and unmount binderfs. The binder control device is exercised with 256 sequential BINDER_CTL_ADD <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls per loop.</dd> 
<dt><b>--binderfs-ops N</b></dt> 
<dd>stop after N binderfs cycles.</dd>
</dl> <dl> 
<dt><b>Bind mount stressor</b></dt> 

</dl> <dl> 
<dt><b>--bind-mount N</b></dt> 
<dd>start N workers that repeatedly bind mount /bin to a temporary path. This can consume resources rapidly. Do not use this stressor unless you want to risk hanging your machine. Requires the CAP_SYS_ADMIN capability.</dd> 
<dt><b>--bind-mount-ops N</b></dt> 
<dd>stop after N bind mount bogo operations.</dd>
</dl> <dl> 
<dt><b>Bitonic sort stressor</b></dt> 

</dl> <dl> 
<dt><b>--bitonicsort N</b></dt> 
<dd>start N workers that sort 32 bit integers using bitonic sort.</dd> 
<dt><b>--bitonicsort-ops N</b></dt> 
<dd>stop bitonic sort stress workers after N bogo bitonic sorts.</dd> 
<dt><b>--bitonicsort-size N</b></dt> 
<dd>specify number of 32 bit integers to sort, default is 262144 (256 × 1024).</dd>
</dl> <dl> 
<dt><b>Bit manipulation operations</b></dt> 

</dl> <dl> 
<dt><b>--bitops N</b></dt> 
<dd>start N workers that perform various calculations using 32 bit integer manipulation operations. Many of these are derived from the Stanford &quot;Bit Twiddling Hacks&quot; (Sean Eron Anderson) and Hacker's Delight (Henry S. Warren, Jr.)</dd> 
<dt><b>--bitops-ops N</b></dt> 
<dd>stop after N bitop operations.</dd> 
<dt><b>--bitops-method method</b></dt> 
<dd>specify bitops stress method. By default, all the bitops stress methods are exercised sequentially, however one can specify just one method to be used if required. Available bitops stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below bitops stress methods.</td> </tr> <tr> <td>abs</td> <td>calculate the absolute value of a 32 bit signed integer. Computed two different ways, one with masking and addition, one with masking and subtraction.</td> </tr> <tr> <td>bswap</td> <td>swap bytes in a 32 bit unsigned integer. Computed 3 ways, two with byte shifting and one using a builtin intrinsic. Some optimisers may convert these into a single bswap operation.</td> </tr> <tr> <td>countbits</td> <td>count the number of bits set to 1 in a 32 bit unsigned integer. Computed six different ways, two with bit counting, one with 64 bit multiplication, one with parallelised masking and shifting, one using triple masking and shifts, one using a builtin popcount function.</td> </tr> <tr> <td>clz</td> <td>count the number of leading zero bits in a 32 bit unsigned integer. Computed four different ways, one with bit counting, one with log2 shifting, one using a builtin popcount function, one using a builtin clz function,</td> </tr> <tr> <td>ctz</td> <td>count the number of trailing zero bits in a 32 bit unsigned integer. Computed five different ways, one with bit counting, one using masking and shifting, one using the masking and ternary operator Gaudet method, one using a builtin clz function, one using a builtin popcount function.</td> </tr> <tr> <td>cmp</td> <td>compare two 32 bit unsigned integers with comparison results of −1, 0, 1 for less than, equal or greater than. Computed 3 ways, one using simple comparisons, two using comparisons and subtraction.</td> </tr> <tr> <td>log2</td> <td>calculate log base 2 of a 32 bit unsigned integer. Computed four ways, one using bit counting, one using masking and shifting and branching, one using masking and shifting with no branching, one using shifting and bitwise or'ing.</td> </tr> <tr> <td>max</td> <td>find the maximum of two 32 bit unsigned integers without a temporary variable. Computed two ways, one using xor'ing and masking, one using the ternary operator.</td> </tr> <tr> <td>min</td> <td>find the minimum of two 32 bit unsigned integers without a temporary variable. Computed two ways, one using xor'ing and masking, one using the ternary operator.</td> </tr> <tr> <td>parity</td> <td>compute the parity of a 32 bit unsigned integer. Computed five ways, two using bit counting, one using multiplication, shifting and xor'ing, one using shifting and xor'ing, one using a builtin parity function.</td> </tr> <tr> <td>pwr2</td> <td>determine if a 32 bit unsigned integer is a power of 2. Computed using bit counting and with a mask of value − 1.</td> </tr> <tr> <td>rnddnpwr2</td> <td>find the nearest power of 2 of a 32 bit unsigned integer, rounded down. Computed three ways, one using bit counting and shifting, one using shifting and or'ing, one using a shift and the builtin ctz function.</td> </tr> <tr> <td>rnduppwr2</td> <td>find the nearest power of 2 of a 32 bit unsigned integer, rounded up. Computed three ways, one using bit counting and shifting, one using shifting and or'ing, one using a shift and the builtin ctz function.</td> </tr> <tr> <td>reverse</td> <td>reverse the bits of a 32 bit unsigned integer. Computed six ways, one using bit shifting loop, one using bit shifting and mask loop, one using parallelised masking and shifting, one using 64 bit multiplication, one using 32 bit multiplication, one using the builtin bitreverse32 function.</td> </tr> <tr> <td>sign</td> <td>calculate the sign of a 32 bit signed integer. Computed two ways, one using a branchless less than zero operator, one using sign bit shifting and negation.</td> </tr> <tr> <td>swap</td> <td>swap two 32 bit signed integers without a temporary variable. Computed two ways, one using subtraction and addition, one using xor'ing.</td> </tr> <tr> <td>zerobyte</td> <td>determine of a 32 bit unsigned integer contains one or more zero bytes. Computed two ways, one with per byte zero checking, one using bit masking.</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>Branch stressor</b></dt> 

</dl> <dl> 
<dt><b>--branch N</b></dt> 
<dd>start N workers that randomly branch to 1024 randomly selected locations and hence exercise the CPU branch prediction logic.</dd> 
<dt><b>--branch-jumps [ 64 | 128 | 256 | 512 | 1024 | 2048 ]</b></dt> 
<dd>specify maximum number of jump tagrgets to use. Larger values increase the potential for higher branch miss rates.</dd> 
<dt><b>--branch-ops N</b></dt> 
<dd>stop the branch stressors after N × 1024 branches</dd>
</dl> <dl> 
<dt><b>Brk stressor</b></dt> 

</dl> <dl> 
<dt><b>--brk N</b></dt> 
<dd>start N workers that grow the data segment by one page at a time using multiple <a href="/docs/linux/man/2-brk/">brk</a>(2) calls. Each successfully allocated new page is touched to ensure it is resident in memory. If an out of memory condition occurs then the test will reset the data segment to the point before it started and repeat the data segment resizing over again. The process adjusts the out of memory setting so that it may be killed by the out of memory (OOM) killer before other processes. If it is killed by the OOM killer then it will be automatically restarted by a monitoring parent process.</dd> 
<dt><b>--brk-bytes N</b></dt> 
<dd>maximum brk growth as N bytes per brk worker. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--brk-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) future brk pages into memory causing more memory pressure. If mlock(MCL_FUTURE) is implemented then this will stop new brk pages from being swapped out.</dd> 
<dt><b>--brk-notouch</b></dt> 
<dd>do not touch each newly allocated data segment page. This disables the default of touching each newly allocated page and hence avoids the kernel from necessarily backing the page with physical memory.</dd> 
<dt><b>--brk-ops N</b></dt> 
<dd>stop the brk workers after N bogo brk operations.</dd>
</dl> <dl> 
<dt><b>Binary search stressor</b></dt> 

</dl> <dl> 
<dt><b>--bsearch N</b></dt> 
<dd>start N workers that binary search a sorted array of 32 bit integers using <a href="/docs/linux/man/3-bsearch/">bsearch</a>(3). By default, there are 65536 elements in the array. This is a useful method to exercise random access of memory and processor cache.</dd> 
<dt><b>--bsearch-method [ bsearch-libc | bsearch-nonlibc | ternary ]</b></dt> 
<dd>select either the libc implementation of bsearch or a slightly optimized non-libc implementation of bsearch or a 3-day ternary search. The default is the libc implementation if it exists, otherwise the non-libc version.</dd> 
<dt><b>--bsearch-ops N</b></dt> 
<dd>stop the bsearch worker after N bogo bsearch operations are completed.</dd> 
<dt><b>--bsearch-size N</b></dt> 
<dd>specify the size (number of 32 bit integers) in the array to bsearch. Size can be from 1 K to 64 M.</dd>
</dl> <dl> 
<dt><b>bubblesort stressor</b></dt> 

</dl> <dl> 
<dt><b>--bubblesort N</b></dt> 
<dd>start N workers that sort 32 bit integers using bubblesort.</dd> 
<dt><b>--bubblesort-method [ bubblesort-fast | bubblesort-naive ]</b></dt> 
<dd>select either a standard optimized implementation of bubblesort or a naïve unoptimized implementation of bubblesort. The default is the standard optimized version.</dd> 
<dt><b>--bubblesort-ops N</b></dt> 
<dd>stop bubblesort stress workers after N bogo bubblesorts.</dd> 
<dt><b>--bubblesort-size N</b></dt> 
<dd>specify number of 32 bit integers to sort, default is 16384.</dd>
</dl> <dl> 
<dt><b>Cache stressor</b></dt> 

</dl> <dl> 
<dt><b>-C N, --cache N</b></dt> 
<dd>start N workers that perform random wide spread memory read and writes to thrash the CPU cache. The code does not intelligently determine the CPU cache configuration and so it may be sub-optimal in producing hit-miss read/write activity for some processors. Note: to exercise cache misses it is recommended to instead use the matrix-3d stressor using the --matrix-3d-zyx option.</dd> 
<dt><b>--cache-badpage</b></dt> 
<dd>periodically cache flush on an unmapped (bad) page</dd> 
<dt><b>--cache-cldemote</b></dt> 
<dd>cache line demote (x86 only). This is a no-op for non-x86 architectures and older x86 processors that do not support this feature.</dd> 
<dt><b>--cache-clflushopt</b></dt> 
<dd>use optimized cache line flush (x86 only). This is a no-op for non-x86 architectures and older x86 processors that do not support this feature.</dd> 
<dt><b>--cache-clwb</b></dt> 
<dd>cache line writeback (x86 only). This is a no-op for non-x86 architectures and older x86 processors that do not support this feature.</dd> 
<dt><b>--cache-enable-all</b></dt> 
<dd>where appropriate exercise the cache using cldemote, clflushopt, fence, flush, sfence and prefetch.</dd> 
<dt><b>--cache-fence</b></dt> 
<dd>force write serialization on each store operation (x86 only). This is a no-op for non-x86 architectures.</dd> 
<dt><b>--cache-flush</b></dt> 
<dd>force flush cache on each store operation (x86 only). This is a no-op for non-x86 architectures.</dd> 
<dt><b>--cache-level N</b></dt> 
<dd>specify level of cache to exercise (1 = L1 cache, 2 = L2 cache, 3 = L3/LLC cache (the default)). If the cache hierarchy cannot be determined, built-in defaults will apply.</dd> 
<dt><b>--cache-no-affinity</b></dt> 
<dd>do not change processor affinity when <b>--cache</b> is in effect.</dd> 
<dt><b>--cache-ops N</b></dt> 
<dd>stop cache thrash workers after N bogo cache thrash operations.</dd> 
<dt><b>--cache-permute</b></dt> 
<dd>permute the selected cache flags when exercising cache for an improved mix of cache operations. Recommend also using --cache-enable-all with this option.</dd> 
<dt><b>--cache-prefetch</b></dt> 
<dd>force read prefetch on read address on architectures that support prefetching.</dd> 
<dt><b>--cache-prefetchw</b></dt> 
<dd>force a redundant write prefetch on architectures that support write prefetching.</dd> 
<dt><b>--cache-sfence</b></dt> 
<dd>force write serialization on each store operation using the sfence instruction (x86 only). This is a no-op for non-x86 architectures.</dd> 
<dt><b>--cache-size N</b></dt> 
<dd>override the default cache size setting to N bytes. One can specify the in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--cache-ways N</b></dt> 
<dd>specify the number of cache ways to exercise. This allows a subset of the overall cache size to be exercised.</dd>
</dl> <dl> 
<dt><b>Cache hammering stressor</b></dt> 

</dl> <dl> 
<dt><b>--cachehammer N</b></dt> 
<dd>start N workers that exercise the cache with a randomized mix of memory read/writes and where possible cache prefetches and cache flushes to random addresses in three memory mapped regions, one of which is shared among all the cache stressors and is the size of the L3 cache, one is local to each stressor instance and is 4 times the L3 cache size and one is a single page mapping that cannot be read or written.</dd> 
<dt><b>--cachehammer-method [ permute | random ]</b></dt> 
<dd>specify the memory and cached operations method; the default is random order, permute performs a full permuted mix of memory and cache operations for complete coverage.</dd> 
<dt><b>--cachehammer-numa</b></dt> 
<dd>periodically assign exercised pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--cachehammer-ops N</b></dt> 
<dd>stop after N cache hammer operations.</dd>
</dl> <dl> 
<dt><b>Cache line stressor</b></dt> 

</dl> <dl> 
<dt><b>--cacheline N</b></dt> 
<dd>start N workers that exercise reading and writing individual bytes in a shared buffer that is the size of a cache line. Each stressor will run 1 or more processes to exercise bytes that are next to each other. The number of per stressor processes run will be scaled so that at least all N bytes of a N byte cache line are exercised. The intent is to try and trigger cacheline corruption, stalls and misses with shared memory accesses.</dd> 
<dt><b>--cacheline-affinity</b></dt> 
<dd>frequently change CPU affinity, spread cacheline processes evenly across all online CPUs to try and maximize lower-level cache activity. Attempts to keep adjacent cachelines being exercised by adjacent CPUs.</dd> 
<dt><b>--cacheline-method method</b></dt> 
<dd>specify a cacheline stress method. By default, all the stress methods are exercised sequentially, however one can specify just one method to be used if required. Available cacheline stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below CPU stress methods.</td> </tr> <tr> <td>adjacent</td> <td>increment a specific byte in a cacheline and read the adjacent byte, check for corruption every 7 increments.</td> </tr> <tr> <td>atomicinc</td> <td>atomically increment a specific byte in a cacheline and check for corruption every 7 increments.</td> </tr> <tr> <td>bits</td> <td>write and read back shifted bit patterns into specific byte in a cacheline and check for corruption.</td> </tr> <tr> <td>copy</td> <td>copy an adjacent byte to a specific byte in a cacheline.</td> </tr> <tr> <td>inc</td> <td>increment and read back a specific byte in a cacheline and check for corruption every 7 increments.</td> </tr> <tr> <td>mix</td> <td>perform a mix of increment, left and right rotates a specific byte in a cacheline and check for corruption.</td> </tr> <tr> <td>rdfwd64</td> <td>increment a specific byte in a cacheline and then read in forward direction an entire cacheline using 64 bit reads.</td> </tr> <tr> <td>rdints</td> <td>increment a specific byte in a cacheline and then read data at that byte location in naturally aligned locations integer values of size 8, 16, 32, 64 and 128 bits.</td> </tr> <tr> <td>rdrev64</td> <td>increment a specific byte in a cacheline and then read in reverse direction an entire cacheline using 64 bit reads.</td> </tr> <tr> <td>rdwr</td> <td>read and write the same 8 bit value into a specific byte in a cacheline and check for corruption.</td> </tr> </table> </dd> 
<dt><b>--cacheline-ops N</b></dt> 
<dd>stop cacheline workers after N loops of the byte exercising in a cacheline.</dd>
</dl> <dl> 
<dt><b>Process capabilities stressor</b></dt> 

</dl> <dl> 
<dt><b>--cap N</b></dt> 
<dd>start N workers that read per process capabilities via calls to <a href="/docs/linux/man/2-capget/">capget</a>(2) (Linux only).</dd> 
<dt><b>--cap-ops N</b></dt> 
<dd>stop after N cap bogo operations.</dd>
</dl> <dl> 
<dt><b>Cgroup stressor</b></dt> 

</dl> <dl> 
<dt><b>--cgroup N</b></dt> 
<dd>start N workers that mount a cgroup, move a child to the cgroup, read, write and remove the child from the cgroup and umount the cgroup per bogo-op iteration. This uses cgroup v2 and is only available for Linux systems.</dd> 
<dt><b>--cgroup-ops N</b></dt> 
<dd>stop after N cgroup bogo operations.</dd>
</dl> <dl> 
<dt><b>Chattr stressor</b></dt> 

</dl> <dl> 
<dt><b>--chattr N</b></dt> 
<dd>start N workers that attempt to exercise file attributes via the EXT2_IOC_SETFLAGS <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2). This is intended to be intentionally racy and exercise a range of chattr attributes by enabling and disabling them on a file shared amongst the N chattr stressor processes. (Linux only).</dd> 
<dt><b>--chattr-ops N</b></dt> 
<dd>stop after N chattr bogo operations.</dd>
</dl> <dl> 
<dt><b>Chdir stressor</b></dt> 

</dl> <dl> 
<dt><b>--chdir N</b></dt> 
<dd>start N workers that change directory between directories using <a href="/docs/linux/man/2-chdir/">chdir</a>(2).</dd> 
<dt><b>--chdir-dirs N</b></dt> 
<dd>exercise chdir on N directories. The default is 8192 directories, this allows 64 to 65536 directories to be used instead.</dd> 
<dt><b>--chdir-ops N</b></dt> 
<dd>stop after N chdir bogo operations.</dd>
</dl> <dl> 
<dt><b>Chmod stressor</b></dt> 

</dl> <dl> 
<dt><b>--chmod N</b></dt> 
<dd>start N workers that change the file mode bits via <a href="/docs/linux/man/2-chmod/">chmod</a>(2) and <a href="/docs/linux/man/2-fchmod/">fchmod</a>(2) on the same file. The greater the value for N then the more contention on the single file. The stressor will work through all the combinations of mode bits.</dd> 
<dt><b>--chmod-ops N</b></dt> 
<dd>stop after N chmod bogo operations.</dd>
</dl> <dl> 
<dt><b>Chown stressor</b></dt> 

</dl> <dl> 
<dt><b>--chown N</b></dt> 
<dd>start N workers that exercise <a href="/docs/linux/man/2-chown/">chown</a>(2) on the same file. The greater the value for N then the more contention on the single file.</dd> 
<dt><b>--chown-ops N</b></dt> 
<dd>stop the chown workers after N bogo <a href="/docs/linux/man/2-chown/">chown</a>(2) operations.</dd>
</dl> <dl> 
<dt><b>Chroot stressor</b></dt> 

</dl> <dl> 
<dt><b>--chroot N</b></dt> 
<dd>start N workers that exercise <a href="/docs/linux/man/2-chroot/">chroot</a>(2) on various valid and invalid chroot paths. Only available on Linux systems and requires the CAP_SYS_ADMIN capability.</dd> 
<dt><b>--chroot-ops N</b></dt> 
<dd>stop the chroot workers after N bogo <a href="/docs/linux/man/2-chroot/">chroot</a>(2) operations.</dd>
</dl> <dl> 
<dt><b>Complex hyperbolic functions stressor</b></dt> 

</dl> <dl> 
<dt><b>--chyperbolic N</b></dt> 
<dd>start N workers that exercise complex sinh, cosh, and tanh libm complex hyperbolic functions using complex float, complex double and complex long double floating point variants. Each function is exercised 10000 times per bogo-operation.</dd> 
<dt><b>--chyperbolic-method function</b></dt> 
<dd>specify a complex hyperbolic stress function. By default, all the functions are exercised sequentially, however one can specify just one function to be used if required. Available options are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate through all of the following complex hyperbolic functions</td> </tr> <tr> <td>ccosh</td> <td>complex hyperbolic cosine (complex double precision)</td> </tr> <tr> <td>ccoshf</td> <td>complex hyperbolic cosine (complex float precision)</td> </tr> <tr> <td>ccoshl</td> <td>complex hyperbolic cosine (complex long double precision)</td> </tr> <tr> <td>csinh</td> <td>complex hyperbolic sine (complex double precision)</td> </tr> <tr> <td>csinhf</td> <td>complex hyperbolic sine (complex float precision)</td> </tr> <tr> <td>csinhl</td> <td>complex hyperbolic sine (complex long double precision)</td> </tr> <tr> <td>ctanh</td> <td>complex hyperbolic tangent (complex double precision)</td> </tr> <tr> <td>ctanhf</td> <td>complex hyperbolic tangent (complex float precision)</td> </tr> <tr> <td>ctanhl </td> <td>complex hyperbolic tangent (complex long double precision)</td> </tr> </table> </dd> 
<dt><b>--chyperbolic-ops N</b></dt> 
<dd>stop after N bogo-operations.</dd>
</dl> <dl> 
<dt><b>Clock stressor</b></dt> 

</dl> <dl> 
<dt><b>--clock N</b></dt> 
<dd>start N workers exercising clocks and POSIX timers. For all known clock types this will exercise <a href="/docs/linux/man/2-clock_getres/">clock_getres</a>(2), <a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2) and <a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a>(2). For all known timers it will create a random duration timer and busy poll this until it expires. This stressor will cause frequent context switching.</dd> 
<dt><b>--clock-ops N</b></dt> 
<dd>stop clock stress workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>Clone stressor</b></dt> 

</dl> <dl> 
<dt><b>--clone N</b></dt> 
<dd>start N workers that create clones (via the <a href="/docs/linux/man/2-clone/">clone</a>(2) and <a href="/docs/linux/man/2-clone3/">clone3</a>(2) system calls). This will rapidly try to create a default of 8192 clones that immediately die and wait in a zombie state until they are reaped. When the maximum number of clones is reached (or clone fails because one has reached the maximum allowed) the oldest clone thread is reaped and a new clone is then created in a first-in first-out manner, and then repeated. A random clone flag is selected for each clone to try to exercise different clone operations. The clone stressor is a Linux only option.</dd> 
<dt><b>--clone-max N</b></dt> 
<dd>try to create as many as N clone threads. This may not be reached if the system limit is less than N.</dd> 
<dt><b>--clone-ops N</b></dt> 
<dd>stop clone stress workers after N bogo clone operations.</dd>
</dl> <dl> 
<dt><b>Close stressor</b></dt> 

</dl> <dl> 
<dt><b>--close N</b></dt> 
<dd>start N workers that try to force race conditions on closing opened file descriptors. These file descriptors have been opened in various ways to try and exercise different kernel close handlers.</dd> 
<dt><b>--close-fds N</b></dt> 
<dd>specify the number of fds to close, the range is from 2 to 65535, with a default of 8.</dd> 
<dt><b>--close-ops N</b></dt> 
<dd>stop close workers after N bogo close operations.</dd>
</dl> <dl> 
<dt><b>Swapcontext stressor</b></dt> 

</dl> <dl> 
<dt><b>--context N</b></dt> 
<dd>start N workers that run three threads that use <a href="/docs/linux/man/3-swapcontext/">swapcontext</a>(3) to implement the thread-to-thread context switching. This exercises rapid process context saving and restoring and is bandwidth limited by register and memory save and restore rates.</dd> 
<dt><b>--context-ops N</b></dt> 
<dd>stop context workers after N bogo context switches. In this stressor, 1 bogo op is equivalent to 1000 swapcontext calls.</dd>
</dl> <dl> 
<dt><b>Copy file stressor</b></dt> 

</dl> <dl> 
<dt><b>--copy-file N</b></dt> 
<dd>start N stressors that copy a file using the Linux <a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a>(2) system call. 128 KB chunks of data are copied from random locations from one file to random locations to a destination file. By default, the files are 256 MB in size. Data is sync'd to the filesystem after each <a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a>(2) call.</dd> 
<dt><b>--copy-file-bytes N</b></dt> 
<dd>copy file size, the default is 256 MB. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--copy-file-io-bytes N</b></dt> 
<dd><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a>(2) copying I/O size, the default is 128 KB, range 4 K to 1 MB.</dd> 
<dt><b>--copy-file-ops N</b></dt> 
<dd>stop after N copy_file_range() calls.</dd>
</dl> <dl> 
<dt><b>CPU stressor</b></dt> 

</dl> <dl> 
<dt><b>-c N, --cpu N</b></dt> 
<dd>start N workers exercising the CPU by sequentially working through all the different CPU stress methods. Instead of exercising all the CPU stress methods, one can specify a specific CPU stress method with the --cpu-method option.</dd> 
<dt><b>-l P, --cpu-load P</b></dt> 
<dd>load CPU with P percent loading for the CPU stress workers. 0 is effectively a sleep (no load) and 100 is full loading. The loading loop is broken into compute time (load%) and sleep time (100% - load%). Accuracy depends on the overall load of the processor and the responsiveness of the scheduler, so the actual load may be different from the desired load. Note that the number of bogo CPU operations may not be linearly scaled with the load as some systems employ CPU frequency scaling and so heavier loads produce an increased CPU frequency and greater CPU bogo operations. <p>Note: This option only applies to the --cpu stressor option and not to all of the CPU class of stressors.</p> </dd> 
<dt><b>--cpu-load-slice S</b></dt> 
<dd>note: this option is only useful when --cpu-load is less than 100%. The CPU load is broken into multiple busy and idle cycles. Use this option to specify the duration of a busy time slice. A negative value for S specifies the number of iterations to run before idling the CPU (e.g. -30 invokes 30 iterations of a CPU stress loop). A zero value selects a random busy time between 0 and 0.5 seconds. A positive value for S specifies the number of milliseconds to run before idling the CPU (e.g. 100 keeps the CPU busy for 0.1 seconds). Specifying small values for S lends to small time slices and smoother scheduling. Setting --cpu-load as a relatively low value and --cpu-load-slice to be large will cycle the CPU between long idle and busy cycles and exercise different CPU frequencies. The thermal range of the CPU is also cycled, so this is a good mechanism to exercise the scheduler, frequency scaling and passive/active thermal cooling mechanisms. <p>Note: This option only applies to the --cpu stressor option and not to all of the CPU class of stressors.</p> </dd> 
<dt><b>--cpu-method method</b></dt> 
<dd>specify a CPU stress method. By default, all the stress methods are exercised sequentially, however one can specify just one method to be used if required. Available CPU stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below CPU stress methods</td> </tr> <tr> <td>ackermann</td> <td>Ackermann function: compute A(3, 7), where: A(m, n) = n + 1 if m = 0; A(m − 1, 1) if m &gt; 0 and n = 0; A(m − 1, A(m, n − 1)) if m &gt; 0 and n &gt; 0 For other recursive methods, refer to the hanoi CPU stress method.</td> </tr> <tr> <td>apery</td> <td>calculate Apery's constant ζ(3); the sum of 1/(n ↑ 3) to a precision of 1.0x10↑14</td> </tr> <tr> <td>bitops</td> <td>various bit operations from bithack, namely: reverse bits, parity check, bit count, round to nearest power of 2</td> </tr> <tr> <td>callfunc</td> <td>recursively call 8 argument C function to a depth of 1024 calls and unwind</td> </tr> <tr> <td>cfloat</td> <td>1000 iterations of a mix of floating point complex operations</td> </tr> <tr> <td>cdouble</td> <td>1000 iterations of a mix of double floating point complex operations</td> </tr> <tr> <td>clongdouble</td> <td>1000 iterations of a mix of long double floating point complex operations</td> </tr> <tr> <td>collatz</td> <td>compute the 1348 steps in the collatz sequence starting from number 989345275647. Where f(n) = n / 2 (for even n) and f(n) = 3n + 1 (for odd n).</td> </tr> <tr> <td>correlate</td> <td>perform a 8192 × 512 correlation of random doubles</td> </tr> <tr> <td>crc16</td> <td>compute 1024 rounds of CCITT CRC16 on random data</td> </tr> <tr> <td>decimal32</td> <td>1000 iterations of a mix of 32 bit decimal floating point operations (GCC only)</td> </tr> <tr> <td>decimal64</td> <td>1000 iterations of a mix of 64 bit decimal floating point operations (GCC only)</td> </tr> <tr> <td>decimal128</td> <td>1000 iterations of a mix of 128 bit decimal floating point operations (GCC only)</td> </tr> <tr> <td>dither</td> <td>Floyd-Steinberg dithering of a 1024 × 768 random image from 8 bits down to 1 bit of depth</td> </tr> <tr> <td>div8</td> <td>50000 8 bit unsigned integer divisions</td> </tr> <tr> <td>div16</td> <td>50000 16 bit unsigned integer divisions</td> </tr> <tr> <td>div32</td> <td>50000 32 bit unsigned integer divisions</td> </tr> <tr> <td>div64</td> <td>50000 64 bit unsigned integer divisions</td> </tr> <tr> <td>div128</td> <td>50000 128 bit unsigned integer divisions</td> </tr> <tr> <td>double</td> <td>1000 iterations of a mix of double precision floating point operations</td> </tr> <tr> <td>euler</td> <td>compute e using n = (1 + (1 ÷ n)) ↑ n</td> </tr> <tr> <td>explog</td> <td>iterate on n = exp(log(n) ÷ 1.00002)</td> </tr> <tr> <td>factorial</td> <td>find factorials from 1..150 using Stirling's and Ramanujan's approximations</td> </tr> <tr> <td>fibonacci</td> <td>compute Fibonacci sequence of 0, 1, 1, 2, 5, 8...</td> </tr> <tr> <td>fft</td> <td>4096 sample Fast Fourier Transform</td> </tr> <tr> <td>fletcher16</td> <td>1024 rounds of a naïve implementation of a 16 bit Fletcher's checksum</td> </tr> <tr> <td>float</td> <td>1000 iterations of a mix of floating point operations</td> </tr> <tr> <td>float16</td> <td>1000 iterations of a mix of 16 bit floating point operations</td> </tr> <tr> <td>float32</td> <td>1000 iterations of a mix of 32 bit floating point operations</td> </tr> <tr> <td>float64</td> <td>1000 iterations of a mix of 64 bit floating point operations</td> </tr> <tr> <td>float80</td> <td>1000 iterations of a mix of 80 bit floating point operations</td> </tr> <tr> <td>float128</td> <td>1000 iterations of a mix of 128 bit floating point operations</td> </tr> <tr> <td>floatconversion</td> <td>perform 65536 iterations of floating point conversions between float, double and long double floating point variables.</td> </tr> <tr> <td>gamma</td> <td>calculate the Euler-Mascheroni constant γ using the limiting difference between the harmonic series (1 + 1/2 + 1/3 + 1/4 + 1/5 ... + 1/n) and the natural logarithm ln(n), for n = 80000.</td> </tr> <tr> <td>gcd</td> <td>compute GCD of integers</td> </tr> <tr> <td>gray</td> <td>calculate binary to gray code and gray code back to binary for integers from 0 to 65535</td> </tr> <tr> <td>hamming</td> <td>compute Hamming H(8,4) codes on 262144 lots of 4 bit data. This turns 4 bit data into 8 bit Hamming code containing 4 parity bits. For data bits d1..d4, parity bits are computed as: p1 = d2 + d3 + d4 p2 = d1 + d3 + d4 p3 = d1 + d2 + d4 p4 = d1 + d2 + d3</td> </tr> <tr> <td>hanoi</td> <td>solve a 21 disc Towers of Hanoi stack using the recursive solution. For other recursive methods, refer to the ackermann CPU stress method.</td> </tr> <tr> <td>hyperbolic</td> <td>compute sinh(θ) × cosh(θ) + sinh(2θ) + cosh(3θ) for float, double and long double hyperbolic sine and cosine functions where θ = 0 to 2π in 1500 steps</td> </tr> <tr> <td>idct</td> <td>8 × 8 IDCT (Inverse Discrete Cosine Transform).</td> </tr> <tr> <td>int8</td> <td>1000 iterations of a mix of 8 bit integer operations.</td> </tr> <tr> <td>int16</td> <td>1000 iterations of a mix of 16 bit integer operations.</td> </tr> <tr> <td>int32</td> <td>1000 iterations of a mix of 32 bit integer operations.</td> </tr> <tr> <td>int64</td> <td>1000 iterations of a mix of 64 bit integer operations.</td> </tr> <tr> <td>int128</td> <td>1000 iterations of a mix of 128 bit integer operations (GCC only).</td> </tr> <tr> <td>int32float</td> <td>1000 iterations of a mix of 32 bit integer and floating point operations.</td> </tr> <tr> <td>int32double</td> <td>1000 iterations of a mix of 32 bit integer and double precision floating point operations.</td> </tr> <tr> <td>int32longdouble</td> <td>1000 iterations of a mix of 32 bit integer and long double precision floating point operations.</td> </tr> <tr> <td>int64float</td> <td>1000 iterations of a mix of 64 bit integer and floating point operations.</td> </tr> <tr> <td>int64double</td> <td>1000 iterations of a mix of 64 bit integer and double precision floating point operations.</td> </tr> <tr> <td>int64longdouble</td> <td>1000 iterations of a mix of 64 bit integer and long double precision floating point operations.</td> </tr> <tr> <td>int128float</td> <td>1000 iterations of a mix of 128 bit integer and floating point operations (GCC only).</td> </tr> <tr> <td>int128double</td> <td>1000 iterations of a mix of 128 bit integer and double precision floating point operations (GCC only).</td> </tr> <tr> <td>int128longdouble</td> <td>1000 iterations of a mix of 128 bit integer and long double precision floating point operations (GCC only).</td> </tr> <tr> <td>int128decimal32</td> <td>1000 iterations of a mix of 128 bit integer and 32 bit decimal floating point operations (GCC only).</td> </tr> <tr> <td>int128decimal64</td> <td>1000 iterations of a mix of 128 bit integer and 64 bit decimal floating point operations (GCC only).</td> </tr> <tr> <td>int128decimal128</td> <td>1000 iterations of a mix of 128 bit integer and 128 bit decimal floating point operations (GCC only).</td> </tr> <tr> <td>intconversion</td> <td>perform 65536 iterations of integer conversions between int16, int32 and int64 variables.</td> </tr> <tr> <td>ipv4checksum</td> <td>compute 1024 rounds of the 16 bit ones' complement IPv4 checksum.</td> </tr> <tr> <td>jmp</td> <td>Simple unoptimised compare &gt;, &lt;, == and jmp branching.</td> </tr> <tr> <td>lfsr32</td> <td>16384 iterations of a 32 bit Galois linear feedback shift register using the polynomial x↑32 + x↑31 + x↑29 + x + 1. This generates a ring of 2↑32 − 1 unique values (all 32 bit values except for 0).</td> </tr> <tr> <td>ln2</td> <td>compute ln(2) based on series: 1 − 1/2 + 1/3 − 1/4 + 1/5 − 1/6 ...</td> </tr> <tr> <td>logmap</td> <td>16384 iterations computing chaotic double precision values using the logistic map Χn+1 = r × Χn × (1 − Χn) where r &gt; ∼ 3.56994567</td> </tr> <tr> <td>longdouble</td> <td>1000 iterations of a mix of long double precision floating point operations.</td> </tr> <tr> <td>loop</td> <td>simple empty loop.</td> </tr> <tr> <td>matrixprod</td> <td>matrix product of two 128 × 128 matrices of double floats. Testing on 64 bit x86 hardware shows that this is provides a good mix of memory, cache and floating point operations and is probably the best CPU method to use to make a CPU run hot.</td> </tr> <tr> <td>nsqrt</td> <td>compute sqrt() of long doubles using Newton-Raphson.</td> </tr> <tr> <td>omega</td> <td>compute the omega constant defined by Ωe↑Ω = 1 using efficient iteration of Ωn+1 = (1 + Ωn) / (1 + e↑Ωn).</td> </tr> <tr> <td>parity</td> <td>compute parity using various methods from the Standford Bit Twiddling Hacks. Methods employed are: the naïve way, the naïve way with the Brian Kernigan bit counting optimisation, the multiply way, the parallel way, the lookup table ways (2 variations) and using the __builtin_parity(3) function.</td> </tr> <tr> <td>phi</td> <td>compute the Golden Ratio ϕ using series.</td> </tr> <tr> <td>pi</td> <td>compute π using the Srinivasa Ramanujan fast convergence algorithm.</td> </tr> <tr> <td>prime</td> <td>find the first 10000 prime numbers using a slightly optimised brute force naïve trial division search.</td> </tr> <tr> <td>psi</td> <td>compute ψ (the reciprocal Fibonacci constant) using the sum of the reciprocals of the Fibonacci numbers.</td> </tr> <tr> <td>queens</td> <td>compute all the solutions of the classic 8 queens problem for board sizes 1..11.</td> </tr> <tr> <td>rand</td> <td>16384 iterations of rand(), where rand is the MWC pseudo random number generator. The MWC random function concatenates two 16 bit multiply-with-carry generators: x(n) = 36969 × x(n − 1) + carry, y(n) = 18000 × y(n − 1) + carry mod 2 ↑ 16 and has period of around 2 ↑ 60.</td> </tr> <tr> <td>rand48</td> <td>16384 iterations of <a href="/docs/linux/man/3-drand48/">drand48</a>(3) and <a href="/docs/linux/man/3-lrand48/">lrand48</a>(3).</td> </tr> <tr> <td>rgb</td> <td>convert RGB to YUV and back to RGB (CCIR 601).</td> </tr> <tr> <td>sieve</td> <td>find the first 10000 prime numbers using the sieve of Eratosthenes.</td> </tr> <tr> <td>stats</td> <td>calculate minimum, maximum, arithmetic mean, geometric mean, harmoninc mean and standard deviation on 250 randomly generated positive double precision values.</td> </tr> <tr> <td>sqrt</td> <td>compute sqrt(rand()), where rand is the MWC pseudo random number generator.</td> </tr> <tr> <td>trig</td> <td>compute sin(θ) × cos(θ) + sin(2θ) + cos(3θ) for float, double and long double sine and cosine functions where θ = 0 to 2π in 1500 steps.</td> </tr> <tr> <td>union</td> <td>perform integer arithmetic on a mix of bit fields in a C union. This exercises how well the compiler and CPU can perform integer bit field loads and stores.</td> </tr> <tr> <td>zeta</td> <td>compute the Riemann Zeta function ζ(s) for s = 2.0..10.0</td> </tr> </table> </dd>
</dl> <p>Note that some of these methods try to exercise the CPU with computations found in some real world use cases. However, the code has not been optimised on a per-architecture basis, so may be a sub-optimal compared to hand-optimised code used in some applications. They do try to represent the typical instruction mixes found in these use cases.</p> <dl> 
<dt><b>--cpu-old-metrics</b></dt> 
<dd>as of version V0.14.02 the CPU stressor now normalizes each of the CPU stressor method bogo-op counters to try and ensure a similar bogo-op rate for all the methods to avoid the shorter running (and faster) methods from skewing the bogo-op rates when using the default &quot;all&quot; method. This is based on a reference Intel i5-8350U processor and hence the bogo-ops normalizing factors will be skew somewhat on different CPUs, but so significantly as the original bogo-op counter rates. To disable the normalization and fall back to the original metrics, use this option.</dd> 
<dt><b>--cpu-ops N</b></dt> 
<dd>stop CPU stress workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>CPU onlining stressor</b></dt> 

</dl> <dl> 
<dt><b>--cpu-online N</b></dt> 
<dd>start N workers that put randomly selected CPUs offline and online. This Linux only stressor requires root privilege to perform this action. By default the first CPU (CPU 0) is never offlined as this has been found to be problematic on some systems and can result in a shutdown.</dd> 
<dt><b>--cpu-online-affinity</b></dt> 
<dd>move the stressor worker to the CPU that will be next offlined.</dd> 
<dt><b>--cpu-online-all</b></dt> 
<dd>The default is to never offline the first CPU. This option will offline and online all the CPUs including CPU 0. This may cause some systems to shutdown.</dd> 
<dt><b>--cpu-online-ops N</b></dt> 
<dd>stop after offline/online operations.</dd>
</dl> <dl> 
<dt><b>CPU affinity scheduler stressor</b></dt> 

</dl> <dl> 
<dt><b>--cpu-sched N</b></dt> 
<dd>start N workers that exercise the scheduler by moving processes to different CPUs. Each worker starts 16 child processes and repeatedly moves the processes to different CPUs and attempts changes their scheduler policy using SCHED_OTHER, SCHED_BATCH, SCHED_IDLE, SCHED_EXT, SCHED_DEADLINE, SCHED_RR and SCHED_FIFO policies. The choice of CPU placement is based on 8 different mechanisms and is changed every second to mix process placements on all the available CPUS. The child processes are run with randomized nice settings to exercise scheduler prioritization.</dd> 
<dt><b>--cpu-sched-ops N</b></dt> 
<dd>stop after N child process move attempts.</dd> 
<dt><b>--cpu-sched-procs N</b></dt> 
<dd>specify number of child processes that each worker controls. The range is from 2 to 1024 with a default of 16.</dd>
</dl> <dl> 
<dt><b>Cyclic Redundancy Check stressor</b></dt> 

</dl> <dl> 
<dt><b>--crc N</b></dt> 
<dd>start N workers that perform a range of CRC calculations on 1024 bits of data. Where available the gcc __builtin_crc functions are used to calculate the CRCs. The following forward and reverse CRCs are exercised:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>crc8_data8</td> <td>8 bit CRC with 128 × 8 bit data</td> </tr> <tr> <td>crc16_data8</td> <td>16 bit CRC with 128 × 8 bit data</td> </tr> <tr> <td>crc16_data16</td> <td>16 bit CRC with 64 × 16 bit data</td> </tr> <tr> <td>crc32_data8</td> <td>32 bit CRC with 128 × 8 bit data</td> </tr> <tr> <td>crc32_data16</td> <td>32 bit CRC with 64 × 16 bit data</td> </tr> <tr> <td>crc32_data32</td> <td>32 bit CRC with 32 × 32 bit data</td> </tr> <tr> <td>crc64_data8</td> <td>64 bit CRC with 128 × 8 bit data</td> </tr> <tr> <td>crc64_data16</td> <td>64 bit CRC with 64 × 16 bit data</td> </tr> <tr> <td>crc64_data32</td> <td>64 bit CRC with 32 × 32 bit data</td> </tr> <tr> <td>crc64_data64</td> <td>64 bit CRC with 16 × 64 bit data</td> </tr> </table> </dd> 
<dt><b>--crc-ops N</b></dt> 
<dd>stop after N × 64 rounds of CRC calculations</dd>
</dl> <dl> 
<dt><b>Crypt stressor</b></dt> 

</dl> <dl> 
<dt><b>--crypt N</b></dt> 
<dd>start N workers that encrypt a 16 character random password using <a href="/docs/linux/man/3-crypt/">crypt</a>(3). The password is encrypted using bcrypt, bsdicrypt, descrypt, gost-yescrypt, MD5, NT, scrypt, SHA-1, SHA-256, SHA-512, SunMD5 and yescrypt encryption methods.</dd> 
<dt><b>--crypt-method method</b></dt> 
<dd>select the encryption method, may be one of: bcrypt, bsdicrypt, descrypt, gost-yescrypt, MD5, NT, scrypt, SHA-1, SHA-256, SHA-512, SunMD5 and yescrypt. The `all' method selects all the methods and is the default.</dd> 
<dt><b>--crypt-ops N</b></dt> 
<dd>stop after N bogo encryption operations.</dd>
</dl> <dl> 
<dt><b>Complex trigonometric functions stressor</b></dt> 

</dl> <dl> 
<dt><b>--ctrig N</b></dt> 
<dd>start N workers that exercise complex sin, complex cos and complex tan libm trigonometric functions using complex float, complex double and complex long double floating point variants. Each function is exercised 10000 times per bogo-operation.</dd> 
<dt><b>--ctrig-method function</b></dt> 
<dd>specify a trigonometric stress function. By default, all the functions are exercised sequentially, however one can specify just one function to be used if required. Available options are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate through all of the following complex trigonometric functions</td> </tr> <tr> <td>ccos</td> <td>complex cosine (complex double precision)</td> </tr> <tr> <td>ccosf</td> <td>complex cosine (complex float precision)</td> </tr> <tr> <td>ccosl</td> <td>complex cosine (complex long double precision)</td> </tr> <tr> <td>csin</td> <td>complex sine (complex double precision)</td> </tr> <tr> <td>csinf</td> <td>complex sine (complex float precision)</td> </tr> <tr> <td>csinl</td> <td>complex sine (complex long double precision)</td> </tr> <tr> <td>ctan</td> <td>complex tangent (complex double precision)</td> </tr> <tr> <td>ctanf</td> <td>complex tangent (complex float precision)</td> </tr> <tr> <td>ctanl </td> <td>complex tangent (complex long double precision)</td> </tr> </table> </dd> 
<dt><b>--ctrig-ops N</b></dt> 
<dd>stop after N bogo-operations.</dd>
</dl> <dl> 
<dt><b>Cyclic stressor</b></dt> 

</dl> <dl> 
<dt><b>--cyclic N</b></dt> 
<dd>start N workers that exercise schedulers with cyclic nanosecond sleeps. Normally one would just use 1 worker instance with this stressor to get reliable statistics. By default this stressor measures the first 10 thousand latencies and calculates the mean, mode, minimum, maximum latencies along with various latency percentiles for the just the first cyclic stressor instance. One has to run this stressor with CAP_SYS_NICE capability to enable the real time scheduling policies. The FIFO scheduling policy is the default.</dd> 
<dt><b>--cyclic-dist N</b></dt> 
<dd>calculate and print a latency distribution with the interval of N nanoseconds. This is helpful to see where the latencies are clustering.</dd> 
<dt><b>--cyclic-method [ clock_ns | itimer | poll | posix_ns | pselect | usleep ]</b></dt> 
<dd>specify the cyclic method to be used, the default is clock_ns. The available cyclic methods are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>clock_ns</td> <td>sleep for the specified time using the <a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a>(2) high resolution nanosleep and the CLOCK_REALTIME real time clock.</td> </tr> <tr> <td>itimer</td> <td>wakeup a paused process with a CLOCK_REALTIME itimer signal.</td> </tr> <tr> <td>poll</td> <td>delay for the specified time using a poll delay loop that checks for time changes using <a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2) on the CLOCK_REALTIME clock.</td> </tr> <tr> <td>posix_ns</td> <td>sleep for the specified time using the POSIX <a href="/docs/linux/man/2-nanosleep/">nanosleep</a>(2) high resolution nanosleep.</td> </tr> <tr> <td>pselect</td> <td>sleep for the specified time using <a href="/docs/linux/man/2-pselect/">pselect</a>(2) with null file descriptors.</td> </tr> <tr> <td>usleep</td> <td>sleep to the nearest microsecond using usleep(2).</td> </tr> </table> </dd> 
<dt><b>--cyclic-ops N</b></dt> 
<dd>stop after N sleeps.</dd> 
<dt><b>--cyclic-policy [ batch | deadline | ext | fifo | idle| other | rr ]</b></dt> 
<dd>specify the desired scheduling policy; batch, deadline, ext, fifo (first-in, first-out) idle, other or rr (round-robin).</dd> 
<dt><b>--cyclic-prio P</b></dt> 
<dd>specify the scheduling priority P. Range from 1 (lowest) to 100 (highest).</dd> 
<dt><b>--cyclic-samples N</b></dt> 
<dd>measure N samples. Range from 1 to 100000000 samples.</dd> 
<dt><b>--cyclic-sleep N</b></dt> 
<dd>sleep for N nanoseconds per test cycle using <a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a>(2) with the CLOCK_REALTIME timer. Range from 1 to 1000000000 nanoseconds.</dd>
</dl> <dl> 
<dt><b>Daemon stressor</b></dt> 

</dl> <dl> 
<dt><b>--daemon N</b></dt> 
<dd>start N workers that each create a daemon that dies immediately after creating another daemon and so on. This effectively works through the process table with short lived processes that do not have a parent and are waited for by init. This puts pressure on init to do rapid child reaping. The daemon processes perform the usual mix of calls to turn into typical UNIX daemons, so this artificially mimics very heavy daemon system stress.</dd> 
<dt><b>--daemon-bloat N</b></dt> 
<dd>specify daemon's memory mapping bloat size in bytes. This simulates memory usage by a deameon process, default is zero (no memory mapping), range 4K to 64MB.</dd> 
<dt><b>--daemon-ops N</b></dt> 
<dd>stop daemon workers after N daemons have been created.</dd> 
<dt><b>--daemon-wait</b></dt> 
<dd>wait for daemon child processes rather than let init handle the waiting. Enabling this option will reduce the daemon fork rate because of the synchronous wait delays.</dd>
</dl> <dl> 
<dt><b>Datagram congestion control protocol (DCCP) stressor</b></dt> 

</dl> <dl> 
<dt><b>--dccp N</b></dt> 
<dd>start N workers that send and receive data using the Datagram Congestion Control Protocol (DCCP) (RFC4340). This involves a pair of client/server processes performing rapid connects, sends, receives and disconnects on the local host.</dd> 
<dt><b>--dccp-domain D</b></dt> 
<dd>specify the domain to use, the default is ipv4. Currently ipv4 and ipv6 are supported.</dd> 
<dt><b>--dccp-if NAME</b></dt> 
<dd>use network interface NAME. If the interface NAME does not exist, is not up or does not support the domain then the loopback (lo) interface is used as the default.</dd> 
<dt><b>--dccp-msgs N</b></dt> 
<dd>send N messages per connect, send/receive, disconnect iteration. The default is 10000 messages. If N is too small then the rate is throttled back by the overhead of dccp socket connect and disconnects.</dd> 
<dt><b>--dccp-port P</b></dt> 
<dd>start DCCP at port P. For N dccp worker processes, ports P to P + (N−1) are used (wrapped to keep in range of 1024 to 65535). The default port is port 49152.</dd> 
<dt><b>--dccp-ops N</b></dt> 
<dd>stop dccp stress workers after N bogo operations.</dd> 
<dt><b>--dccp-opts [ send | sendmsg | sendmmsg ]</b></dt> 
<dd>by default, messages are sent using <a href="/docs/linux/man/2-send/">send</a>(2). This option allows one to specify the sending method using <a href="/docs/linux/man/2-send/">send</a>(2), <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2) or <a href="/docs/linux/man/2-sendmmsg/">sendmmsg</a>(2). Note that sendmmsg is only available for Linux systems that support this system call.</dd>
</dl> <dl> 
<dt><b>Mutex using Dekker algorithm stressor</b></dt> 

</dl> <dl> 
<dt><b>--dekker N</b></dt> 
<dd>start N workers that exercises mutex exclusion between two processes using shared memory with the Dekker Algorithm. Where possible this uses memory fencing and falls back to using GCC __sync_synchronize if they are not available. The stressors contain simple mutex and memory coherency sanity checks.</dd> 
<dt><b>--dekker-ops N</b></dt> 
<dd>stop dekker workers after N mutex operations.</dd>
</dl> <dl> 
<dt><b>Dentry stressor</b></dt> 

</dl> <dl> 
<dt><b>-D N, --dentry N</b></dt> 
<dd>start N workers that create and remove directory entries. This should create file system meta data activity. The directory entry names are suffixed by a gray-code encoded number to try to mix up the hashing of the namespace.</dd> 
<dt><b>--dentry-negative</b></dt> 
<dd>access files that don't exist to create negative dentries in the dentry cache.</dd> 
<dt><b>--dentry-ops N</b></dt> 
<dd>stop denty thrash workers after N bogo dentry operations.</dd> 
<dt><b>--dentry-order [ forward | reverse | stride | random ]</b></dt> 
<dd>specify unlink order of dentries, can be one of forward, reverse, stride or random. By default, dentries are unlinked in random order. The forward order will unlink them from first to last, reverse order will unlink them from last to first, stride order will unlink them by stepping around order in a quasi-random pattern and random order will randomly select one of forward, reverse or stride orders.</dd> 
<dt><b>--dentries N</b></dt> 
<dd>create N dentries per dentry thrashing loop, default is 2048.</dd>
</dl> <dl> 
<dt><b>Negative dentry cache stressor</b></dt> 

</dl> <dl> 
<dt><b>--dentrycache N</b></dt> 
<dd>start N workers that access non-existent files to fill the dentry cache with negative dentries. A maximum of 2^64 unique dentry names can be created per stressor instance given enough time. Use the --buddystat or --vmstat option to see memory consumed by the dentry cache.</dd> 
<dt><b>--dentrycache-method [ all | access | getxattr | lstat | open | readlink | stat | utime ]</b></dt> 
<dd>select the system call method of creating negative dentries, by default 'all' will cycle through all the methods.</dd> 
<dt><b>--dentrycache-ops N</b></dt> 
<dd>stop after N non-existtent files are accessed.</dd>
</dl> <dl> 
<dt><b>/dev stressor</b></dt> 

</dl> <dl> 
<dt><b>--dev N</b></dt> 
<dd>start N workers that exercise the /dev devices. Each worker runs 5 concurrent threads that perform <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-fstat/">fstat</a>(2), <a href="/docs/linux/man/2-lseek/">lseek</a>(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2), <a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/2-munmap/">munmap</a>(2), <a href="/docs/linux/man/2-fsync/">fsync</a>(2) and <a href="/docs/linux/man/2-close/">close</a>(2) on the fist occurance of each device. Note that watchdog devices are not exercised.</dd> 
<dt><b>--dev-alldev</b></dt> 
<dd>exercise all devices; the default is just to exercise the first occurrence of a device (e.g. /dev/i2c-0), this option will exercise all devices (e.g. /dev/i2c-*) and hence will take far more time to work through all the devices.</dd> 
<dt><b>--dev-file filename</b></dt> 
<dd>specify the device file to exercise, for example, /dev/null. By default the stressor will work through all the device files it can find, however, this option allows a single device file to be exercised.</dd> 
<dt><b>--dev-ops N</b></dt> 
<dd>stop dev workers after N bogo device exercising operations.</dd>
</dl> <dl> 
<dt><b>/dev/shm stressor</b></dt> 

</dl> <dl> 
<dt><b>--dev-shm N</b></dt> 
<dd>start N workers that fallocate large files in /dev/shm and then mmap these into memory and touch all the pages. This exercises pages being moved to/from the buffer cache. Linux only.</dd> 
<dt><b>--dev-shm-ops N</b></dt> 
<dd>stop after N bogo allocation and mmap /dev/shm operations.</dd>
</dl> <dl> 
<dt><b>Decimal floating point operations stressor</b></dt> 

</dl> <dl> 
<dt><b>--dfp N</b></dt> 
<dd>start N workers that exercise addition, multiplication and division operations on a range of decimal floating point types. For each type, 8 floating point values are operated upon 65536 times in a loop per bogo op.</dd> 
<dt><b>--dfp-method method</b></dt> 
<dd>select the decimal floating point method to use, available methods are:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the following floating point methods:</td> </tr> <tr> <td>df32add</td> <td>32 bit decimal floating point addition (_Decimal32)</td> </tr> <tr> <td>df64add</td> <td>64 bit decimal floating point addition (_Decimal64)</td> </tr> <tr> <td>df128add</td> <td>128 bit decimal floating point addition (_Decimal128)</td> </tr> <tr> <td>df32sub</td> <td>32 bit decimal floating point subtraction (_Decimal32)</td> </tr> <tr> <td>df64sub</td> <td>64 bit decimal floating point subtraction (_Decimal64)</td> </tr> <tr> <td>df128sub</td> <td>128 bit decimal floating point subtraction (_Decimal128)</td> </tr> <tr> <td>df32mul</td> <td>32 bit decimal floating point multiplication (_Decimal32)</td> </tr> <tr> <td>df64mul</td> <td>64 bit decimal floating point multiplication (_Decimal64)</td> </tr> <tr> <td>df128mul</td> <td>128 bit decimal floating point multiplication (_Decimal128)</td> </tr> <tr> <td>df32div</td> <td>32 bit decimal floating point division (_Decimal32)</td> </tr> <tr> <td>df64div</td> <td>64 bit decimal floating point division (_Decimal64)</td> </tr> <tr> <td>df128div</td> <td>128 bit decimal floating point division (_Decimal128)</td> </tr> </table> </dd>
</dl> <p>Note that some of these decimal floating point methods may not be available on some systems.</p> <dl> 
<dt><b>--dfp-ops N</b></dt> 
<dd>stop after N decimal floating point bogo ops.</dd>
</dl> <dl> 
<dt><b>Directories stressor</b></dt> 

</dl> <dl> 
<dt><b>--dir N</b></dt> 
<dd>start N workers that create, rename and remove directories using <a href="/docs/linux/man/2-mkdir/">mkdir</a>(2), <a href="/docs/linux/man/2-rename/">rename</a>(2) and <a href="/docs/linux/man/2-rmdir/">rmdir</a>(2).</dd> 
<dt><b>--dir-dirs N</b></dt> 
<dd>exercise dir on N directories. The default is 8192 directories, this allows 64 to 65536 directories to be used instead.</dd> 
<dt><b>--dir-ops N</b></dt> 
<dd>stop directory thrash workers after N bogo directory operations.</dd>
</dl> <dl> 
<dt><b>Deep directories stressor</b></dt> 

</dl> <dl> 
<dt><b>--dirdeep N</b></dt> 
<dd>start N workers that create a depth-first tree of directories to a maximum depth as limited by PATH_MAX or ENAMETOOLONG (whichever occurs first). By default, each level of the tree contains one directory, but this can be increased to a maximum of 10 sub-trees using the --dirdeep-dir option. To stress inode creation, a symlink and a hardlink to a file at the root of the tree is created in each level.</dd> 
<dt><b>--dirdeep-bytes N</b></dt> 
<dd>allocated file size, the default is 0. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g. Used in conjunction with the --dirdeep-files option.</dd> 
<dt><b>--dirdeep-dirs N</b></dt> 
<dd>create N directories at each tree level. The default is just 1 but can be increased to a maximum of 36 per level.</dd> 
<dt><b>--dirdeep-files N</b></dt> 
<dd>create N files at each tree level. The default is 0 with the file size specified by the --dirdeep-bytes option.</dd> 
<dt><b>--dirdeep-inodes N</b></dt> 
<dd>consume up to N inodes per dirdeep stressor while creating directories and links. The value N can be the number of inodes or a percentage of the total available free inodes on the filesystem being used.</dd> 
<dt><b>--dirdeep-ops N</b></dt> 
<dd>stop directory depth workers after N bogo directory operations.</dd>
</dl> <dl> 
<dt><b>Maximum files creation in a directory stressor</b></dt> 

</dl> <dl> 
<dt><b>--dirmany N</b></dt> 
<dd>start N stressors that create as many files in a directory as possible and then remove them. The file creation phase stops when an error occurs (for example, out of inodes, too many files, quota reached, etc.) and then the files are removed. This cycles until the run time is reached or the file creation count bogo-ops metric is reached. This is a much faster and light weight directory exercising stressor compared to the dentry stressor.</dd> 
<dt><b>--dirmany-bytes N</b></dt> 
<dd>allocated file size, the default is 0. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--dirmany-ops N</b></dt> 
<dd>stop dirmany stressors after N empty files have been created.</dd>
</dl> <dl> 
<dt><b>Dnotify stressor</b></dt> 

</dl> <dl> 
<dt><b>--dnotify N</b></dt> 
<dd>start N workers performing file system activities such as making/deleting files/directories, renaming files, etc. to stress exercise the various dnotify events (Linux only).</dd> 
<dt><b>--dnotify-ops N</b></dt> 
<dd>stop dnotify stress workers after N dnotify bogo operations.</dd>
</dl> <dl> 
<dt><b>Dup stressor</b></dt> 

</dl> <dl> 
<dt><b>--dup N</b></dt> 
<dd>start N workers that perform <a href="/docs/linux/man/2-dup/">dup</a>(2) and then <a href="/docs/linux/man/2-close/">close</a>(2) operations on /dev/zero. The maximum opens at one time is system defined, so the test will run up to this maximum, or 65536 open file descriptors, whichever comes first.</dd> 
<dt><b>--dup-ops N</b></dt> 
<dd>stop the dup stress workers after N bogo open operations.</dd>
</dl> <dl> 
<dt><b>Dynamic libraries loading stressor</b></dt> 

</dl> <dl> 
<dt><b>--dynlib N</b></dt> 
<dd>start N workers that dynamically load and unload various shared libraries. This exercises memory mapping and dynamic code loading and symbol lookups. See <a href="/docs/linux/man/3-dlopen/">dlopen</a>(3) for more details of this mechanism.</dd> 
<dt><b>--dynlib-ops N</b></dt> 
<dd>stop workers after N bogo load/unload cycles.</dd>
</dl> <dl> 
<dt><b>Easy CPU opcode stressor</b></dt> 

</dl> <dl> 
<dt><b>--easy-opcode N</b></dt> 
<dd>start N workers that exercise 64 continuous pages of randomly selected simple CPU opcodes. For example, for x86 processors this just exercises single byte opcodes such as nop and op-codes that set/clear CPU flags to put pressure on the front-end decoder and instruction cache. For RISC processors opcodes such as nop and simple register moves to/from the same registers are used. Smart emulators may remove some of these opcodes (e.g. move r0,r0) and hence opcode rates may be artificially high.</dd> 
<dt><b>--easy-opcode-ops N</b></dt> 
<dd>stop after N executions of 64 continuous pages of opcodes.</dd>
</dl> <dl> 
<dt><b>Eigen C++ matrix library stressor</b></dt> 

</dl> <dl> 
<dt><b>--eigen N</b></dt> 
<dd>start N workers that exercise the Eigen C++ matrix library for 2D matrix addition, multiplication, determinant, inverse and transpose operations on long double, double and float matrices. This currently is only available for gcc/g++ builds.</dd> 
<dt><b>--eigen-method method</b></dt> 
<dd>select the floating point method to use, available methods are:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the Eigen 2D matrix operations</td> </tr> <tr> <td>add-longdouble</td> <td>addition of two matrices of long double floating point values</td> </tr> <tr> <td>add-double</td> <td>addition of two matrices of double floating point values</td> </tr> <tr> <td>add-float</td> <td>addition of two matrices of floating point values</td> </tr> <tr> <td>determinant-longdouble</td> <td>determinant of matrix of long double floating point values</td> </tr> <tr> <td>determinant-double</td> <td>determinant of matrix of double floating point values</td> </tr> <tr> <td>determinant-float</td> <td>determinant of matrix of floating point values</td> </tr> <tr> <td>inverse-longdouble</td> <td>inverse of matrix of long double floating point values</td> </tr> <tr> <td>inverse-double</td> <td>inverse of matrix of double floating point values</td> </tr> <tr> <td>inverse-float</td> <td>inverse of matrix of floating point values</td> </tr> <tr> <td>multiply-longdouble</td> <td>multiplication of two matrices of long double floating point values</td> </tr> <tr> <td>multiply-double</td> <td>multiplication of two matrices of double floating point values</td> </tr> <tr> <td>multiply-float</td> <td>multiplication of two matrices of floating point values</td> </tr> <tr> <td>transpose-longdouble</td> <td>transpose of matrix of long double floating point values</td> </tr> <tr> <td>transpose-double</td> <td>transpose of matrix of double floating point values</td> </tr> <tr> <td>transpose-float</td> <td>transpose of matrix of floating point values</td> </tr> </table> </dd> 
<dt><b>--eigen-ops N</b></dt> 
<dd>stop after N Eigen matrix computations</dd> 
<dt><b>--eigen-size N</b></dt> 
<dd>specify the 2D matrix size N × N. The default is a 32 × 32 matrix.</dd>
</dl> <dl> 
<dt><b>EFI variables stressor</b></dt> 

</dl> <dl> 
<dt><b>--efivar N</b></dt> 
<dd>start N workers that exercise the Linux /sys/firmware/efi/efivars and /sys/firmware/efi/vars interfaces by reading the EFI variables. This is a Linux only stress test for platforms that support the EFI vars interface and may require the CAP_SYS_ADMIN capability.</dd> 
<dt><b>--efivar-ops N</b></dt> 
<dd>stop the efivar stressors after N EFI variable read operations.</dd>
</dl> <dl> 
<dt><b>Non-functional system call (ENOSYS) stressor</b></dt> 

</dl> <dl> 
<dt><b>--enosys N</b></dt> 
<dd>start N workers that exercise non-functional system call numbers. This calls a wide range of system call numbers to see if it can break a system where these are not wired up correctly. It also keeps track of system calls that exist (ones that don't return ENOSYS) so that it can focus on purely finding and exercising non-functional system calls. This stressor exercises system calls from 0 to __NR_syscalls + 1024, random system calls within constrained in the ranges of 0 to 2↑8, 2↑16, 2↑24, 2↑32, 2↑40, 2↑48, 2↑56 and 2↑64 bits, high system call numbers and various other bit patterns to try to get wide coverage. To keep the environment clean, each system call being tested runs in a child process with reduced capabilities.</dd> 
<dt><b>--enosys-ops N</b></dt> 
<dd>stop after N bogo enosys system call attempts</dd>
</dl> <dl> 
<dt><b>Environment variables stressor</b></dt> 

</dl> <dl> 
<dt><b>--env N</b></dt> 
<dd>start N workers that create numerous large environment variables to try to trigger out of memory conditions using <a href="/docs/linux/man/3-setenv/">setenv</a>(3). If ENOMEM occurs then the environment is emptied and another memory filling retry occurs. The process is restarted if it is killed by the Out Of Memory (OOM) killer.</dd> 
<dt><b>--env-ops N</b></dt> 
<dd>stop after N bogo setenv/unsetenv attempts.</dd>
</dl> <dl> 
<dt><b>Epoll stressor</b></dt> 

</dl> <dl> 
<dt><b>--epoll N</b></dt> 
<dd>start N workers that perform various related socket stress activity using <a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a>(2) to monitor and handle new connections. This involves client/server processes performing rapid connect, send/receives and disconnects on the local host. Using epoll allows a large number of connections to be efficiently handled, however, this can lead to the connection table filling up and blocking further socket connections, hence impacting on the epoll bogo op stats. For ipv4 and ipv6 domains, multiple servers are spawned on multiple ports. The epoll stressor is for Linux only.</dd> 
<dt><b>--epoll-domain D</b></dt> 
<dd>specify the domain to use, the default is unix (aka local). Currently ipv4, ipv6 and unix are supported.</dd> 
<dt><b>--epoll-ops N</b></dt> 
<dd>stop epoll workers after N bogo operations.</dd> 
<dt><b>--epoll-port P</b></dt> 
<dd>start at socket port P. For N epoll worker processes, ports P to (P × 4) − 1 are used for ipv4, ipv6 domains and ports P to P − 1 are used for the unix domain. Ports wrapped to keep in range of 1024 to 65535. The default port is port 49408.</dd> 
<dt><b>--epoll-sockets N</b></dt> 
<dd>specify the maximum number of concurrently open sockets allowed in the server. Setting a high value impacts on memory usage and may trigger out of memory conditions.</dd>
</dl> <dl> 
<dt><b>Many epoll file descriptors stressor</b></dt> 

</dl> <dl> 
<dt><b>--epollmany N</b></dt> 
<dd>start N workers that exercise many file descriptors using <a href="/docs/linux/man/2-epoll_create1/">epoll_create1</a>(2) and <a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a>(2). Each new epoll file descriptor had added to it up to 16 pipe file descriptors and previously created epoll file descriptors, creating nested epoll events. This exercises internal kernel epoll lock contention.</dd> 
<dt><b>--epollmany-delete</b></dt> 
<dd>by default file descriptors added to an epoll file descriptor are automatically deleted when the file descriptor is closed. This option performs an explicit <a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a>(2) EPOLL_CTL_DEL on each file descriptor.</dd> 
<dt><b>--epollmany-fds</b></dt> 
<dd>specify number of file descriptors to created via <a href="/docs/linux/man/2-epoll_create1/">epoll_create1</a>(2). The default is 512, with a range of 1 to 1000000.</dd> 
<dt><b>--epollmany-ops N</b></dt> 
<dd>stop after N <a href="/docs/linux/man/2-epoll_create1/">epoll_create1</a>(2) operations</dd>
</dl> <dl> 
<dt><b>Ethernet packet sniffer</b></dt> 

</dl> <dl> 
<dt><b>--eth-sniff N</b></dt> 
<dd>start N stressors that sniff ethernet packets. The --metrics option will show the data count in kilobytes of commonly used IPv4 and IPv6 protocols. Linux only and requires CAP_NET_RAW capability.</dd> 
<dt><b>--eth-sniff-ops N</b></dt> 
<dd>stop after N bogo ethernet packet sniffs.</dd>
</dl> <dl> 
<dt><b>Event file descriptor (eventfd) stressor</b></dt> 

</dl> <dl> 
<dt><b>--eventfd N</b></dt> 
<dd>start N parent and child worker processes that read and write 8 byte event messages between them via the eventfd mechanism (Linux only).</dd> 
<dt><b>--eventfd-nonblock</b></dt> 
<dd>enable EFD_NONBLOCK to allow non-blocking on the event file descriptor. This will cause reads and writes to return with EAGAIN rather than blocking and hence causing a high rate of polling I/O.</dd> 
<dt><b>--eventfd-ops N</b></dt> 
<dd>stop eventfd workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>Exec processes stressor</b></dt> 

</dl> <dl> 
<dt><b>--exec N</b></dt> 
<dd>start N workers continually forking children that exec stress-ng and then exit almost immediately. If a system has pthread support then 1 in 4 of the exec's will be from inside a pthread to exercise exec'ing from inside a pthread context.</dd> 
<dt><b>--exec-fork-method [ clone | fork | rfork | spawn | vfork ]</b></dt> 
<dd>select the process creation method using <a href="/docs/linux/man/2-clone/">clone</a>(2), <a href="/docs/linux/man/2-fork/">fork</a>(2), BSD rfork(2), <a href="/docs/linux/man/3-posix_spawn/">posix_spawn</a>(3) or <a href="/docs/linux/man/2-vfork/">vfork</a>(2). Note that vfork will only exec programs using execve due to the constraints on the shared stack between the parent and the child process.</dd> 
<dt><b>--exec-max P</b></dt> 
<dd>create P child processes that exec stress-ng and then wait for them to exit per iteration. The default is 4096; higher values may create many temporary zombie processes that are waiting to be reaped. One can potentially fill up the process table using high values for --exec-max and --exec.</dd> 
<dt><b>--exec-method [ all | execve | execveat | fexecve ]</b></dt> 
<dd>select the exec system call to use; all will perform a random choice between <a href="/docs/linux/man/2-execve/">execve</a>(2), <a href="/docs/linux/man/2-execveat/">execveat</a>(2) and <a href="/docs/linux/man/3-fexecve/">fexecve</a>(3), execve will use <a href="/docs/linux/man/2-execve/">execve</a>(2), execveat will use <a href="/docs/linux/man/2-execveat/">execveat</a>(2) (if available) and fexecve will use <a href="/docs/linux/man/3-fexecve/">fexecve</a>(3) (if available).</dd> 
<dt><b>--exec-no-pthread</b></dt> 
<dd>do not use <a href="/docs/linux/man/3-pthread_create/">pthread_create</a>(3).</dd> 
<dt><b>--exec-ops N</b></dt> 
<dd>stop exec stress workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>Exiting pthread groups stressor</b></dt> 

</dl> <dl> 
<dt><b>--exit-group N</b></dt> 
<dd>start N workers that create 16 pthreads and terminate the pthreads and the controlling child process using <a href="/docs/linux/man/2-exit_group/">exit_group</a>(2). (Linux only stressor).</dd> 
<dt><b>--exit-group-ops N</b></dt> 
<dd>stop after N iterations of pthread creation and deletion loops.</dd>
</dl> <dl> 
<dt><b>Exponential functions</b></dt> 

</dl> <dl> 
<dt><b>--expmath N</b></dt> 
<dd>start N workers that exercise various exponential functions with input values 0 to 1 in steps of 0.001; the results are sanity checked to ensure no variation occurs after each round of 10000 computations.</dd> 
<dt><b>--expmath-ops N</b></dt> 
<dd>stop after N exponential bogo-operation loops.</dd> 
<dt><b>--expmath-method method</b></dt> 
<dd>specify an exponential function to exercise. Available exponential stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below exponential functions methods</td> </tr> <tr> <td>cexp</td> <td>double complex natural exponential</td> </tr> <tr> <td>cexpf</td> <td>float complex natural exponential</td> </tr> <tr> <td>cexpl</td> <td>long double complex natural exponential</td> </tr> <tr> <td>exp</td> <td>double natural exponential</td> </tr> <tr> <td>expf</td> <td>float natural exponential</td> </tr> <tr> <td>expl</td> <td>long double natural exponential</td> </tr> <tr> <td>exp10</td> <td>double base-10 exponential</td> </tr> <tr> <td>exp10f</td> <td>float base-10 exponential</td> </tr> <tr> <td>exp10l</td> <td>long double base-10 exponential</td> </tr> <tr> <td>exp2</td> <td>double base-2 exponential</td> </tr> <tr> <td>exp2f</td> <td>float base-2 exponential</td> </tr> <tr> <td>exp2l</td> <td>long double base-2 exponential</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>Factorization of large integers stressor</b></dt> 

</dl> <dl> 
<dt><b>--factor N</b></dt> 
<dd>start N workers that factorize large integers using the GNU Multiple Precision Arithmetic Library. Randomized values to be factorized are computed so that an N digit value is comprised of about 0.4 × N random factors, for N &gt; 100. The default number of digits in the value to be factorized is 10.</dd> 
<dt><b>--factor-digits N</b></dt> 
<dd>select the number of digits in the values to be factorized. Range 8 to 100000000 digits, default is 10.</dd> 
<dt><b>--factor-ops N</b></dt> 
<dd>stop after N factorizations.</dd>
</dl> <dl> 
<dt><b>File space allocation (fallocate) stressor</b></dt> 

</dl> <dl> 
<dt><b>-F N, --fallocate N</b></dt> 
<dd>start N workers continually fallocating (preallocating file space) and ftruncating (file truncating) temporary files. If the file is larger than the free space, fallocate will produce an ENOSPC error which is ignored by this stressor.</dd> 
<dt><b>--fallocate-bytes N</b></dt> 
<dd>allocated file size, the default is 1 GB. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--fallocate-ops N</b></dt> 
<dd>stop fallocate stress workers after N bogo fallocate operations.</dd>
</dl> <dl> 
<dt><b>Filesystem notification (fanotify) stressor</b></dt> 

</dl> <dl> 
<dt><b>--fanotify N</b></dt> 
<dd>start N workers performing file system activities such as creating, opening, writing, reading and unlinking files to exercise the fanotify event monitoring interface (Linux only). Each stressor runs a child process to generate file events and a parent process to read file events using fanotify. Has to be run with CAP_SYS_ADMIN capability.</dd> 
<dt><b>--fanotify-ops N</b></dt> 
<dd>stop fanotify stress workers after N bogo fanotify events.</dd>
</dl> <dl> 
<dt><b>CPU branching instruction cache stressor</b></dt> 

</dl> <dl> 
<dt><b>--far-branch N</b></dt> 
<dd>start N workers that exercise calls to tens of thousands of functions that are relatively far from the caller. All functions are 1 op instructions that return to the caller. The functions are placed in pages that are memory mapped with a wide spread of fixed virtual addresses. Function calls are pre-shuffled to create a randomized mix of addresses to call. This stresses the instruction cache and any instruction TLBs.</dd> 
<dt><b>--far-branch-flush</b></dt> 
<dd>attempt to periodically flush instruction cache to produce instruction cache misses.</dd> 
<dt><b>--far-branch-ops N</b></dt> 
<dd>stop after N far branch bogo-ops. One full cycle of calling all the tens of thousands of functions equates to one bogo-op.</dd> 
<dt><b>--far-branch-pageout</b></dt> 
<dd>where possible pageout and soft-offline randomly selected pages that contain the far branch functions. This uses <a href="/docs/linux/man/2-madvise/">madvise</a>(2) MADV_PAGEOUT and MADV_SOFT_OFFLINE to perform these actions.</dd> 
<dt><b>--far-branch-pages N</b></dt> 
<dd>specify the number of pages to allocate for far branch functions. The number for functions per page depends on the processor architecture, for example, x86 will have 4096 x 1 byte return instructions per 4 K page, whereas SPARC64 will have only 512 x 8 byte return instructions per 4 K page.</dd>
</dl> <dl> 
<dt><b>Page fault stressor</b></dt> 

</dl> <dl> 
<dt><b>--fault N</b></dt> 
<dd>start N workers that generate minor and major page faults.</dd> 
<dt><b>--fault-ops N</b></dt> 
<dd>stop the page fault workers after N bogo page fault operations.</dd>
</dl> <dl> 
<dt><b>Fcntl stressor</b></dt> 

</dl> <dl> 
<dt><b>--fcntl N</b></dt> 
<dd>start N workers that perform <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) calls with various commands. The exercised commands (if available) are: F_CREATED_QUERY, F_DUPFD, F_DUPFD_CLOEXEC, F_GETFD, F_SETFD, F_GETFL, F_SETFL, F_GETOWN, F_SETOWN, F_GETOWN_EX, F_SETOWN_EX, F_GETSIG, F_SETSIG, F_GETOWNER_UIDS, F_GETLEASE, F_GETLK, F_SETLK, F_SETLKW, F_UNLCK, F_OFD_GETLK, F_OFD_SETLK, F_OFD_SETLKW, F_GET_FILE_RW_HINT, F_SET_FILE_RW_HINT, F_GET_RW_HINT and F_SET_RW_HINT.</dd> 
<dt><b>--fcntl-ops N</b></dt> 
<dd>stop the fcntl workers after N bogo fcntl operations.</dd>
</dl> <dl> 
<dt><b>File descriptor abusing stressor</b></dt> 

</dl> <dl> 
<dt><b>--fd-abuse N</b></dt> 
<dd>start N workers that open file descriptors using various ways (file, dup, socket, pipe, timerfd, pidfd, userfaultfd, etc.) and perform valid and invalid file operations on these descriptors. This exercises a mix of successful and failed file operations on a wide range of file descriptor types.</dd> 
<dt><b>--fd-abuse-ops N</b></dt> 
<dd>stop after N file abuse file operation bogo-ops.</dd>
</dl> <dl> 
<dt><b>File descriptor duplication and closing stressor</b></dt> 

</dl> <dl> 
<dt><b>--fd-fork N</b></dt> 
<dd>start N workers that open files using <a href="/docs/linux/man/2-dup/">dup</a>(2) on a file (/dev/zero by default) and then copies these using multiple fork'd child processes and closes them with the fast clone_range(2) or <a href="/docs/linux/man/2-close/">close</a>(2) or by directly ending the processes using _exit(2). For every bogo-op, the stressor attempts to <a href="/docs/linux/man/2-dup/">dup</a>(2) another 10000 file descriptors up to the maximum allowed, fork 8 child processes that then close their copies of the file descriptors.</dd> 
<dt><b>--fd-fork-fds N</b></dt> 
<dd>specify maximum number of file descriptors to be opened. The default is 2 million, with a range of 1000 to 16 million. The actual number used may be less depending on the system defined limits of the number of open files per process.</dd> 
<dt><b>--fd-fork-file [ null | random | stdin | stdout | zero ]</b></dt> 
<dd>specify file to dup: null for /dev/null, random for /dev/random, stdin for standard input, stdout for standard output, zero for /dev/zero. The default is /dev/zero.</dd> 
<dt><b>--fd-fork-ops N</b></dt> 
<dd>stop after N rounds of 10000 dups, forking/closing/exiting and waiting for the child processes. Note that the bogo-ops metric rate will slow down over time as this stressor increases the number of open files per bogo-loop and this increases the fork and close run times.</dd>
</dl> <dl> 
<dt><b>File descriptor race stressor</b></dt> 

</dl> <dl> 
<dt><b>--fd-race N</b></dt> 
<dd>start N workers that attempt to force race conditions on opened file descriptors. Opened file descriptors are passed from a server to a client over a socket. At periodic intervals batches of the file descriptors are duplicated by creating multiple pthreads and then closed en-masse with synchronized pthread termination. Also other concurrent pthreads exercise various file based system calls on file descriptors that are in the process of being created. By default a single file is used for the open calls, however /dev and /proc files can be exercised using the appropriate fd-race options.</dd> 
<dt><b>--fd-race-dev</b></dt> 
<dd>exercise /dev files for race conditions.</dd> 
<dt><b>--fd-race-race-ops N</b></dt> 
<dd>stop after N file descriptors have been exercised.</dd> 
<dt><b>--fd-race-proc</b></dt> 
<dd>exercise /proc files for race conditions.</dd>
</dl> <dl> 
<dt><b>Fibonacci search stressor</b></dt> 

</dl> <dl> 
<dt><b>--fibsearch N</b></dt> 
<dd>start N workers that use a search a sorted array of 32 bit integers using a Fibonacci search. A Fibonacci search is similar to a bsearch except that it uses the Fibonacci series to divide the search into unequal sized spaces. It avoids the costly division operator found in bsearches and examines closer elements on each search step so there is a slight compute and cache advantage over bsearch. By default, there are 65536 elements in the array. This is a useful method to exercise random access of memory and processor cache.</dd> 
<dt><b>--fibsearch-ops N</b></dt> 
<dd>stop the fibsearch worker after N bogo fibsearch operations are completed.</dd> 
<dt><b>--fibsearch-size N</b></dt> 
<dd>specify the size (number of 32 bit integers) in the array to fibsearch. Size can be from 1 K to 4 M.</dd>
</dl> <dl> 
<dt><b>File extent (fiemap) stressor</b></dt> 

</dl> <dl> 
<dt><b>--fiemap N</b></dt> 
<dd>start N workers that each create a file with many randomly changing extents and has 4 child processes per worker that gather the extent information using the FS_IOC_FIEMAP <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2).</dd> 
<dt><b>--fiemap-bytes N</b></dt> 
<dd>specify the size of the fiemap'd file in bytes. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g. Larger files will contain more extents, causing more stress when gathering extent information.</dd> 
<dt><b>--fiemap-ops N</b></dt> 
<dd>stop after N fiemap bogo operations.</dd>
</dl> <dl> 
<dt><b>FIFO named pipe stressor</b></dt> 

</dl> <dl> 
<dt><b>--fifo N</b></dt> 
<dd>start N workers that exercise a named pipe by transmitting 64 bit integers.</dd> 
<dt><b>--fifo-data-size N</b></dt> 
<dd>set the byte size of the fifo write/reads, default is 8, range 8..4096.</dd> 
<dt><b>--fifo-ops N</b></dt> 
<dd>stop fifo workers after N bogo pipe write operations.</dd> 
<dt><b>--fifo-readers N</b></dt> 
<dd>for each worker, create N fifo reader workers that read the named pipe using simple blocking reads. The default is 4, range 1..64.</dd>
</dl> <dl> 
<dt><b>File I/O control (ioctl) stressor</b></dt> 

</dl> <dl> 
<dt><b>--file-ioctl N</b></dt> 
<dd>start N workers that exercise various file specific <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls. This will attempt to use the FIONBIO, FIOQSIZE, FIGETBSZ, FIOCLEX, FIONCLEX, FIONBIO, FIOASYNC, FIOQSIZE, FIFREEZE, FITHAW, FICLONE, FICLONERANGE, FIONREAD, FIONWRITE and FS_IOC_RESVSP ioctls if these are defined.</dd> 
<dt><b>--file-ioctl-ops N</b></dt> 
<dd>stop file-ioctl workers after N file ioctl bogo operations.</dd>
</dl> <dl> 
<dt><b>File hole and file extents stressor</b></dt> 

</dl> <dl> 
<dt><b>--filehole N</b></dt> 
<dd>start N workers that write data, create file holes and zero fill a 16 MB file. Where available, this uses <a href="/docs/linux/man/2-fallocate/">fallocate</a>(2) FALLOC_FL_PUNCH_HOLE and FALLOC_FL_ZERO_RANGE as well as data writing to create holes and also write zero and write random data to the file. The data and holes are placed in the file in reverse order, then in random order then forward order to try and create multiple file extents. Every 1024 writes the data is fsync'd for periodic forced data flushing. Holes and data sizes are based on the page size.</dd> 
<dt><b>--filehole-bytes N</b></dt> 
<dd>set maximum size of each file for each filehole worker process, the default is 16 MB. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--filehole-defrag</b></dt> 
<dd>perform a naïve file defragment by copying a new version of the file to remove multiple extents and use the copy.</dd> 
<dt><b>--filehole-ops N</b></dt> 
<dd>stop filehole workers after N rounds of bogo write/fallocate operations.</dd>
</dl> <dl> 
<dt><b>Filename stressor</b></dt> 

</dl> <dl> 
<dt><b>--filename N</b></dt> 
<dd>start N workers that exercise file creation using various length filenames containing a range of allowed filename characters. This will try to see if it can exceed the file system allowed filename length was well as test various filename lengths between 1 and the maximum allowed by the file system.</dd> 
<dt><b>--filename-ops N</b></dt> 
<dd>stop filename workers after N bogo filename tests.</dd> 
<dt><b>--filename-opts opt</b></dt> 
<dd>use characters in the filename based on option `opt'. Valid options are:  <table> <tr> <td><b>Option</b></td> <td><b>Description</b></td> </tr> <tr> <td>probe</td> <td>default option, probe the file system for valid allowed characters in a file name and use these</td> </tr> <tr> <td>posix</td> <td>use characters as specified by The Open Group Base Specifications Issue 7, POSIX.1-2008, 3.278 Portable Filename Character Set</td> </tr> <tr> <td>ext</td> <td>use characters allowed by the ext2, ext3, ext4 file systems, namely any 8 bit character apart from NUL and /</td> </tr> <tr> <td>utf8</td> <td>use strict utf8 characters in filename</td> </tr> <tr> <td>urf8-like</td> <td>use utf8 like characters with illegal utf8 encodings when generating random filenames</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>File race stressor</b></dt> 

</dl> <dl> 
<dt><b>--filerace N</b></dt> 
<dd>start N workers that each run 8 concurrent processes that exercise a randomized set of file related system calls on 64 random files. This attempts to trip any file system race conditions while files are being operated upon. The randomized operations will cause some invalid file operations to fail, these failures are silently ignored.</dd> 
<dt><b>--filerace-procs N</b></dt> 
<dd>specify the number of child processes per worker to spawn to exercise the file racing. Note that the main stressor process plus the the child processes makes up the total number of concurrent processes runniner per stressor instance. The range is 1 to 64, with a default of 7.</dd> 
<dt><b>--filerace-ops N</b></dt> 
<dd>stop after N randomized file bogo-operations, this is not a reliable metric of performance because of the highly randomized actions occurring on randomly selected files.</dd>
</dl> <dl> 
<dt><b>Single cacheline coherency scalability stressor</b></dt> 

</dl> <dl> 
<dt><b>--flipflop N</b></dt> 
<dd>start N workers where each worker creates two groups of threads of the same size where each group is affined to a set of CPUs. A continuous bitmap that has enough bits for each thread pair is exercised, each thread pair tries to flip/flop their specific bit using cmpxchg (compare/exchange); one thread tries to flip the bit from 0 to 1 and the other tries to flop the bit from 1 to 0. This stressor makes threads compete on the same cacheline and measures the total number of flip/flop operations and the distribution of successful flip/flops among the threads (to see if thread pairs get starved in favour of others).</dd> 
<dt><b>--flipflop-bits N</b></dt> 
<dd>specifies number of bits in the bitmap (and hence number of flip/flop thread pairs).</dd> 
<dt><b>--flipflop-taskset1 list</b></dt> 
<dd>list of CPUs to affine the flip threads to. Refer to the --taskset option description for the syntax of the list argument.</dd> 
<dt><b>--flipflop-taskset2 list</b></dt> 
<dd>list of CPUs to affine the flop threads to. Refer to the --taskset option description for the syntax of the list argument.</dd> 
<dt><b>--flipflop-ops N</b></dt> 
<dd>stop after N bogo-ops, in this case a bogo-op is 100000 flip-flop operations.</dd>
</dl> <dl> 
<dt><b>BSD File locking (flock) stressor</b></dt> 

</dl> <dl> 
<dt><b>--flock N</b></dt> 
<dd>start N workers locking on a single file.</dd> 
<dt><b>--flock-ops N</b></dt> 
<dd>stop flock stress workers after N bogo flock operations.</dd>
</dl> <dl> 
<dt><b>Cache flushing stressor</b></dt> 

</dl> <dl> 
<dt><b>--flushcache N</b></dt> 
<dd>start N workers that flush the data and instruction cache (where possible). Some architectures may not support cache flushing on either cache, in which case these become no-ops.</dd> 
<dt><b>--flushcache-d-bytes N</b></dt> 
<dd>specify size of data region to be data flushed, range 1K to 4GB with a default of the lower level data cache size. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--flushcache-i-bytes N</b></dt> 
<dd>specify size of instruction region be instruction flushed, range 1K to 4GB with a default of the level 1 instruction cache size. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--flushcache-ops N</b></dt> 
<dd>stop after N cache flush iterations.</dd>
</dl> <dl> 
<dt><b>Fused Multiply/Add floating point operations (fma) stressor</b></dt> 

</dl> <dl> 
<dt><b>--fma N</b></dt> 
<dd>start N workers that exercise single and double precision floating point multiplication and add operations on arrays of 512 floating point values. For more modern processors (Intel Haswell, AMD Bulldozer and Piledriver) and modern C compilers these operations will be performed by fused-multiply-add (fma3) opcodes. Operations used are:  <table> <tr> <td>a = (a × b) + c</td> </tr> <tr> <td>a = (b × a) + c</td> </tr> <tr> <td>a = (b × c) + a</td> </tr> <tr> <td>a = (a × b) − c</td> </tr> <tr> <td>a = (b × a) − c</td> </tr> <tr> <td>a = (b × c) − a</td> </tr> </table> </dd> 
<dt><b>--fma-libc</b></dt> 
<dd>use libc fma math functions if they are available. These use either the libc FMA macros if defined, the __builtin libc functions or the fma libc functions. Generally these are slower than directly multiply/add fused code generated by the compiler.</dd> 
<dt><b>--fma-ops N</b></dt> 
<dd>stop after N bogo-loops of the 3 above operations on 512 single and double precision floating point numbers.</dd>
</dl> <dl> 
<dt><b>Process forking stressor</b></dt> 

</dl> <dl> 
<dt><b>-f N, --fork N</b></dt> 
<dd>start N workers continually forking children that immediately exit.</dd> 
<dt><b>--fork-max P</b></dt> 
<dd>create P child processes and then wait for them to exit per iteration. The default is just 1; higher values will create many temporary zombie processes that are waiting to be reaped. One can potentially fill up the process table using high values for --fork-max and --fork.</dd> 
<dt><b>--fork-ops N</b></dt> 
<dd>stop fork stress workers after N bogo operations.</dd> 
<dt><b>--fork-pageout</b></dt> 
<dd>enable force paging-out of memory resident pages in fork stressor instances.</dd> 
<dt><b>--fork-unmap</b></dt> 
<dd>attempt to unmap unused non-memory resident shared library pages to attempt to reduce anonymous vma copying. This is an ugly hack for benchmarking reduced vma copying and not guaranteed to work. Linux only.</dd> 
<dt><b>--fork-vm</b></dt> 
<dd>enable detrimental performance virtual memory advice using <a href="/docs/linux/man/2-madvise/">madvise</a>(2) on all pages of the forked process. Where possible this will try to set every page in the new process with using <a href="/docs/linux/man/2-madvise/">madvise</a>(2) MADV_MERGEABLE, MADV_WILLNEED, MADV_HUGEPAGE and MADV_RANDOM flags. Linux only.</dd>
</dl> <dl> 
<dt><b>Heavy process forking stressor</b></dt> 

</dl> <dl> 
<dt><b>--forkheavy N</b></dt> 
<dd>start N workers that fork child processes from a parent that has thousands of allocated system resources. The fork becomes a heavyweight operation because it has to duplicate the resource references of the parent. Each stressor instance creates and reaps up to 4096 child processes that are created and reaped in a first-in first-out manner.</dd> 
<dt><b>--forkheavy-allocs N</b></dt> 
<dd>attempt N resource allocation loops per stressor instance. Resources include pipes, file descriptors, memory mappings, pthreads, timers, ptys, semaphores, message queues and temporary files. These create heavyweight processes that are more time expensive to fork from. The default is 16384.</dd> 
<dt><b>--forkheavy-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) future allocated pages into memory causing more memory pressure. If mlock(MCL_FUTURE) is implemented then this will stop new brk pages from being swapped out.</dd> 
<dt><b>--forkheavy-ops N</b></dt> 
<dd>stop after N fork calls.</dd> 
<dt><b>--forkheavy-procs N</b></dt> 
<dd>attempt to fork N processes per stressor. The default is 4096 processes.</dd>
</dl> <dl> 
<dt><b>Floating point operations stressor</b></dt> 

</dl> <dl> 
<dt><b>--fp N</b></dt> 
<dd>start N workers that exercise addition, multiplication and division operations on a range of floating point types. For each type, 8 floating point values are operated upon 65536 times in a loop per bogo op.</dd> 
<dt><b>--fp-method method</b></dt> 
<dd>select the floating point method to use, available methods are:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the following floating point methods:</td> </tr> <tr> <td>float128add</td> <td>128 bit floating point addition</td> </tr> <tr> <td>ibm128add</td> <td>IBM 128 bit floating point addition (powerpc)</td> </tr> <tr> <td>float80add</td> <td>80 bit floating point addition</td> </tr> <tr> <td>float64add</td> <td>64 bit floating point addition</td> </tr> <tr> <td>float32add</td> <td>32 bit binary32 floating point addition</td> </tr> <tr> <td>floatadd</td> <td>floating point addition</td> </tr> <tr> <td>bf16add</td> <td>bf16 floating point addition</td> </tr> <tr> <td>doubleadd</td> <td>double precision floating point addition</td> </tr> <tr> <td>ldoubleadd</td> <td>long double precision floating point addition</td> </tr> <tr> <td>float128sub</td> <td>128 bit floating point subtraction</td> </tr> <tr> <td>ibm128sub</td> <td>IBM 128 bit floating point subtraction (powerpc)</td> </tr> <tr> <td>float80sub</td> <td>80 bit floating point subtraction</td> </tr> <tr> <td>float64sub</td> <td>64 bit floating point subtraction</td> </tr> <tr> <td>float32sub</td> <td>32 bit binary32 floating point subtraction</td> </tr> <tr> <td>floatsub</td> <td>floating point subtraction</td> </tr> <tr> <td>bf16sub</td> <td>bf16 floating point subtraction</td> </tr> <tr> <td>doublesub</td> <td>double precision floating point subtraction</td> </tr> <tr> <td>ldoublesub</td> <td>long double precision floating point subtraction</td> </tr> <tr> <td>float128mul</td> <td>128 bit floating point multiplication</td> </tr> <tr> <td>ibm128mul</td> <td>IBM 128 bit floating point multiplication (powerpc)</td> </tr> <tr> <td>float80mul</td> <td>80 bit floating point multiplication</td> </tr> <tr> <td>float64mul</td> <td>64 bit floating point multiplication</td> </tr> <tr> <td>float32mul</td> <td>32 bit binary32 floating point multiplication</td> </tr> <tr> <td>floatmul</td> <td>floating point multiplication</td> </tr> <tr> <td>bf16mul</td> <td>bf16 floating point multiplication</td> </tr> <tr> <td>doublemul</td> <td>double precision floating point multiplication</td> </tr> <tr> <td>ldoublemul</td> <td>long double precision floating point multiplication</td> </tr> <tr> <td>float128div</td> <td>128 bit floating point division</td> </tr> <tr> <td>ibm128div</td> <td>IBM 128 bit floating point division (powerpc)</td> </tr> <tr> <td>float80div</td> <td>80 bit floating point division</td> </tr> <tr> <td>float64div</td> <td>64 bit floating point division</td> </tr> <tr> <td>float32div</td> <td>32 bit binary32 floating point division</td> </tr> <tr> <td>floatdiv</td> <td>floating point division</td> </tr> <tr> <td>bf16div</td> <td>bf16 floating point division</td> </tr> <tr> <td>doublediv</td> <td>double precision floating point division</td> </tr> <tr> <td>ldoublediv</td> <td>long double precision floating point division</td> </tr> </table> </dd>
</dl> <p>Note that some of these floating point methods may not be available on some systems.</p> <dl> 
<dt><b>--fp-ops N</b></dt> 
<dd>stop after N floating point bogo ops. Note that bogo-ops are counted for just standard float, double and long double floating point types.</dd>
</dl> <dl> 
<dt><b>Floating point exception stressor</b></dt> 

</dl> <dl> 
<dt><b>--fp-error N</b></dt> 
<dd>start N workers that generate floating point exceptions. Computations are performed to force and check for the FE_DIVBYZERO, FE_INEXACT, FE_INVALID, FE_OVERFLOW and FE_UNDERFLOW exceptions. EDOM and ERANGE errors are also checked.</dd> 
<dt><b>--fp-error-ops N</b></dt> 
<dd>stop after N bogo floating point exceptions.</dd>
</dl> <dl> 
<dt><b>Miscellaneous floating point math macro operations</b></dt> 

</dl> <dl> 
<dt><b>--fp-misc N</b></dt> 
<dd>start N workers that exercise the following libm floating point macros: <a href="/docs/linux/man/3-fpclassify/">fpclassify</a>(3), <a href="/docs/linux/man/3-isgreater/">isgreater</a>(3), <a href="/docs/linux/man/3-isgreaterequal/">isgreaterequal</a>(3), <a href="/docs/linux/man/3-isless/">isless</a>(3), <a href="/docs/linux/man/3-islessequal/">islessequal</a>(3), <a href="/docs/linux/man/3-islessgreater/">islessgreater</a>(3), <a href="/docs/linux/man/3-isunordered/">isunordered</a>(3), <a href="/docs/linux/man/3-isfinite/">isfinite</a>(3), <a href="/docs/linux/man/3-isnormal/">isnormal</a>(3), <a href="/docs/linux/man/3-isnan/">isnan</a>(3), <a href="/docs/linux/man/3-isinf/">isinf</a>(3) and <a href="/docs/linux/man/3-signbit/">signbit</a>(3). Float, double and long double floating point values are operated upon using normal, infinite and non-a-number (nan) values.</dd> 
<dt><b>--fp-misc-ops N</b></dt> 
<dd>stop after N bogo floating point math macro operations.</dd>
</dl> <dl> 
<dt><b>Subnormal floating point operations stressor</b></dt> 

</dl> <dl> 
<dt><b>--fp-subnormal N</b></dt> 
<dd>start N workers that exercise addition, multiplication and division operations on a range of floating point types using subnormal floating point values. For each type, floating point values are operated upon 65536 times in a loop per bogo op. Subnormal floating point values are values where the mantissa does not have a leading binary digit 1 and handling them may require a software assist causing a performance impact. Performance may also vary between C implementations because of strategies such as rounding subnormals to zero.</dd> 
<dt><b>--fp-subnormal-method method</b></dt> 
<dd>select the floating point method to use, available methods are:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the following floating point methods:</td> </tr> <tr> <td>floatadd</td> <td>floating point addition</td> </tr> <tr> <td>doubleadd</td> <td>double precision floating point addition</td> </tr> <tr> <td>ldoubleadd</td> <td>long double precision floating point addition</td> </tr> <tr> <td>floatsub</td> <td>floating point subtraction</td> </tr> <tr> <td>doublesub</td> <td>double precision floating point subtraction</td> </tr> <tr> <td>ldoublesub</td> <td>long double precision floating point subtraction</td> </tr> <tr> <td>floatmul</td> <td>floating point multiplication</td> </tr> <tr> <td>doublemul</td> <td>double precision floating point multiplication</td> </tr> <tr> <td>ldoublemul</td> <td>long double precision floating point multiplication</td> </tr> <tr> <td>floatdiv</td> <td>floating point division</td> </tr> <tr> <td>doublediv</td> <td>double precision floating point division</td> </tr> <tr> <td>ldoublediv</td> <td>long double precision floating point division</td> </tr> </table> </dd> 
<dt><b>--fp-subnormal-ops N</b></dt> 
<dd>stop after N floating point subnormal bogo ops.</dd>
</dl> <dl> 
<dt><b>File punch and hole filling stressor</b></dt> 

</dl> <dl> 
<dt><b>--fpunch N</b></dt> 
<dd>start N workers that punch and fill holes in a 16 MB file using five concurrent processes per stressor exercising on the same file. Where available, this uses <a href="/docs/linux/man/2-fallocate/">fallocate</a>(2) FALLOC_FL_KEEP_SIZE, FALLOC_FL_PUNCH_HOLE, FALLOC_FL_ZERO_RANGE, FALLOC_FL_COLLAPSE_RANGE and FALLOC_FL_INSERT_RANGE to make and fill holes across the file to break it into multiple extents.</dd> 
<dt><b>--fpunch-bytes N</b></dt> 
<dd>set maximum size of each file for each fpunch worker process, the default is 16 MB. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--fpunch-ops N</b></dt> 
<dd>stop fpunch workers after N punch and fill bogo operations.</dd>
</dl> <dl> 
<dt><b>Fractal stressor</b></dt> 

</dl> <dl> 
<dt><b>--fractal N</b></dt> 
<dd>start N workers that generate 2D fractals. By default a 1024 x 1024 point Mandelbrot set is computed with a maximum of 256 iterations per point in the iterative compute loop. The fractal is computed row by row with multiple rows shared amongst the N fractal stressor instances. Double precision floating point values are used for the points in the complex set of values. Naïve computation is used with no special algorithmic short-cuts or interpolation.</dd> 
<dt><b>--fractal-iterations N</b></dt> 
<dd>specify the maximum number of iterations for the quadratic map computation of each point, default is 256 iterations.</dd> 
<dt><b>--fractal-method [ julia | mandelbrot ]</b></dt> 
<dd>select the method of fractal generation, Julia set or Mandelbrot set, default is the Mandelbrot set.</dd> 
<dt><b>--fractal-ops N</b></dt> 
<dd>stop after N fractals have been generated.</dd> 
<dt><b>--fractal-sizex N</b></dt> 
<dd>set the maximum width of the fractal, default is 1024 points.</dd> 
<dt><b>--fractal-sizey N</b></dt> 
<dd>set the maximum height of the fractal, default is 1024 points.</dd>
</dl> <dl> 
<dt><b>File size limit stressor</b></dt> 

</dl> <dl> 
<dt><b>--fsize N</b></dt> 
<dd>start N workers that exercise file size limits (via <a href="/docs/linux/man/2-setrlimit/">setrlimit</a>(2) RLIMIT_FSIZE) with file sizes that are fixed, random and powers of 2. The files are truncated and allocated to trigger SIGXFSZ signals.</dd> 
<dt><b>--fsize-ops N</b></dt> 
<dd>stop after N bogo file size test iterations.</dd>
</dl> <dl> 
<dt><b>File stats (fstat) stressor</b></dt> 

</dl> <dl> 
<dt><b>--fstat N</b></dt> 
<dd>start N workers fstat'ing files in a directory (default is /dev).</dd> 
<dt><b>--fstat-dir directory</b></dt> 
<dd>specify the directory to fstat to override the default of /dev. All the files in the directory will be fstat'd repeatedly.</dd> 
<dt><b>--fstat-ops N</b></dt> 
<dd>stop fstat stress workers after N bogo fstat operations.</dd>
</dl> <dl> 
<dt><b>/dev/full stressor</b></dt> 

</dl> <dl> 
<dt><b>--full N</b></dt> 
<dd>start N workers that exercise /dev/full. This attempts to write to the device (which should always produce the error ENOSPC), to read from the device (which should always return a buffer of zeros) and to seek randomly on the device (which should always succeed). (Linux only).</dd> 
<dt><b>--full-ops N</b></dt> 
<dd>stop the stress full workers after N bogo I/O operations.</dd>
</dl> <dl> 
<dt><b>Function argument passing stressor</b></dt> 

</dl> <dl> 
<dt><b>--funccall N</b></dt> 
<dd>start N workers that call functions of 1 through to 9 arguments. By default all functions with a range of argument types are called, however, this can be changed using the --funccall-method option. This exercises stack function argument passing and re-ordering on the stack and in registers.</dd> 
<dt><b>--funccall-ops N</b></dt> 
<dd>stop the funccall workers after N bogo function call operations. Each bogo operation is 1000 calls of functions of 1 through to 9 arguments of the chosen argument type.</dd> 
<dt><b>--funccall-method method</b></dt> 
<dd>specify the method of funccall argument type to be used. The default is all the types but can be one of bool, uint8, uint16, uint32, uint64, uint128, float, double, longdouble, cfloat (complex float), cdouble (complex double), clongdouble (complex long double), float16, float32, float64, float80, float128, decimal32, decimal64 and decimal128. Note that some of these types are only available with specific architectures and compiler versions.</dd>
</dl> <dl> 
<dt><b>Function return stressor</b></dt> 

</dl> <dl> 
<dt><b>--funcret N</b></dt> 
<dd>start N workers that pass and return by value various small to large data types.</dd> 
<dt><b>--funcret-ops N</b></dt> 
<dd>stop the funcret workers after N bogo function call operations.</dd> 
<dt><b>--funcret-method method</b></dt> 
<dd>specify the method of funcret argument type to be used. The default is 'all' but can be one of uint8 uint16 uint32 uint64 uint128 float double longdouble float80 float128 decimal32 decimal64 decimal128 uint8x32 uint8x128 uint64x128 cfloat cdouble clongdouble.</dd>
</dl> <dl> 
<dt><b>Fast mutex (futex) stressor</b></dt> 

</dl> <dl> 
<dt><b>--futex N</b></dt> 
<dd>start N workers that rapidly exercise the futex system call. Each worker has two processes, a futex waiter and a futex waker. The waiter waits with a very small timeout to stress the timeout and rapid polled futex waiting. This is a Linux specific stress option.</dd> 
<dt><b>--futex-ops N</b></dt> 
<dd>stop futex workers after N bogo successful futex wait operations.</dd>
</dl> <dl> 
<dt><b>Gamma functions stressor</b></dt> 

</dl> <dl> 
<dt><b>--gamma N</b></dt> 
<dd>start N workers that exercise tgamma and lgamma libm gamma functions using float, double and long double floating point variants. Each function is exercised 10000 times per bogo-operation. The Gamma function is the integral from 0 to ∞ of t↑(x − 1) e↑-t dt</dd> 
<dt><b>--gamma-method function</b></dt> 
<dd>specify a gamma stress function. By default, all the functions are exercised sequentially, however one can specify just one function to be used if required. Available options are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate through all of the following gamma functions</td> </tr> <tr> <td>lgamma</td> <td>natural logarithm of the absolute value of the Gamma function (double)</td> </tr> <tr> <td>lgammaf</td> <td>natural logarithm of the absolute value of the Gamma function (float)</td> </tr> <tr> <td>lgammal</td> <td>natural logarithm of the absolute value of the Gamma function (long double)</td> </tr> <tr> <td>tgamma</td> <td>Gamma function (double)</td> </tr> <tr> <td>tgammaf</td> <td>Gamma function (float)</td> </tr> <tr> <td>tgammal</td> <td>Gamma function (long double)</td> </tr> </table> </dd> 
<dt><b>--gamma-ops N</b></dt> 
<dd>stop after N bogo-operations.</dd>
</dl> <dl> 
<dt><b>Fetching data from kernel stressor</b></dt> 

</dl> <dl> 
<dt><b>--get N</b></dt> 
<dd>start N workers that call system calls that fetch data from the kernel, currently these are: <a href="/docs/linux/man/2-getpid/">getpid</a>(2), <a href="/docs/linux/man/2-getppid/">getppid</a>(2), <a href="/docs/linux/man/3-getcwd/">getcwd</a>(3), <a href="/docs/linux/man/2-getgid/">getgid</a>(2), <a href="/docs/linux/man/2-getegid/">getegid</a>(2), <a href="/docs/linux/man/2-getuid/">getuid</a>(2), <a href="/docs/linux/man/2-getgroups/">getgroups</a>(2), <a href="/docs/linux/man/2-getpgrp/">getpgrp</a>(2), <a href="/docs/linux/man/2-getpgid/">getpgid</a>(2), <a href="/docs/linux/man/2-getpriority/">getpriority</a>(2), <a href="/docs/linux/man/2-getresgid/">getresgid</a>(2), <a href="/docs/linux/man/2-getresuid/">getresuid</a>(2), <a href="/docs/linux/man/2-getrlimit/">getrlimit</a>(2), <a href="/docs/linux/man/2-prlimit/">prlimit</a>(2), <a href="/docs/linux/man/2-getrusage/">getrusage</a>(2), <a href="/docs/linux/man/2-getsid/">getsid</a>(2), <a href="/docs/linux/man/2-gettid/">gettid</a>(2), <a href="/docs/linux/man/2-getcpu/">getcpu</a>(2), <a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a>(2), <a href="/docs/linux/man/2-uname/">uname</a>(2), <a href="/docs/linux/man/2-adjtimex/">adjtimex</a>(2), <a href="/docs/linux/man/2-sysfs/">sysfs</a>(2). Some of these system calls are OS specific.</dd> 
<dt><b>--get-ops N</b></dt> 
<dd>stop get workers after N bogo get operations.</dd> 
<dt><b>--get-slow-sync</b></dt> 
<dd>attempt to synchronize system calls across the N get workers to try to force forms of locking contention in the kernel on the more complex cases. Each system call is exercised concurrently with the N workers for 0.1 seconds at a time, so it takes 3-4 seconds to work through all the system calls.</dd>
</dl> <dl> 
<dt><b>Get directory entries stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--getdent N</b></dt> 
<dd>start N workers that recursively read directories /proc, /dev/, /tmp, /sys and /run using <a href="/docs/linux/man/2-getdents/">getdents</a>(2) and <a href="/docs/linux/man/2-getdents64/">getdents64</a>(2) (Linux only).</dd> 
<dt><b>--getdent-ops N</b></dt> 
<dd>stop getdent workers after N bogo getdent bogo operations.</dd>
</dl> <dl> 
<dt><b>Random data (getrandom) stressor</b></dt> 

</dl> <dl> 
<dt><b>--getrandom N</b></dt> 
<dd>start N workers that get 8192 random bytes from the /dev/urandom pool using the <a href="/docs/linux/man/2-getrandom/">getrandom</a>(2) system call (Linux) or getentropy(2) (OpenBSD).</dd> 
<dt><b>--getrandom-ops N</b></dt> 
<dd>stop getrandom workers after N bogo get operations.</dd>
</dl> <dl> 
<dt><b>CPU pipeline and branch prediction stressor</b></dt> 

</dl> <dl> 
<dt><b>--goto N</b></dt> 
<dd>start N workers that perform 2048 forward branches (to next instruction) or backward branches (to previous instruction) for each bogo operation loop. By default, every 2048 branches the direction is randomly chosen to be forward or backward. This stressor exercises suboptimal pipelined execution and branch prediction logic.</dd> 
<dt><b>--goto-direction [ forward | backward | random ]</b></dt> 
<dd>select the branching direction in the stressor loop, forward for forward only branching, backward for backward only branching, random for a random choice of forward or random branching every 2048 branches.</dd> 
<dt><b>--goto-ops N</b></dt> 
<dd>stop goto workers after N bogo loops of 2048 branch instructions.</dd>
</dl> <dl> 
<dt><b>GPU opengl stressor</b></dt> 

</dl> <dl> 
<dt><b>--gpu N</b></dt> 
<dd>start N worker that exercise the GPU. This specifies a 2-D texture image that allows the elements of an image array to be read by shaders, and render primitives using an opengl context.</dd> 
<dt><b>--gpu-devnode DEVNAME</b></dt> 
<dd>specify the device node name of the GPU device, the default is /dev/dri/renderD128.</dd> 
<dt><b>--gpu-frag N</b></dt> 
<dd>specify shader core usage per pixel, this sets N loops in the fragment shader.</dd> 
<dt><b>--gpu-ops N</b></dt> 
<dd>stop gpu workers after N render loop operations.</dd> 
<dt><b>--gpu-tex-size N</b></dt> 
<dd>specify upload texture N × N, by default this value is 4096 × 4096.</dd> 
<dt><b>--gpu-xsize X</b></dt> 
<dd>use a framebuffer size of X pixels. The default is 256 pixels.</dd> 
<dt><b>--gpu-ysize Y</b></dt> 
<dd>use a framebuffer size of Y pixels. The default is 256 pixels.</dd> 
<dt><b>--gpu-upload N</b></dt> 
<dd>specify upload texture N times per frame, the default value is 1.</dd>
</dl> <dl> 
<dt><b>Handle stressor</b></dt> 

</dl> <dl> 
<dt><b>--handle N</b></dt> 
<dd>start N workers that exercise the <a href="/docs/linux/man/2-name_to_handle_at/">name_to_handle_at</a>(2) and <a href="/docs/linux/man/2-open_by_handle_at/">open_by_handle_at</a>(2) system calls. (Linux only).</dd> 
<dt><b>--handle-ops N</b></dt> 
<dd>stop after N handle bogo operations.</dd>
</dl> <dl> 
<dt><b>String hashing stressor</b></dt> 

</dl> <dl> 
<dt><b>--hash N</b></dt> 
<dd>start N workers that exercise various hashing functions. Random strings from 1 to 128 bytes are hashed and the hashing rate and chi squared is calculated from the number of hashes performed over a period of time. The chi squared value is the goodness-of-fit measure, it is the actual distribution of items in hash buckets versus the expected distribution of items. Typically a chi squared value close to 1.0 indicates a good hash distribution.</dd> 
<dt><b>--hash-method method</b></dt> 
<dd>specify the hashing method to use, by default all the hashing methods are cycled through. Methods available are:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>cycle through all the hashing methods</td> </tr> <tr> <td>adler32</td> <td>Mark Adler checksum, a modification of the Fletcher checksum</td> </tr> <tr> <td>coffin</td> <td>xor and 5 bit rotate left hash</td> </tr> <tr> <td>coffin32</td> <td>xor and 5 bit rotate left hash with 32 bit fetch optimization</td> </tr> <tr> <td>crc32c</td> <td>compute CRC32C (Castagnoli CRC32) integer hash</td> </tr> <tr> <td>djb2a</td> <td>Dan Bernstein hash using the xor variant</td> </tr> <tr> <td>fnv1a</td> <td>FNV-1a Fowler-Noll-Vo hash using the xor then multiply variant</td> </tr> <tr> <td>jenkin</td> <td>Jenkin's integer hash</td> </tr> <tr> <td>kandr</td> <td>Kernighan and Richie's multiply by 31 and add hash from &quot;The C Programming Language&quot;, 2nd Edition</td> </tr> <tr> <td>knuth</td> <td>Donald E. Knuth's hash from &quot;The Art Of Computer Programming&quot;, Volume 3, chapter 6.4</td> </tr> <tr> <td>loselose</td> <td>Kernighan and Richie's simple hash from &quot;The C Programming Language&quot;, 1st Edition</td> </tr> <tr> <td>mid5</td> <td>xor shift hash of the middle 5 characters of the string. Designed by Colin Ian King</td> </tr> <tr> <td>muladd32</td> <td>simple multiply and add hash using 32 bit math and xor folding of overflow</td> </tr> <tr> <td>muladd64</td> <td>simple multiply and add hash using 64 bit math and xor folding of overflow</td> </tr> <tr> <td>mulxror32</td> <td>32 bit multiply, xor and rotate right. Mangles 32 bits where possible. Designed by Colin Ian King</td> </tr> <tr> <td>mulxror64</td> <td>64 bit multiply, xor and rotate right. 64 Bit version of mulxror32</td> </tr> <tr> <td>murmur3_32</td> <td>Austin Appleby's Murmur3 hash, 32 bit variant</td> </tr> <tr> <td>nhash</td> <td>exim's nhash.</td> </tr> <tr> <td>pjw</td> <td>a non-cryptographic hash function created by Peter J. Weinberger of AT&amp;T Bell Labs, used in UNIX ELF object files</td> </tr> <tr> <td>sdbm</td> <td>sdbm hash as used in the SDBM database and GNU awk</td> </tr> <tr> <td>sedgwick</td> <td>simple hash from Robert Sedgwick's C programming book</td> </tr> <tr> <td>sobel</td> <td>Justin Sobel's bitwise shift hash</td> </tr> <tr> <td>x17</td> <td>multiply by 17 and add. The multiplication can be optimized down to a fast right shift by 4 and add on some architectures</td> </tr> <tr> <td>xor</td> <td>simple rotate shift and xor of values</td> </tr> <tr> <td>xorror32</td> <td>32 bit exclusive-or with right rotate hash, a fast string hash, designed by Colin Ian King</td> </tr> <tr> <td>xorror64</td> <td>64 bit version of xorror32</td> </tr> <tr> <td>xxhash</td> <td>the &quot;Extremely fast&quot; hash in non-streaming mode</td> </tr> </table> </dd> 
<dt><b>--hash-ops N</b></dt> 
<dd>stop after N hashing rounds</dd>
</dl> <dl> 
<dt><b>File-system stressor</b></dt> 

</dl> <dl> 
<dt><b>-d N, --hdd N</b></dt> 
<dd>start N workers continually writing, reading and removing temporary files. The default mode is to stress test sequential writes and reads. With the --aggressive option enabled without any --hdd-opts options the hdd stressor will work through all the --hdd-opt options one by one to cover a range of I/O options.</dd> 
<dt><b>--hdd-bytes N</b></dt> 
<dd>write N bytes for each hdd process, the default is 1 GB. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--hdd-opts list</b></dt> 
<dd>specify various stress test options as a comma separated list. Options are as follows:  <table> <tr> <td><b>Option</b></td> <td><b>Description</b></td> </tr> <tr> <td>direct</td> <td>try to minimize cache effects of the I/O. File I/O writes are performed directly from user space buffers and synchronous transfer is also attempted. To guarantee synchronous I/O, also use the sync option.</td> </tr> <tr> <td>dsync</td> <td>ensure output has been transferred to underlying hardware and file metadata has been updated (using the O_DSYNC open flag). This is equivalent to each <a href="/docs/linux/man/2-write/">write</a>(2) being followed by a call to <a href="/docs/linux/man/2-fdatasync/">fdatasync</a>(2). See also the fdatasync option.</td> </tr> <tr> <td>fadv-dontneed</td> <td>advise kernel to expect the data will not be accessed in the near future.</td> </tr> <tr> <td>fadv-noreuse</td> <td>advise kernel to expect the data to be accessed only once.</td> </tr> <tr> <td>fadv-normal</td> <td>advise kernel there is no explicit access pattern for the data. This is the default advice assumption.</td> </tr> <tr> <td>fadv-rnd</td> <td>advise kernel to expect random access patterns for the data.</td> </tr> <tr> <td>fadv-seq</td> <td>advise kernel to expect sequential access patterns for the data.</td> </tr> <tr> <td>fadv-willneed</td> <td>advise kernel to expect the data to be accessed in the near future.</td> </tr> <tr> <td>fsync</td> <td>flush all modified in-core data after each write to the output device using an explicit <a href="/docs/linux/man/2-fsync/">fsync</a>(2) call.</td> </tr> <tr> <td>fdatasync</td> <td>similar to fsync, but do not flush the modified metadata unless metadata is required for later data reads to be handled correctly. This uses an explicit <a href="/docs/linux/man/2-fdatasync/">fdatasync</a>(2) call.</td> </tr> <tr> <td>iovec</td> <td>use readv/writev multiple buffer I/Os rather than read/write. Instead of 1 read/write operation, the buffer is broken into an iovec of 16 buffers.</td> </tr> <tr> <td>noatime</td> <td>do not update the file last access timestamp, this can reduce metadata writes.</td> </tr> <tr> <td>sync</td> <td>ensure output has been transferred to underlying hardware (using the O_SYNC open flag). This is equivalent to each <a href="/docs/linux/man/2-write/">write</a>(2) being followed by a call to <a href="/docs/linux/man/2-fsync/">fsync</a>(2). See also the fsync option.</td> </tr> <tr> <td>rd-rnd</td> <td>read data randomly.</td> </tr> <tr> <td>rd-seq</td> <td>read data sequentially.</td> </tr> <tr> <td>syncfs</td> <td>write all buffered modifications of file metadata and data on the filesystem that contains the hdd worker files.</td> </tr> <tr> <td>utimes</td> <td>force update of file timestamp which may increase metadata writes.</td> </tr> <tr> <td>wr-rnd</td> <td>write data randomly. The wr-seq option cannot be used at the same time.</td> </tr> <tr> <td>wr-seq</td> <td>write data sequentially. This is the default if no write modes are specified.</td> </tr> </table> </dd>
</dl>
<p>Note that some of these options are mutually exclusive, for example, there can be only one method of writing or reading. Also, fadvise flags may be mutually exclusive, for example fadv-willneed cannot be used with fadv-dontneed.</p>
<dl> 
<dt><b>--hdd-ops N</b></dt> 
<dd>stop hdd stress workers after N bogo operations.</dd> 
<dt><b>--hdd-sleep N</b></dt> 
<dd>sleep for N seconds after each round of hdd I/O operations. A value of zero will sleep forever. Range 0..3600.</dd> 
<dt><b>--hdd-write-size N</b></dt> 
<dd>specify size of each write in bytes. Size can be from 1 byte to 4 MB.</dd>
</dl> <dl> 
<dt><b>BSD heapsort stressor</b></dt> 

</dl> <dl> 
<dt><b>--heapsort N</b></dt> 
<dd>start N workers that sort 32 bit integers using the BSD heapsort.</dd> 
<dt><b>--heapsort-method [ heapsort-libc | heapsort-nonlibc ]</b></dt> 
<dd>select either the libc implementation of heapsort or an optimized implementation of heapsort. The default is the libc implementation if it is available.</dd> 
<dt><b>--heapsort-ops N</b></dt> 
<dd>stop heapsort stress workers after N bogo heapsorts.</dd> 
<dt><b>--heapsort-size N</b></dt> 
<dd>specify number of 32 bit integers to sort, default is 262144 (256 × 1024).</dd>
</dl> <dl> 
<dt><b>High resolution timer stressor</b></dt> 

</dl> <dl> 
<dt><b>--hrtimers N</b></dt> 
<dd>start N workers that exercise high resolution times at a high frequency. Each stressor starts 32 processes that run with random timer intervals of 0..499999 nanoseconds. Running this stressor with appropriate privilege will run these with the SCHED_RR policy.</dd> 
<dt><b>--hrtimers-adjust</b></dt> 
<dd>enable automatic timer rate adjustment to try to maximize the hrtimer frequency. The signal rate is measured every 0.1 seconds and the hrtimer delay is adjusted to try and set the optimal hrtimer delay to generate the highest hrtimer rates.</dd> 
<dt><b>--hrtimers-ops N</b></dt> 
<dd>stop hrtimers stressors after N timer event bogo operations</dd>
</dl> <dl> 
<dt><b>Hashtable searching (hsearch) stressor</b></dt> 

</dl> <dl> 
<dt><b>--hsearch N</b></dt> 
<dd>start N workers that search a 80% full hash table using <a href="/docs/linux/man/3-hsearch/">hsearch</a>(3). By default, there are 8192 elements inserted into the hash table. This is a useful method to exercise access of memory and processor cache.</dd> 
<dt><b>--hsearch-method [ hsearch-libc | hsearch-nonlibc ]</b></dt> 
<dd>select either the libc implementation of hsearch or a slightly optimized non-libc implementation of hsearch. The default is the libc implementation if it exists, otherwise the non-libc version.</dd> 
<dt><b>--hsearch-ops N</b></dt> 
<dd>stop the hsearch workers after N bogo hsearch operations are completed.</dd> 
<dt><b>--hsearch-size N</b></dt> 
<dd>specify the number of hash entries to be inserted into the hash table. Size can be from 1 K to 4 M.</dd>
</dl> <dl> 
<dt><b>Huge page merging and splitting stressor</b></dt> 

</dl> <dl> 
<dt><b>--hugepage N</b></dt> 
<dd>start N workers that exercise page merging (collapsing) and splitting on huge pages with two concurrent threads of execution (one merging and the other splitting). This exercises contention on huge page allocation paths, page table locking, and TLB shootdowns. The stressor selects the smallest reasonable huge page size where possible, with a bias towards 2MB huge pages if supported.</dd> 
<dt><b>--hugepage-dontneed</b></dt> 
<dd>use MADV_DONTNEED where possible to try to split huge pages. There is an added overhead in zero'ing new pages when the huge pages are merged.</dd> 
<dt><b>--hugepage-method [ forward | random | reverse ]</b></dt> 
<dd>select method of selecting the next non-hugepage page to split; forward selects pages working forwards through memory, random selects pages randonly and reverse selects pages working in reverse through memory. The default is random.</dd> 
<dt><b>--hugepage-num N</b></dt> 
<dd>use N huge pages for the allocation. The default is just 2 huge pages per stressor instance.</dd> 
<dt><b>--hugepage-ops</b></dt> 
<dd>stop after N rounds of page merging.</dd> 
<dt><b>--hugepage-remove</b></dt> 
<dd>use MADV_REMOVE where possible to try to split huge pages. There is an added overhead in zero'ing new pages when the huge pages are merged.</dd>
</dl> <dl> 
<dt><b>Hyperbolic functions stressor</b></dt> 

</dl> <dl> 
<dt><b>--hyperbolic N</b></dt> 
<dd>start N workers that exercise sinh, cosh, and tanh libm hyperbolic functions using float, double and long double floating point variants. Each function is exercised 10000 times per bogo-operation.</dd> 
<dt><b>--hyperbolic-method function</b></dt> 
<dd>specify a hyperbolic stress function. By default, all the functions are exercised sequentially, however one can specify just one function to be used if required. Available options are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate through all of the following hyperbolic functions</td> </tr> <tr> <td>cosh</td> <td>hyperbolic cosine (double precision)</td> </tr> <tr> <td>coshf</td> <td>hyperbolic cosine (float precision)</td> </tr> <tr> <td>coshl</td> <td>hyperbolic cosine (long double precision)</td> </tr> <tr> <td>sinh</td> <td>hyperbolic sine (double precision)</td> </tr> <tr> <td>sinhf</td> <td>hyperbolic sine (float precision)</td> </tr> <tr> <td>sinhl</td> <td>hyperbolic sine (long double precision)</td> </tr> <tr> <td>tanh</td> <td>hyperbolic tangent (double precision)</td> </tr> <tr> <td>tanhf</td> <td>hyperbolic tangent (float precision)</td> </tr> <tr> <td>tanhl </td> <td>hyperbolic tangent (long double precision)</td> </tr> </table> </dd> 
<dt><b>--hyperbolic-ops N</b></dt> 
<dd>stop after N bogo-operations.</dd>
</dl> <dl> 
<dt><b>CPU instruction cache load stressor</b></dt> 

</dl> <dl> 
<dt><b>--icache N</b></dt> 
<dd>start N workers that stress the instruction cache by forcing instruction cache reloads.</dd> 
<dt><b>--icache-ops N</b></dt> 
<dd>stop the icache workers after N bogo icache operations are completed.</dd> 
<dt><b>--icache-pages N</b></dt> 
<dd>specify the number of pages to use for instruction cache stressing for each stressor instance. The default is 1 page, range 1 to 1024.</dd>
</dl> <dl> 
<dt><b>ICMP flooding stressor</b></dt> 

</dl> <dl> 
<dt><b>--icmp-flood N</b></dt> 
<dd>start N workers that flood localhost with randomly sized ICMP ping packets. This stressor requires the CAP_NET_RAW capability.</dd> 
<dt><b>--icmp-flood-max-size</b></dt> 
<dd>use a maximum packet size of 65535 bytes instead of the default of 1000 bytes.</dd> 
<dt><b>--icmp-flood-ops N</b></dt> 
<dd>stop icmp flood workers after N ICMP ping packets have been sent.</dd>
</dl> <dl> 
<dt><b>Idle page scan stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--idle-page N</b></dt> 
<dd>start N workers that walk through every page exercising the Linux /sys/kernel/mm/page_idle/bitmap interface. Requires CAP_SYS_RESOURCE capability.</dd> 
<dt><b>--idle-page-ops N</b></dt> 
<dd>stop after N bogo idle page operations.</dd>
</dl> <dl> 
<dt><b>Inode ioctl flags stressor</b></dt> 

</dl> <dl> 
<dt><b>--inode-flags N</b></dt> 
<dd>start N workers that exercise inode flags using the FS_IOC_GETFLAGS and FS_IOC_SETFLAGS <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) and inode attributes using file_getattr(2) and file_getatt(2). This attempts to apply all the available inode flags onto a directory and file even if the underlying file system may not support these flags (errors are just ignored). Each worker runs 4 threads that exercise the flags on the same directory and file to try to force races. This is a Linux only stressor, see <a href="/docs/linux/man/2-ioctl_iflags/">ioctl_iflags</a>(2) for more details.</dd> 
<dt><b>--inode-flags-ops N</b></dt> 
<dd>stop the inode-flags workers after N ioctl flag setting attempts.</dd>
</dl> <dl> 
<dt><b>Inotify stressor</b></dt> 

</dl> <dl> 
<dt><b>--inotify N</b></dt> 
<dd>start N workers performing file system activities such as making/deleting files/directories, moving files, etc. to stress exercise the various inotify events (Linux only).</dd> 
<dt><b>--inotify-ops N</b></dt> 
<dd>stop inotify stress workers after N inotify bogo operations.</dd>
</dl> <dl> 
<dt><b>Insertion sort stressor</b></dt> 

</dl> <dl> 
<dt><b>--insertionsort N</b></dt> 
<dd>start N workers that sort 32 bit integers using insertion sort.</dd> 
<dt><b>--insertionsort-ops N</b></dt> 
<dd>stop insertionsort stress workers after N bogo insertion sorts.</dd> 
<dt><b>--insertionsort-size N</b></dt> 
<dd>specify number of 32 bit integers to sort, default is 16384 (16 × 1024).</dd>
</dl> <dl> 
<dt><b>Integer Math Operations</b></dt> 

</dl> <dl> 
<dt><b>--intmath N</b></dt> 
<dd>start N workers that perform addition, subtraction, multiplication, division and modulo math operations on 128, 64, 32, 16 and 8 bit signed integers.</dd> 
<dt><b>--intmath-fast</b></dt> 
<dd>when available use int_fast64_t, int_fast32_t, int_fast16_t and int_fast8_t types instead of int64_t, int32_t, int16_t and int8_t types. Note that these may or may not be faster than normal integer operations depending on the compiler.</dd> 
<dt><b>--intmath-method method</b></dt> 
<dd>select the integer math method to use, available methods are:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the following integer methods:</td> </tr> <tr> <td>add128</td> <td>128 bit signed integer addition</td> </tr> <tr> <td>add64</td> <td>64 bit signed integer addition</td> </tr> <tr> <td>add32</td> <td>32 bit signed integer addition</td> </tr> <tr> <td>add16</td> <td>16 bit signed integer addition</td> </tr> <tr> <td>add8</td> <td>8 bit signed integer addition</td> </tr> <tr> <td>sub128</td> <td>128 bit signed integer subtraction</td> </tr> <tr> <td>sub64</td> <td>64 bit signed integer subtraction</td> </tr> <tr> <td>sub32</td> <td>32 bit signed integer subtraction</td> </tr> <tr> <td>sub16</td> <td>16 bit signed integer subtraction</td> </tr> <tr> <td>sub8</td> <td>8 bit signed integer subtraction</td> </tr> <tr> <td>mul128</td> <td>128 bit signed integer multiplication</td> </tr> <tr> <td>mul64</td> <td>64 bit signed integer multiplication</td> </tr> <tr> <td>mul32</td> <td>32 bit signed integer multiplication</td> </tr> <tr> <td>mul16</td> <td>16 bit signed integer multiplication</td> </tr> <tr> <td>mul8</td> <td>8 bit signed integer multiplication</td> </tr> <tr> <td>div128</td> <td>128 bit signed integer division</td> </tr> <tr> <td>div64</td> <td>64 bit signed integer division</td> </tr> <tr> <td>div32</td> <td>32 bit signed integer division</td> </tr> <tr> <td>div16</td> <td>16 bit signed integer division</td> </tr> <tr> <td>div8</td> <td>8 bit signed integer division</td> </tr> <tr> <td>mod128</td> <td>128 bit signed integer modulo</td> </tr> <tr> <td>mod64</td> <td>64 bit signed integer modulo</td> </tr> <tr> <td>mod32</td> <td>32 bit signed integer modulo</td> </tr> <tr> <td>mod16</td> <td>16 bit signed integer modulo</td> </tr> <tr> <td>mod8</td> <td>8 bit signed integer modulo</td> </tr> </table> <p>for the --intmath-fast option, the following methods are available:</p>  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the following integer methods:</td> </tr> <tr> <td>addfast64</td> <td>fast 64 bit signed integer addition</td> </tr> <tr> <td>addfast32</td> <td>fast 32 bit signed integer addition</td> </tr> <tr> <td>addfast16</td> <td>fast 16 bit signed integer addition</td> </tr> <tr> <td>addfast8</td> <td>fast 8 bit signed integer addition</td> </tr> <tr> <td>subfast64</td> <td>fast 64 bit signed integer subtraction</td> </tr> <tr> <td>subfast32</td> <td>fast 32 bit signed integer subtraction</td> </tr> <tr> <td>subfast16</td> <td>fast 16 bit signed integer subtraction</td> </tr> <tr> <td>subfast8</td> <td>fast 8 bit signed integer subtraction</td> </tr> <tr> <td>mulfast64</td> <td>fast 64 bit signed integer multiplication</td> </tr> <tr> <td>mulfast32</td> <td>fast 32 bit signed integer multiplication</td> </tr> <tr> <td>mulfast16</td> <td>fast 16 bit signed integer multiplication</td> </tr> <tr> <td>mulfast8</td> <td>fast 8 bit signed integer multiplication</td> </tr> <tr> <td>divfast64</td> <td>fast 64 bit signed integer division</td> </tr> <tr> <td>divfast32</td> <td>fast 32 bit signed integer division</td> </tr> <tr> <td>divfast16</td> <td>fast 16 bit signed integer division</td> </tr> <tr> <td>divfast8</td> <td>fast 8 bit signed integer division</td> </tr> <tr> <td>modfast64</td> <td>fast 64 bit signed integer modulo</td> </tr> <tr> <td>modfast32</td> <td>fast 32 bit signed integer modulo</td> </tr> <tr> <td>modfast16</td> <td>fast 16 bit signed integer modulo</td> </tr> <tr> <td>modfast8</td> <td>fast 8 bit signed integer modulo</td> </tr> </table> </dd> 
<dt><b>--intmath-ops N</b></dt> 
<dd>stop intmath workers after N bogo integer math operations.</dd>
</dl> <dl> 
<dt><b>Data synchronization (sync) stressor</b></dt> 

</dl> <dl> 
<dt><b>-i N, --io N</b></dt> 
<dd>start N workers continuously calling <a href="/docs/linux/man/2-sync/">sync</a>(2) to commit buffer cache to disk. This can be used in conjunction with the --hdd stressor. This is a legacy stressor that is compatible with the original stress tool.</dd> 
<dt><b>--io-ops N</b></dt> 
<dd>stop io stress workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>IO mixing stressor</b></dt> 

</dl> <dl> 
<dt><b>--iomix N</b></dt> 
<dd>start N workers that perform a mix of sequential, random and memory mapped read/write operations as well as random copy file read/writes, forced sync'ing and (if run as root) cache dropping. Multiple child processes are spawned to all share a single file and perform different I/O operations on the same file.</dd> 
<dt><b>--iomix-bytes N</b></dt> 
<dd>write N bytes for each iomix worker process, the default is 1 GB. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--iomix-ops N</b></dt> 
<dd>stop iomix stress workers after N bogo iomix I/O operations.</dd>
</dl> <dl> 
<dt><b>Ioport stressor (x86 Linux)</b></dt> 

</dl> <dl> 
<dt><b>--ioport N</b></dt> 
<dd>start N workers that perform bursts of 16 reads and 16 writes of ioport 0x80 (x86 Linux systems only). I/O performed on x86 platforms on port 0x80 will cause delays on the CPU performing the I/O.</dd> 
<dt><b>--ioport-ops N</b></dt> 
<dd>stop the ioport stressors after N bogo I/O operations</dd> 
<dt><b>--ioport-opts [ in | out | inout ]</b></dt> 
<dd>specify the io operation to be performed. The default is both in and out. specify if port reads in, port read writes out or reads and writes are</dd> 
<dt><b>--ioport-port [ post | vga-dac-r | bochs-debug ]</b></dt> 
<dd>select x86 I/O port to use, post (Power-On-Self-Test port 0x80), vga-dac-r (VGA DAC Red port 0x3c8) or bochs-debug (Bochs debug port 0xe9)</dd>
</dl> <dl> 
<dt><b>IO scheduling class and priority stressor</b></dt> 

</dl> <dl> 
<dt><b>--ioprio N</b></dt> 
<dd>start N workers that exercise the <a href="/docs/linux/man/2-ioprio_get/">ioprio_get</a>(2) and <a href="/docs/linux/man/2-ioprio_set/">ioprio_set</a>(2) system calls (Linux only).</dd> 
<dt><b>--ioprio-ops N</b></dt> 
<dd>stop after N io priority bogo operations.</dd>
</dl> <dl> 
<dt><b>Io-uring stressor</b></dt> 

</dl> <dl> 
<dt><b>--io-uring N</b></dt> 
<dd>start N workers that perform various io-uring file operations using the Linux io-uring interface.</dd> 
<dt><b>--io-uring-entries N</b></dt> 
<dd>specify the number of io-uring ring entries.</dd> 
<dt><b>--io-uring-ops N</b></dt> 
<dd>stop after N rounds of io-uring operations.</dd> 
<dt><b>--io-uring-rand</b></dt> 
<dd>randomize order of io-uring operations and file seek locations.</dd>
</dl> <dl> 
<dt><b>IPsec multi-buffer cryptographic stressor</b></dt> 

</dl> <dl> 
<dt><b>--ipsec-mb N</b></dt> 
<dd>start N workers that perform cryptographic processing using the highly optimized Intel Multi-Buffer Crypto for IPsec library. Depending on the features available, SSE, AVX, AVX and AVX512 CPU features will be used on data encrypted by SHA, DES, CMAC, CTR, HMAC MD5, HMAC SHA1 and HMAC SHA512 cryptographic routines. This is only available for x86-64 modern Intel CPUs.</dd> 
<dt><b>--ipsec-mb-feature [ sse | avx2 | avx512 | noaesni ]</b></dt> 
<dd>Just use the specified processor CPU feature. By default, all the available features for the CPU are exercised.</dd> 
<dt><b>--ipsec-mb-jobs N</b></dt> 
<dd>Process N multi-block rounds of cryptographic processing per iteration. The default is 256.</dd> 
<dt><b>--ipsec-mb-method [ all | cmac | ctr | des | hmac-md5 | hmac-sha1 | hmac-sha512 | sha ]</b></dt> 
<dd>Select the ipsec-mb crypto/integrity method.</dd> 
<dt><b>--ipsec-mb-ops N</b></dt> 
<dd>stop after N rounds of processing of data using the cryptographic routines.</dd>
</dl> <dl> 
<dt><b>System interval timer stressor</b></dt> 

</dl> <dl> 
<dt><b>--itimer N</b></dt> 
<dd>start N workers that exercise the system interval timers. This sets up an ITIMER_PROF itimer that generates a SIGPROF signal. The default frequency for the itimer is 1 MHz, however, the Linux kernel will set this to be no more than the jiffy setting, hence high frequency SIGPROF signals are not normally possible. A busy loop spins on <a href="/docs/linux/man/2-getitimer/">getitimer</a>(2) calls to consume CPU and hence decrement the itimer based on amount of time spent in CPU and system time.</dd> 
<dt><b>--itimer-freq F</b></dt> 
<dd>run itimer at F Hz; range from 1 to 1000000 Hz. Normally the highest frequency is limited by the number of jiffy ticks per second, so running above 1000 Hz is difficult to attain in practice.</dd> 
<dt><b>--itimer-ops N</b></dt> 
<dd>stop itimer stress workers after N bogo itimer SIGPROF signals.</dd> 
<dt><b>--itimer-rand</b></dt> 
<dd>select an interval timer frequency based around the interval timer frequency ±12.5% random jitter. This tries to force more variability in the timer interval to make the scheduling less predictable.</dd>
</dl> <dl> 
<dt><b>Jpeg compression stressor</b></dt> 

</dl> <dl> 
<dt><b>--jpeg N</b></dt> 
<dd>start N workers that use jpeg compression on a machine generated plasma field image. The default image is a plasma field, however different image types may be selected. The starting raster line is changed on each compression iteration to cycle around the data.</dd> 
<dt><b>--jpeg-height H</b></dt> 
<dd>use a RGB sample image height of H pixels. The default is 512 pixels.</dd> 
<dt><b>--jpeg-image [ brown | flat | gradient | noise | plasma | xstripes ]</b></dt> 
<dd>select the source image type to be compressed. Available image types are:  <table> <tr> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>brown</td> <td>brown noise, red and green values vary by a 3 bit value, blue values vary by a 2 bit value.</td> </tr> <tr> <td>flat</td> <td>a single random colour for the entire image.</td> </tr> <tr> <td>gradient</td> <td>linear gradient of the red, green and blue components across the width and height of the image.</td> </tr> <tr> <td>noise</td> <td>random white noise for red, green, blue values.</td> </tr> <tr> <td>plasma</td> <td>plasma field with smooth colour transitions and hard boundary edges.</td> </tr> <tr> <td>xstripes</td> <td>a random colour for each horizontal line.</td> </tr> </table> </dd> 
<dt><b>--jpeg-ops N</b></dt> 
<dd>stop after N jpeg compression operations.</dd> 
<dt><b>--jpeg-quality Q</b></dt> 
<dd>use the compression quality Q. The range is 1..100 (1 lowest, 100 highest), with a default of 95</dd> 
<dt><b>--jpeg-width H</b></dt> 
<dd>use a RGB sample image width of H pixels. The default is 512 pixels.</dd>
</dl> <dl> 
<dt><b>Judy array stressor</b></dt> 

</dl> <dl> 
<dt><b>--judy N</b></dt> 
<dd>start N workers that insert, search and delete 32 bit integers in a Judy array using a predictable yet sparse array index. By default, there are 131072 integers used in the Judy array. This is a useful method to exercise random access of memory and processor cache.</dd> 
<dt><b>--judy-ops N</b></dt> 
<dd>stop the judy workers after N bogo judy operations are completed.</dd> 
<dt><b>--judy-size N</b></dt> 
<dd>specify the size (number of 32 bit integers) in the Judy array to exercise. Size can be from 1 K to 4 M 32 bit integers.</dd>
</dl> <dl> 
<dt><b>Kcmp stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--kcmp N</b></dt> 
<dd>start N workers that use <a href="/docs/linux/man/2-kcmp/">kcmp</a>(2) to compare parent and child processes to determine if they share kernel resources. Supported only for Linux and requires CAP_SYS_PTRACE capability.</dd> 
<dt><b>--kcmp-ops N</b></dt> 
<dd>stop kcmp workers after N bogo kcmp operations.</dd>
</dl> <dl> 
<dt><b>Kernel key management stressor</b></dt> 

</dl> <dl> 
<dt><b>--key N</b></dt> 
<dd>start N workers that create and manipulate keys using <a href="/docs/linux/man/2-add_key/">add_key</a>(2) and ketctl(2). As many keys are created as the per user limit allows and then the following keyctl commands are exercised on each key: KEYCTL_SET_TIMEOUT, KEYCTL_DESCRIBE, KEYCTL_UPDATE, KEYCTL_READ, KEYCTL_CLEAR and KEYCTL_INVALIDATE.</dd> 
<dt><b>--key-ops N</b></dt> 
<dd>stop key workers after N bogo key operations.</dd>
</dl> <dl> 
<dt><b>Process signals stressor</b></dt> 

</dl> <dl> 
<dt><b>--kill N</b></dt> 
<dd>start N workers sending SIGUSR1 <a href="/docs/linux/man/2-kill/">kill</a>(2) signals to a SIG_IGN signal handler in the stressor and SIGUSR1 kill signal to a child stressor with a SIGUSR1 handler. Most of the process time will end up in kernel space.</dd> 
<dt><b>--kill-ops N</b></dt> 
<dd>stop kill workers after N bogo kill operations.</dd>
</dl> <dl> 
<dt><b>Syslog stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--klog N</b></dt> 
<dd>start N workers exercising the kernel <a href="/docs/linux/man/2-syslog/">syslog</a>(2) system call. This will attempt to read the kernel log with various sized read buffers. Linux only.</dd> 
<dt><b>--klog-ops N</b></dt> 
<dd>stop klog workers after N syslog operations.</dd>
</dl> <dl> 
<dt><b>KVM stressor</b></dt> 

</dl> <dl> 
<dt><b>--kvm N</b></dt> 
<dd>start N workers that create, run and destroy a minimal virtual machine, 64 bit ARM, RISC-V and x86 ARM Linux only. For x86 the virtual machine reads, increments and writes to port 0x80 in a spin loop and the stressor handles the I/O transactions. For ARM64 and RISC-V the virtual machine writes to a MMIO region and the stressor handles the MMIO exits.</dd> 
<dt><b>--kvm-ops N</b></dt> 
<dd>stop kvm stressors after N virtual machines have been created, run and destroyed.</dd>
</dl> <dl> 
<dt><b>CPU L1 cache stressor</b></dt> 

</dl> <dl> 
<dt><b>--l1cache N</b></dt> 
<dd>start N workers that exercise the CPU level 1 cache with reads and writes. A cache aligned buffer that is twice the level 1 cache size is read and then written in level 1 cache set sized steps over each level 1 cache set. This is designed to exercise cache block evictions. The bogo-op count measures the number of million cache lines touched. Where possible, the level 1 cache geometry is determined from the kernel, however, this is not possible on some architectures or kernels, so one may need to specify these manually. One can specify 3 out of the 4 cache geometric parameters, these are as follows:</dd> 
<dt><b>--l1cache-line-size N</b></dt> 
<dd>specify the level 1 cache line size (in bytes)</dd> 
<dt><b>--l1cache-method [ forward | random | reverse ]</b></dt> 
<dd>select the method of exercising a l1cache sized buffer. Optionas are forward scan, random pick of random bytes to exercise, and reverse scans in reverse. The default is the forward scan.</dd> 
<dt><b>--l1cache-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) the l1cache size buffer into memory to prevent it from being swapped out.</dd> 
<dt><b>--l1cache-ops N</b></dt> 
<dd>specify the number of cache read/write bogo-op loops to run</dd> 
<dt><b>--l1cache-sets N</b></dt> 
<dd>specify the number of level 1 cache sets</dd> 
<dt><b>--l1cache-size N</b></dt> 
<dd>specify the level 1 cache size (in bytes)</dd> 
<dt><b>--l1cache-ways N</b></dt> 
<dd>specify the number of level 1 cache ways</dd>
</dl> <dl> 
<dt><b>Landlock stressor (Linux ≥ 5.13)</b></dt> 

</dl> <dl> 
<dt><b>--landlock N</b></dt> 
<dd>start N workers that exercise Linux 5.13 landlocking. A range of <a href="/docs/linux/man/2-landlock_create_ruleset/">landlock_create_ruleset</a>(2) flags are exercised with a read only file rule to see if a directory can be accessed and a read-write file create can be blocked. Each ruleset attempt is exercised in a new child context and this is the limiting factor on the speed of the stressor.</dd> 
<dt><b>--landlock-ops N</b></dt> 
<dd>stop the landlock stressors after N landlock ruleset bogo operations.</dd>
</dl> <dl> 
<dt><b>File lease stressor</b></dt> 

</dl> <dl> 
<dt><b>--lease N</b></dt> 
<dd>start N workers locking, unlocking and breaking leases via the <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) F_SETLEASE operation. The parent processes continually lock and unlock a lease on a file while a user selectable number of child processes open the file with a non-blocking open to generate SIGIO lease breaking notifications to the parent. This stressor is only available if F_SETLEASE, F_WRLCK and F_UNLCK support is provided by <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2).</dd> 
<dt><b>--lease-breakers N</b></dt> 
<dd>start N lease breaker child processes per lease worker. Normally one child is plenty to force many SIGIO lease breaking notification signals to the parent, however, this option allows one to specify more child processes if required.</dd> 
<dt><b>--lease-ops N</b></dt> 
<dd>stop lease workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>LED stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--led N</b></dt> 
<dd>start N workers that exercise the /sys/class/leds interfaces to set LED brightness levels and the various trigger settings. This needs to be run with root privilege to be able to write to these settings successfully. Non-root privilege will ignore failed writes.</dd> 
<dt><b>--led-ops N</b></dt> 
<dd>stop after N interfaces are exercised.</dd>
</dl> <dl> 
<dt><b>Hardlink stressor</b></dt> 

</dl> <dl> 
<dt><b>--link N</b></dt> 
<dd>start N workers creating and removing hardlinks.</dd> 
<dt><b>--link-ops N</b></dt> 
<dd>stop link stress workers after N bogo operations.</dd> 
<dt><b>--link-sync</b></dt> 
<dd>sync dirty data and metadata to disk.</dd>
</dl> <dl> 
<dt><b>List data structures stressor</b></dt> 

</dl> <dl> 
<dt><b>--list N</b></dt> 
<dd>start N workers that exercise list data structures. The default is to add, find and remove 5000 64 bit integers into circleq (doubly linked circle queue), list (doubly linked list), slist (singly linked list), slistt (singly linked list using tail), stailq (singly linked tail queue) and tailq (doubly linked tail queue) lists. The intention of this stressor is to exercise memory and cache with the various list operations.</dd> 
<dt><b>--list-method [ all | circleq | list | slist | stailq | tailq ]</b></dt> 
<dd>specify the list to be used. By default, all the list methods are used (the `all' option).</dd> 
<dt><b>--list-ops N</b></dt> 
<dd>stop list stressors after N bogo ops. A bogo op covers the addition, finding and removing all the items into the list(s).</dd> 
<dt><b>--list-size N</b></dt> 
<dd>specify the size of the list, where N is the number of 64 bit integers to be added into the list.</dd>
</dl> <dl> 
<dt><b>Last level of cache stressor</b></dt> 

</dl> <dl> 
<dt><b>--llc-affinity N</b></dt> 
<dd>start N workers that exercise the last level of cache (LLC) by read/write activity across a LLC sized buffer and then changing CPU affinity after each round of read/writes. This can cause non-local memory stalls and LLC read/write misses.</dd> 
<dt><b>--llc-affinity-clflush</b></dt> 
<dd>where possible, flush cachelines after each cacheline write, x86 and ppc64 only.</dd> 
<dt><b>--llc-affinity-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) the LLC sized buffer into memory to prevent it from being swapped out.</dd> 
<dt><b>--llc-affinity-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--llc-affinity-ops N</b></dt> 
<dd>stop after N rounds of LLC read/writes.</dd> 
<dt><b>--llc-affinity-size N</b></dt> 
<dd>override the default LLC cache size setting to N bytes. One can specify the in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd>
</dl> <dl> 
<dt><b>Load average (loadavg) stressor</b></dt> 

</dl> <dl> 
<dt><b>--loadavg N</b></dt> 
<dd>start N workers that attempt to create thousands of pthreads that run at the lowest nice priority to force very high load averages. Linux systems will also perform some I/O writes as pending I/O is also factored into system load accounting.</dd> 
<dt><b>--loadavg-max N</b></dt> 
<dd>set the maximum number of pthreads to create to N. N may be reduced if there is a system limit on the number of pthreads that can be created.</dd> 
<dt><b>--loadavg-ops N</b></dt> 
<dd>stop loadavg workers after N bogo scheduling yields by the pthreads have been reached.</dd>
</dl> <dl> 
<dt><b>Lock and increment memory stressor (x86 and ARM)</b></dt> 

</dl> <dl> 
<dt><b>--lockbus N</b></dt> 
<dd>start N workers that rapidly lock and increment 64 bytes of randomly chosen memory from a 16 MB mmap'd region (Intel x86 and ARM CPUs only). 50% of the mmap'd region is shared between all lockbus stressor instances, 50% is local to each lockbus stressor. This stressor will cause cacheline misses and stalling of CPUs. Pages are spread randomly across NUMA nodes to exercise NUMA bus locking for NUMA systems.</dd> 
<dt><b>--lockbus-bytes N</b></dt> 
<dd>exercise bus locking over N bytes, the default is 16 MB. One can specify the size in as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--lockbus-nosplit</b></dt> 
<dd>disable split locks that lock across cache line boundaries.</dd> 
<dt><b>--lockbus-ops N</b></dt> 
<dd>stop lockbus workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>POSIX lock (F_SETLK/F_GETLK) stressor</b></dt> 

</dl> <dl> 
<dt><b>--locka N</b></dt> 
<dd>start N workers that randomly lock and unlock regions of a file using the POSIX advisory locking mechanism (see <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2), F_SETLK, F_GETLK). Each worker creates a 1024 KB file and attempts to hold a maximum of 1024 concurrent locks with a child process that also tries to hold 1024 concurrent locks. Old locks are unlocked in a first-in, first-out basis.</dd> 
<dt><b>--locka-ops N</b></dt> 
<dd>stop locka workers after N bogo locka operations.</dd>
</dl> <dl> 
<dt><b>POSIX lock (lockf) stressor</b></dt> 

</dl> <dl> 
<dt><b>--lockf N</b></dt> 
<dd>start N workers that randomly lock and unlock regions of a file using the POSIX <a href="/docs/linux/man/3-lockf/">lockf</a>(3) locking mechanism. Each worker creates a 64 KB file and attempts to hold a maximum of 1024 concurrent locks with a child process that also tries to hold 1024 concurrent locks. Old locks are unlocked in a first-in, first-out basis.</dd> 
<dt><b>--lockf-nonblock</b></dt> 
<dd>instead of using blocking F_LOCK <a href="/docs/linux/man/3-lockf/">lockf</a>(3) commands, use non-blocking F_TLOCK commands and re-try if the lock fails. This creates extra system call overhead and CPU utilisation as the number of lockf workers increases and should increase locking contention.</dd> 
<dt><b>--lockf-ops N</b></dt> 
<dd>stop lockf workers after N bogo lockf operations.</dd>
</dl> <dl> 
<dt><b>Mixed file lock stressor (locka, lockf, lockofd)</b></dt> 

</dl> <dl> 
<dt><b>--lockmix N</b></dt> 
<dd>start N workers that randomly lock and unlock regions of a file using the BSD <a href="/docs/linux/man/2-flock/">flock</a>(2), locka (advisory), POSIX <a href="/docs/linux/man/3-lockf/">lockf</a>(3) and Linux open file lock (lockofd) locking mechanisms. Each worker creates a 1024 KB file and attempts to hold a maximum of 1024 concurrent locks with a child process that also tries to hold 1024 concurrent locks. Old locks are unlocked in a first-in, first-out basis.</dd> 
<dt><b>--lockmix-ops N</b></dt> 
<dd>stop lockmix workers after N bogo lockmix operations.</dd>
</dl> <dl> 
<dt><b>Linux open file lock (ofd F_OFD_SETLK/F_OFD_GETLK) stressor</b></dt> 

</dl> <dl> 
<dt><b>--lockofd N</b></dt> 
<dd>start N workers that randomly lock and unlock regions of a file using the Linux open file description locks (see <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2), F_OFD_SETLK, F_OFD_GETLK). Each worker creates a 1024 KB file and attempts to hold a maximum of 1024 concurrent locks with a child process that also tries to hold 1024 concurrent locks. Old locks are unlocked in a first-in, first-out basis.</dd> 
<dt><b>--lockofd-ops N</b></dt> 
<dd>stop lockofd workers after N bogo lockofd operations.</dd>
</dl> <dl> 
<dt><b>Logarithmic functions stressor</b></dt> 

</dl> <dl> 
<dt><b>--logmath N</b></dt> 
<dd>start N workers that exercise various libm logarithmic functions with input values 1 to 10000. Results are sanity checked to ensure no variation occurs after each round of 10000 computations.</dd> 
<dt><b>--logmath-ops N</b></dt> 
<dd>stop after N logarithmic bogo-operation loops.</dd> 
<dt><b>--logmath-method method</b></dt> 
<dd>specify a logarithmic function to exercise. Available logarithmic stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below logarithmic functions methods</td> </tr> <tr> <td>clog</td> <td>double complex natural logarithm</td> </tr> <tr> <td>clogf</td> <td>float complex natural logarithm</td> </tr> <tr> <td>clogl</td> <td>long double complex natural logarithm</td> </tr> <tr> <td>log</td> <td>double natural logarithm</td> </tr> <tr> <td>logf</td> <td>float natural logarithm</td> </tr> <tr> <td>logl</td> <td>long double natural logarithm</td> </tr> <tr> <td>logb</td> <td>get exponent of a double</td> </tr> <tr> <td>logbf</td> <td>get exponent of a float</td> </tr> <tr> <td>logbl</td> <td>get exponent of a long double</td> </tr> <tr> <td>log10</td> <td>double base-10 logarithm</td> </tr> <tr> <td>log10f</td> <td>float base-10 logarithm</td> </tr> <tr> <td>log10l</td> <td>long double base-10 logarithm</td> </tr> <tr> <td>log2</td> <td>double base-2 logarithm</td> </tr> <tr> <td>log2f</td> <td>float base-2 logarithm</td> </tr> <tr> <td>log2l</td> <td>long double base-2 logarithm</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>Long jump (longjmp) stressor</b></dt> 

</dl> <dl> 
<dt><b>--longjmp N</b></dt> 
<dd>start N workers that exercise <a href="/docs/linux/man/3-setjmp/">setjmp</a>(3)/longjmp(3) by rapid looping on longjmp calls.</dd> 
<dt><b>--longjmp-ops N</b></dt> 
<dd>stop longjmp stress workers after N bogo longjmp operations (1 bogo op is 1000 longjmp calls).</dd>
</dl> <dl> 
<dt><b>Loopback stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--loop N</b></dt> 
<dd>start N workers that exercise the loopback control device. This creates 2 MB loopback devices, expands them to double this size, performs some loopback status information get and set operations and then destroys them. Linux only and requires CAP_SYS_ADMIN capability.</dd> 
<dt><b>--loop-bytes N</b></dt> 
<dd>specify the size of the loop device in bytes, range 1MB to 1GB, the default is 2MB.</dd> 
<dt><b>--loop-ops N</b></dt> 
<dd>stop after N bogo loopback creation/deletion operations.</dd>
</dl> <dl> 
<dt><b>Linear search stressor</b></dt> 

</dl> <dl> 
<dt><b>--lsearch N</b></dt> 
<dd>start N workers that linear search an unsorted array of 32 bit integers using <a href="/docs/linux/man/3-lsearch/">lsearch</a>(3). By default, there are 8192 elements in the array. This is a useful method to exercise sequential access of memory and processor cache.</dd> 
<dt><b>--lsearch-method [ lsearch-libc | lsearch-nonlibc | lsearch-sentinel ]</b></dt> 
<dd>select either the libc implementation of lsearch or a slightly optimized non-libc implementation of lsearch or a lsearch that uses the search key as the end of array sentinel to remove an index compare per loop. The default is the libc implementation if it exists, otherwise the non-libc version.</dd> 
<dt><b>--lsearch-ops N</b></dt> 
<dd>stop the lsearch workers after N bogo lsearch operations are completed.</dd> 
<dt><b>--lsearch-size N</b></dt> 
<dd>specify the size (number of 32 bit integers) in the array to lsearch. Size can be from 1 K to 4 M.</dd>
</dl> <dl> 
<dt><b>Linux Security Modules system call stressor</b></dt> 

</dl> <dl> 
<dt><b>--lsm N</b></dt> 
<dd>start N workers that exercise the LSM system calls lsm_list_modules(2) and lsm_get_self_attr(2), (Linux only). Each bogo-op loop fetches a list of available security modules and fetches LSM attributes as well as some invalid LSM system calls to exercise error handling.</dd> 
<dt><b>--lsm-ops N</b></dt> 
<dd>stop after N loops of fetching security modules lists and fetching LSM attributes.</dd>
</dl> <dl> 
<dt><b>Madvise stressor</b></dt> 

</dl> <dl> 
<dt><b>--madvise N</b></dt> 
<dd>start N workers that apply random <a href="/docs/linux/man/2-madvise/">madvise</a>(2) advise settings on pages of a 4 MB file backed shared memory mapping.</dd> 
<dt><b>--madvise-bytes N</b></dt> 
<dd>mmap N bytes for per madvise worker for the file backed shared memory mapping. The range is 4K to 64M, and the default is 4 MB. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--madvise-hwpoison</b></dt> 
<dd>enable MADV_HWPOISON page poisoning (if available, only when run as root). This will page poison a few pages and will cause kernel error messages to be reported.</dd> 
<dt><b>--madvise-ops N</b></dt> 
<dd>stop madvise stressors after N bogo madvise operations.</dd>
</dl> <dl> 
<dt><b>Memory allocation stressor</b></dt> 

</dl> <dl> 
<dt><b>--malloc N</b></dt> 
<dd>start N workers continuously calling <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-calloc/">calloc</a>(3), <a href="/docs/linux/man/3-realloc/">realloc</a>(3), <a href="/docs/linux/man/3-posix_memalign/">posix_memalign</a>(3), <a href="/docs/linux/man/3-aligned_alloc/">aligned_alloc</a>(3), <a href="/docs/linux/man/3-memalign/">memalign</a>(3) and <a href="/docs/linux/man/3-free/">free</a>(3). By default, up to 65536 allocations can be active at any point, but this can be altered with the --malloc-max option. Allocation, reallocation and freeing are chosen at random; 50% of the time memory is allocation (via one of malloc, calloc or realloc, posix_memalign, aligned_alloc, memalign) and 50% of the time allocations are free'd. Allocation sizes are also random, with the maximum allocation size controlled by the --malloc-bytes option, the default size being 64 K. The worker is re-started if it is killed by the out of memory (OOM) killer.</dd> 
<dt><b>--malloc-bytes N</b></dt> 
<dd>maximum per allocation/reallocation size. Allocations are randomly selected from 1 to N bytes. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g. Large allocation sizes cause the memory allocator to use <a href="/docs/linux/man/2-mmap/">mmap</a>(2) rather than expanding the heap using <a href="/docs/linux/man/2-brk/">brk</a>(2).</dd> 
<dt><b>--malloc-max N</b></dt> 
<dd>maximum number of active allocations allowed. Allocations are chosen at random and placed in an allocation slot. Because about 50%/50% split between allocation and freeing, typically half of the allocation slots are in use at any one time.</dd> 
<dt><b>--malloc-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) the allocations into memory to prevent them from being swapped out.</dd> 
<dt><b>--malloc-ops N</b></dt> 
<dd>stop after N malloc bogo operations. One bogo operation relates to a successful <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-calloc/">calloc</a>(3), <a href="/docs/linux/man/3-realloc/">realloc</a>(3), <a href="/docs/linux/man/3-posix_memalign/">posix_memalign</a>(3), <a href="/docs/linux/man/3-aligned_alloc/">aligned_alloc</a>(3) or <a href="/docs/linux/man/3-memalign/">memalign</a>(3) call.</dd> 
<dt><b>--malloc-pthreads N</b></dt> 
<dd>specify number of malloc stressing concurrent pthreads to run. The default is 0 (just one main process, no pthreads). This option will do nothing if pthreads are not supported.</dd> 
<dt><b>--malloc-thresh N</b></dt> 
<dd>specify the threshold where malloc uses <a href="/docs/linux/man/2-mmap/">mmap</a>(2) instead of <a href="/docs/linux/man/2-sbrk/">sbrk</a>(2) to allocate more memory. This is only available on systems that provide the GNU C <a href="/docs/linux/man/3-mallopt/">mallopt</a>(3) tuning function.</dd> 
<dt><b>--malloc-touch</b></dt> 
<dd>touch every allocated page to force pages to be populated in memory. This will increase the memory pressure and exercise the virtual memory harder. By default the malloc stressor will madvise pages into memory or use mincore to check for non-resident memory pages and try to force them into memory; this option aggressively forces pages to be memory resident.</dd> 
<dt><b>--malloc-trim</b></dt> 
<dd>periodically trim memory allocation by attempting to release free memory from the heap every 65536 allocation iterations. This can be a time consuming operation. It is only available with libc malloc implementations that support <a href="/docs/linux/man/3-malloc_trim/">malloc_trim</a>(3).</dd> 
<dt><b>--malloc-zerofree</b></dt> 
<dd>zero allocated memory before free'ing. This can be useful in touching broken allocations and triggering failures. Also useful for forcing extra cache/memory writes.</dd>
</dl> <dl> 
<dt><b>2D Matrix stressor</b></dt> 

</dl> <dl> 
<dt><b>--matrix N</b></dt> 
<dd>start N workers that perform various matrix operations on floating point values. Testing on 64 bit x86 hardware shows that this provides a good mix of memory, cache and floating point operations and is an excellent way to make a CPU run hot. <p>By default, this will exercise all the matrix stress methods one by one on a 128 × 128 element matrix. One can specify a specific matrix stress method with the --matrix-method option.</p> </dd> 
<dt><b>--matrix-method method</b></dt> 
<dd>specify a matrix stress method. Available matrix stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below matrix stress methods</td> </tr> <tr> <td>add</td> <td>add two N × N matrices</td> </tr> <tr> <td>copy</td> <td>copy one N × N matrix to another</td> </tr> <tr> <td>div</td> <td>divide an N × N matrix by a scalar</td> </tr> <tr> <td>frobenius</td> <td>Frobenius product of two N × N matrices</td> </tr> <tr> <td>hadamard</td> <td>Hadamard product of two N × N matrices</td> </tr> <tr> <td>identity</td> <td>create an N × N identity matrix</td> </tr> <tr> <td>mean</td> <td>arithmetic mean of two N × N matrices</td> </tr> <tr> <td>mult</td> <td>multiply an N × N matrix by a scalar</td> </tr> <tr> <td>negate</td> <td>negate an N × N matrix</td> </tr> <tr> <td>prod</td> <td>product of two N × N matrices</td> </tr> <tr> <td>sub</td> <td>subtract one N × N matrix from another N × N matrix</td> </tr> <tr> <td>square</td> <td>multiply an N × N matrix by itself</td> </tr> <tr> <td>trans</td> <td>transpose an N × N matrix</td> </tr> <tr> <td>zero</td> <td>zero an N × N matrix</td> </tr> </table> </dd> 
<dt><b>--matrix-ops N</b></dt> 
<dd>stop matrix stress workers after N bogo operations.</dd> 
<dt><b>--matrix-size N</b></dt> 
<dd>specify the N × N size of the matrices. Smaller values result in a floating point compute throughput bound stressor, whereas large values result in a cache and/or memory bandwidth bound stressor.</dd> 
<dt><b>--matrix-yx</b></dt> 
<dd>perform matrix operations in order y by x rather than the default x by y. This is suboptimal ordering compared to the default and will perform more data cache stalls.</dd>
</dl> <dl> 
<dt><b>3D Matrix stressor</b></dt> 

</dl> <dl> 
<dt><b>--matrix-3d N</b></dt> 
<dd>start N workers that perform various 3D matrix operations on floating point values. Testing on 64 bit x86 hardware shows that this provides a good mix of memory, cache and floating point operations and is an excellent way to make a CPU run hot. <p>By default, this will exercise all the 3D matrix stress methods one by one on a 128 × 128 × 128 element matrix. One can specify a specific 3D matrix stress method with the --matrix-3d-method option.</p> </dd> 
<dt><b>--matrix-3d-method method</b></dt> 
<dd>specify a 3D matrix stress method. Available 3D matrix stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below matrix stress methods</td> </tr> <tr> <td>add</td> <td>add two N × N × N matrices</td> </tr> <tr> <td>copy</td> <td>copy one N × N × N matrix to another</td> </tr> <tr> <td>div</td> <td>divide an N × N × N matrix by a scalar</td> </tr> <tr> <td>frobenius</td> <td>Frobenius product of two N × N × N matrices</td> </tr> <tr> <td>hadamard</td> <td>Hadamard product of two N × N × N matrices</td> </tr> <tr> <td>identity</td> <td>create an N × N × N identity matrix</td> </tr> <tr> <td>mean</td> <td>arithmetic mean of two N × N × N matrices</td> </tr> <tr> <td>mult</td> <td>multiply an N × N × N matrix by a scalar</td> </tr> <tr> <td>negate</td> <td>negate an N × N × N matrix</td> </tr> <tr> <td>sub</td> <td>subtract one N × N × N matrix from another N × N × N matrix</td> </tr> <tr> <td>trans</td> <td>transpose an N × N × N matrix</td> </tr> <tr> <td>zero</td> <td>zero an N × N × N matrix</td> </tr> </table> </dd> 
<dt><b>--matrix-3d-ops N</b></dt> 
<dd>stop the 3D matrix stress workers after N bogo operations.</dd> 
<dt><b>--matrix-3d-size N</b></dt> 
<dd>specify the N × N × N size of the matrices. Smaller values result in a floating point compute throughput bound stressor, whereas large values result in a cache and/or memory bandwidth bound stressor.</dd> 
<dt><b>--matrix-3d-zyx</b></dt> 
<dd>perform matrix operations in order z by y by x rather than the default x by y by z. This is suboptimal ordering compared to the default and will perform more data cache stalls.</dd>
</dl> <dl> 
<dt><b>Memory contention stressor</b></dt> 

</dl> <dl> 
<dt><b>--mcontend N</b></dt> 
<dd>start N workers that produce memory contention read/write patterns. Each stressor runs with 5 threads that read and write to two different mappings of the same underlying physical page. Various caching operations are also exercised to cause sub-optimal memory access patterns. The threads also randomly change CPU affinity to exercise CPU and memory migration stress.</dd> 
<dt><b>--mcontend-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--mcontend-ops N</b></dt> 
<dd>stop mcontend stressors after N bogo read/write operations.</dd>
</dl> <dl> 
<dt><b>Memory barrier stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--membarrier N</b></dt> 
<dd>start N workers that exercise the <a href="/docs/linux/man/2-membarrier/">membarrier</a>(2) system call (Linux only).</dd> 
<dt><b>--membarrier-ops N</b></dt> 
<dd>stop membarrier stress workers after N bogo membarrier operations.</dd>
</dl> <dl> 
<dt><b>Memory copy (memcpy) stressor</b></dt> 

</dl> <dl> 
<dt><b>--memcpy N</b></dt> 
<dd>start N workers that copies data to and from a buffer using <a href="/docs/linux/man/3-memcpy/">memcpy</a>(3) and then move the data in the buffer with <a href="/docs/linux/man/3-memmove/">memmove</a>(3) with 3 different alignments. This will exercise the data cache and memory copying.</dd> 
<dt><b>--memcpy-method [ all | libc | builtin | naive | naive_o0 .. naive_o3 ]</b></dt> 
<dd>specify a memcpy copying method. Available memcpy methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>use libc, builtin and naïve methods</td> </tr> <tr> <td>libc</td> <td>use libc memcpy and memmove functions, this is the default</td> </tr> <tr> <td>builtin</td> <td>use the compiler built in optimized memcpy and memmove functions</td> </tr> <tr> <td>naive</td> <td>use naïve byte by byte copying and memory moving build with default compiler optimization flags</td> </tr> <tr> <td>naive_o0</td> <td>use unoptimized naïve byte by byte copying and memory moving</td> </tr> <tr> <td>naive_o1</td> <td>use unoptimized naïve byte by byte copying and memory moving with -O1 optimization</td> </tr> <tr> <td>naive_o2</td> <td>use optimized naïve byte by byte copying and memory moving build with -O2 optimization and where possible use CPU specific optimizations</td> </tr> <tr> <td>naive_o3</td> <td>use optimized naïve byte by byte copying and memory moving build with -O3 optimization and where possible use CPU specific optimizations</td> </tr> </table> </dd> 
<dt><b>--memcpy-ops N</b></dt> 
<dd>stop memcpy stress workers after N bogo memcpy operations.</dd>
</dl> <dl> 
<dt><b>Anonymous file (memfd) stressor</b></dt> 

</dl> <dl> 
<dt><b>--memfd N</b></dt> 
<dd>start N workers that create allocations of 1024 pages using <a href="/docs/linux/man/2-memfd_create/">memfd_create</a>(2) and <a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2) for allocation and <a href="/docs/linux/man/2-mmap/">mmap</a>(2) to map the allocation into the process address space. (Linux only).</dd> 
<dt><b>--memfd-bytes N</b></dt> 
<dd>allocate N bytes per memfd stress worker, the default is 256 MB. One can specify the size in as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--memfd-fds N</b></dt> 
<dd>create N memfd file descriptors, the default is 256. One can select 8 to 4096 memfd file descriptions with this option.</dd> 
<dt><b>--memfd-madvise</b></dt> 
<dd>enable random madvise page advice on memfd memory mapped regions to add a little more VM exercising.</dd> 
<dt><b>--memfd-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) mmap'd pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--memfd-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--memfd-ops N</b></dt> 
<dd>stop after N memfd-create(2) bogo operations.</dd> 
<dt><b>--memfd-zap-pte</b></dt> 
<dd>exercise zapping page-table-entries to try to reproduce a Linux kernel bug that was fixed by commit 5abfd71d936a8aefd9f9ccd299dea7a164a5d455 &quot;mm: don't skip swap entry even if zap_details specified&quot;. This will slow the stressor down significantly and hence is an opt-in memfd stressor option.</dd>
</dl> <dl> 
<dt><b>Memory hotplug stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--memhotplug N</b></dt> 
<dd>start N workers that offline and online memory hotplug regions. Linux only and requires CAP_SYS_ADMIN capabilities.</dd> 
<dt><b>--memhotplug-mmap</b></dt> 
<dd>enable random 1 K to 1 MB memory mapping/unmappings before each offline event.</dd> 
<dt><b>--memhotplug-ops N</b></dt> 
<dd>stop memhotplug stressors after N memory offline and online bogo operations.</dd>
</dl> <dl> 
<dt><b>Memory read/write stressor</b></dt> 

</dl> <dl> 
<dt><b>--memrate N</b></dt> 
<dd>start N workers that exercise a buffer with 1024, 512, 256, 128, 64, 32, 16 and 8 bit reads and writes. 1024, 512 and 256 reads and writes are available with compilers that support integer vectors. x86-64 CPUs that support uncached (non-temporal &quot;nt&quot;) writes also exercise 128, 64 and 32 writes providing higher write rates than the normal cached writes. x86-64 also exercises repeated string stores using 64, 32, 16 and 8 bit writes. CPUs that support prefetching reads also exercise 64 prefetched &quot;pf&quot; reads. This memory stressor allows one to also specify the maximum read and write rates. The stressors will run at maximum speed if no read or write rates are specified.</dd> 
<dt><b>--memrate-bytes N</b></dt> 
<dd>specify the size of the memory buffer being exercised. The default size is 256 MB. One can specify the size in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g, or cache sizes with L1, L2, L3 or LLC (lower level cache size).</dd> 
<dt><b>--memrate-discontiguous</b></dt> 
<dd>attempt to make mmap'd physical pages discontiguous by forcing pages to pages to be in `randomly' mixed physical page locations.</dd> 
<dt><b>--memrate-flush</b></dt> 
<dd>flush cache between each memory exercising test to remove caching benefits in memory rate metrics.</dd> 
<dt><b>--memrate-method</b></dt> 
<dd>specify a memrate stress method, some methods are available to specific architectures or toolchains that support them. Available memrate stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below memrate methods</td> </tr> <tr> <td>read128nt</td> <td>read 128 bits per read using using non-temporal load</td> </tr> <tr> <td>read128pf</td> <td>read 128 bits per read using prefetching</td> </tr> <tr> <td>read64pf</td> <td>read 64 bits per read using prefetching</td> </tr> <tr> <td>read1024</td> <td>read a vector of 1024 bits per read</td> </tr> <tr> <td>read512</td> <td>read a vector of 512 bits per read</td> </tr> <tr> <td>read256</td> <td>read a vector of 256 bits per read</td> </tr> <tr> <td>read128</td> <td>read 128 bits per read</td> </tr> <tr> <td>read64</td> <td>read 64 bits per read</td> </tr> <tr> <td>read32</td> <td>read 32 bits per read</td> </tr> <tr> <td>read16</td> <td>read 16 bits per read</td> </tr> <tr> <td>read8</td> <td>read 8 bits per read</td> </tr> <tr> <td>write64stoq</td> <td>write 64 bits per write with x86 rep stoq</td> </tr> <tr> <td>write32stow</td> <td>write 32 bits per write with x86 rep stow</td> </tr> <tr> <td>write16stod</td> <td>write 16 bits per write with x86 rep stod</td> </tr> <tr> <td>write8stob</td> <td>write 8 bits per write with x86 rep stob</td> </tr> <tr> <td>write64ds</td> <td>write 64 bits per write with x86 movdiri</td> </tr> <tr> <td>write128nt</td> <td>write 128 bits per write using non-temporal store</td> </tr> <tr> <td>write64nt</td> <td>write 64 bits per write using non-temporal store</td> </tr> <tr> <td>write32nt</td> <td>write 32 bits per write using non-temporal store</td> </tr> <tr> <td>write1024</td> <td>write a vector of 1024 bits per write</td> </tr> <tr> <td>write512</td> <td>write a vector of 512 bits per write</td> </tr> <tr> <td>write256</td> <td>write a vector of 256 bits per write</td> </tr> <tr> <td>write128</td> <td>write 128 bits per write</td> </tr> <tr> <td>write64</td> <td>write 64 bits per write</td> </tr> <tr> <td>write32</td> <td>write 32 bits per write</td> </tr> <tr> <td>write16</td> <td>write 16 bits per write</td> </tr> <tr> <td>write8</td> <td>write 8 bits per write</td> </tr> <tr> <td>memset</td> <td>write using libc memset</td> </tr> </table> </dd> 
<dt><b>--memrate-ops N</b></dt> 
<dd>stop after N bogo memrate operations.</dd> 
<dt><b>--memrate-rd-mbs N</b></dt> 
<dd>specify the maximum allowed read rate in MB/sec. The actual read rate is dependent on scheduling jitter and memory accesses from other running processes. Setting this to zero will disable reads.</dd> 
<dt><b>--memrate-wr-mbs N</b></dt> 
<dd>specify the maximum allowed read rate in MB/sec. The actual write rate is dependent on scheduling jitter and memory accesses from other running processes. Setting this to zero will disable writes.</dd>
</dl> <dl> 
<dt><b>Memory thrash stressor</b></dt> 

</dl> <dl> 
<dt><b>--memthrash N</b></dt> 
<dd>start N workers that thrash and exercise a 16 MB buffer in various ways to try and trip thermal overrun. Each stressor will start 1 or more threads. The number of threads is chosen so that there will be at least 1 thread per CPU. Note that the optimal choice for N is a value that divides into the number of CPUs.</dd> 
<dt><b>--memthrash-method method</b></dt> 
<dd>specify a memthrash stress method. Available memthrash stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below memthrash methods</td> </tr> <tr> <td>chunk1</td> <td>memset 1 byte chunks of random data into random locations</td> </tr> <tr> <td>chunk8</td> <td>memset 8 byte chunks of random data into random locations</td> </tr> <tr> <td>chunk64</td> <td>memset 64 byte chunks of random data into random locations</td> </tr> <tr> <td>chunk256</td> <td>memset 256 byte chunks of random data into random locations</td> </tr> <tr> <td>chunkpage</td> <td>memset page size chunks of random data into random locations</td> </tr> <tr> <td>copy128</td> <td>copy 128 byte chunks from chunk N + 1 to chunk N with 128 bit memory accesses where possible.</td> </tr> <tr> <td>copy128nt</td> <td>copy 128 byte chunks from chunk N + 1 to chunk N with non-temporal reads and writes with 128 bit memory accesses where possible.</td> </tr> <tr> <td>flip</td> <td>flip (invert) all bits in random locations</td> </tr> <tr> <td>flush</td> <td>flush cache line in random locations</td> </tr> <tr> <td>lock</td> <td>lock randomly choosing locations (Intel x86 and ARM CPUs only)</td> </tr> <tr> <td>matrix</td> <td>treat memory as a 2 × 2 matrix and swap random elements</td> </tr> <tr> <td>memmove</td> <td>copy all the data in buffer to the next memory location</td> </tr> <tr> <td>memset</td> <td>memset the memory with random data</td> </tr> <tr> <td>memset64</td> <td>memset the memory with a random 64 bit value in 64 byte chunks using non-temporal stores if possible or normal stores as a fallback</td> </tr> <tr> <td>memsetstosd</td> <td>memset the memory using x86 32 bit rep stosd instruction (x86 only)</td> </tr> <tr> <td>mfence</td> <td>stores with write serialization</td> </tr> <tr> <td>numa</td> <td>memory bind pages across numa nodes</td> </tr> <tr> <td>prefetch</td> <td>prefetch data at random memory locations</td> </tr> <tr> <td>random</td> <td>randomly run any of the memthrash methods except for `random' and `all'</td> </tr> <tr> <td>reverse</td> <td>swap 8 bit values from start to end and work towards the middle</td> </tr> <tr> <td>spinread</td> <td>spin loop read the same random location 2↑19 times</td> </tr> <tr> <td>spinwrite</td> <td>spin loop write the same random location 2↑19 times</td> </tr> <tr> <td>swap</td> <td>step through memory swapping bytes in steps of 65 and 129 byte strides</td> </tr> <tr> <td>swap64</td> <td>work through memory swapping adjacent 64 byte chunks</td> </tr> <tr> <td>swapfwdrev</td> <td>swap 64 bit values from start to end and work towards the middle and then from end to start and work towards the middle.</td> </tr> <tr> <td>tlb</td> <td>work through memory in sub-optimial strides of prime multiples of the cache line size with reads and then writes to cause Translation Lookaside Buffer (TLB) misses.</td> </tr> </table> </dd> 
<dt><b>--memthrash-ops N</b></dt> 
<dd>stop after N memthrash bogo operations.</dd>
</dl> <dl> 
<dt><b>BSD mergesort stressor</b></dt> 

</dl> <dl> 
<dt><b>--mergesort N</b></dt> 
<dd>start N workers that sort 32 bit integers using the BSD <a href="/docs/linux/man/3-mergesort/">mergesort</a>(3).</dd> 
<dt><b>--mergesort-method [ mergesort-libc | mergesort-nonlibc ]</b></dt> 
<dd>select either the libc implementation of mergesort or an unoptimized implementation of mergesort. The default is the libc implementation if it is available.</dd> 
<dt><b>--mergesort-ops N</b></dt> 
<dd>stop mergesort stress workers after N bogo mergesorts.</dd> 
<dt><b>--mergesort-size N</b></dt> 
<dd>specify number of 32 bit integers to sort, default is 262144 (256 × 1024).</dd>
</dl> <dl> 
<dt><b>File metadata mix</b></dt> 

</dl> <dl> 
<dt><b>--metamix N</b></dt> 
<dd>start N workers that generate a file metadata mix of operations. Each stressor runs 16 concurrent processes that each exercise a file's metadata with sequences of open, 256 lseeks and writes, fdatasync, close, fsync and then stat, open, 256 lseeks, reads, occasional file memory mapping, close, unlink and lstat.</dd> 
<dt><b>--metamix-bytes N</b></dt> 
<dd>set the size of metamix files, the default is 1 MB. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--metamix-ops N</b></dt> 
<dd>stop the metamix stressor after N bogo metafile operations.</dd>
</dl> <dl> 
<dt><b>Resident memory (mincore) stressor</b></dt> 

</dl> <dl> 
<dt><b>--mincore N</b></dt> 
<dd>start N workers that walk through all of memory 1 page at a time checking if the page mapped and also is resident in memory using <a href="/docs/linux/man/2-mincore/">mincore</a>(2). It also maps and unmaps a page to check if the page is mapped or not using <a href="/docs/linux/man/2-mincore/">mincore</a>(2).</dd> 
<dt><b>--mincore-ops N</b></dt> 
<dd>stop after N mincore bogo operations. One mincore bogo op is equivalent to a 300 <a href="/docs/linux/man/2-mincore/">mincore</a>(2) calls.</dd> 
<dt><b>--mincore-random</b></dt> 
<dd>instead of walking through pages sequentially, select pages at random. The chosen address is iterated over by shifting it right one place and checked by mincore until the address is less or equal to the page size.</dd>
</dl> <dl> 
<dt><b>Minimum sleep time in nanosleep stressor</b></dt> 

</dl> <dl> 
<dt><b>--min-nanosleep N</b></dt> 
<dd>start M workers that exercise nanosecond sleeps using powers of two nanosecond sleep delays. When all the instances have completed, the minimum, maximum and mean sleep times are reported for the sleep delays across all the min-nanosleep stressor instances.</dd> 
<dt><b>--min-nanosleep-ops N</b></dt> 
<dd>stop after N rounds of measurements across all the sleeps are completed.</dd> 
<dt><b>--min-nanosleep-max N</b></dt> 
<dd>set the maximum nanosleep delay to use. If this is not a power of two then the previous power of two nanosecond delay time is used, e.g. specifying 10000 will select 8192 nanoseconds.</dd> 
<dt><b>--min-nanosleep-sched [ batch | deadline | ext | fifo | idle | other | rr ]</b></dt> 
<dd>select scheduling policy. Note that deadline, fifo and rr require root privilege.</dd>
</dl> <dl> 
<dt><b>Misaligned read/write stressor</b></dt> 

</dl> <dl> 
<dt><b>--misaligned N</b></dt> 
<dd>start N workers that perform misaligned read and writes. By default, this will exercise 128 bit misaligned read and writes in 8 × 16 bits, 4 × 32 bits, 2 × 64 bits and 1 × 128 bits at the start of a page boundary, at the end of a page boundary and over a cache boundary. Misaligned read and writes operate at 1 byte offset from the natural alignment of the data type. On some architectures this can cause SIGBUS, SIGILL or SIGSEGV, these are handled and the misaligned stressor method causing the error is disabled.</dd> 
<dt><b>--misaligned-method method</b></dt> 
<dd>Available misaligned stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the following misaligned methods</td> </tr> <tr> <td>int16rd</td> <td>8 × 16 bit integer reads</td> </tr> <tr> <td>int16wr</td> <td>8 × 16 bit integer writes</td> </tr> <tr> <td>int16inc</td> <td>8 × 16 bit integer increments</td> </tr> <tr> <td>int16atomic</td> <td>8 × 16 bit atomic integer increments</td> </tr> <tr> <td>int32rd</td> <td>4 × 32 bit integer reads</td> </tr> <tr> <td>int32wr</td> <td>4 × 32 bit integer writes</td> </tr> <tr> <td>int32wtnt</td> <td>4 × 32 bit non-temporal stores (x86 only)</td> </tr> <tr> <td>int32inc</td> <td>4 × 32 bit integer increments</td> </tr> <tr> <td>int32atomic</td> <td>4 × 32 bit atomic integer increments</td> </tr> <tr> <td>int64rd</td> <td>2 × 64 bit integer reads</td> </tr> <tr> <td>int64wr</td> <td>2 × 64 bit integer writes</td> </tr> <tr> <td>int64wrds</td> <td>4 × 64 bit direct stores (x86 only)</td> </tr> <tr> <td>int64wtnt</td> <td>4 × 64 bit non-temporal stores (x86 only)</td> </tr> <tr> <td>int64inc</td> <td>2 × 64 bit integer increments</td> </tr> <tr> <td>int64atomic</td> <td>2 × 64 bit atomic integer increments</td> </tr> <tr> <td>int128rd</td> <td>1 × 128 bit integer reads</td> </tr> <tr> <td>int128wr</td> <td>1 × 128 bit integer writes</td> </tr> <tr> <td>int128inc</td> <td>1 × 128 bit integer increments</td> </tr> <tr> <td>int128atomic</td> <td>1 × 128 bit atomic integer increments</td> </tr> </table> </dd>
</dl>
<p>Note that some of these options (128 bit integer and/or atomic operations) may not be available on some systems.</p>
<dl> 
<dt><b>--misaligned-ops N</b></dt> 
<dd>stop after N misaligned bogo operation. A misaligned bogo op is equivalent to 65536 × 128 bit reads or writes.</dd>
</dl> <dl> 
<dt><b>Mknod/unlink stressor</b></dt> 

</dl> <dl> 
<dt><b>--mknod N</b></dt> 
<dd>start N workers that create and remove fifos, empty files and named sockets using <a href="/docs/linux/man/2-mknod/">mknod</a>(2) and <a href="/docs/linux/man/2-unlink/">unlink</a>(2).</dd> 
<dt><b>--mknod-ops N</b></dt> 
<dd>stop directory thrash workers after N bogo mknod operations.</dd>
</dl> <dl> 
<dt><b>Memory mapped pages lock/unlock stressor</b></dt> 

</dl> <dl> 
<dt><b>--mlock N</b></dt> 
<dd>start N workers that lock and unlock memory mapped pages using <a href="/docs/linux/man/2-mlock/">mlock</a>(2), <a href="/docs/linux/man/2-munlock/">munlock</a>(2), <a href="/docs/linux/man/2-mlockall/">mlockall</a>(2) and <a href="/docs/linux/man/2-munlockall/">munlockall</a>(2). This is achieved by the mapping of three contiguous pages and then locking the second page, hence ensuring non-contiguous pages are locked . This is then repeated until the maximum allowed mlocks or a maximum of 262144 mappings are made. Next, all future mappings are mlocked and the worker attempts to map 262144 pages, then all pages are munlocked and the pages are unmapped.</dd> 
<dt><b>--mlock-ops N</b></dt> 
<dd>stop after N mlock bogo operations.</dd>
</dl> <dl> 
<dt><b>Many child memory mapped page lock/unlock process stressor</b></dt> 

</dl> <dl> 
<dt><b>--mlockmany N</b></dt> 
<dd>start N workers that fork off a default of 1024 child processes in total; each child will attempt to anonymously <a href="/docs/linux/man/2-mmap/">mmap</a>(2) and <a href="/docs/linux/man/2-mlock/">mlock</a>(2) the maximum allowed mlockable memory size. The stress test attempts to avoid swapping by tracking low memory and swap allocations (but some swapping may occur). When either the maximum number of child processes is reached or all mlockable in-core memory is locked then child processes are killed and the stress test is repeated.</dd> 
<dt><b>--mlockmany-ops N</b></dt> 
<dd>stop after N mlockmany (mmap and mlock) operations.</dd> 
<dt><b>--mlockmany-procs N</b></dt> 
<dd>set the number of child processes to create per stressor. The default is to start a maximum of 1024 child processes in total across all the stressors. This option allows the setting of N child processes per stressor.</dd>
</dl> <dl> 
<dt><b>Memory mapping (mmap/munmap) stressor</b></dt> 

</dl> <dl> 
<dt><b>--mmap N</b></dt> 
<dd>start N workers continuously calling <a href="/docs/linux/man/2-mmap/">mmap</a>(2)/munmap(2). The initial mapping is a large chunk (size specified by --mmap-bytes) followed by pseudo-random 4 K unmappings, then pseudo-random 4 K mappings, and then linear 4 K unmappings. Note that this can cause systems to trip the kernel OOM killer on Linux systems if not enough physical memory and swap is not available. The MAP_POPULATE option is used to populate pages into memory on systems that support this. By default, anonymous mappings are used, however, the --mmap-file and --mmap-async options allow one to perform file based mappings if desired.</dd>
</dl> <p>Note that since stress-ng 0.17.05 the --mmap-madvise, --mmap-mergeable, --mmap-mprotect, --mmap-slow-munmap and --mmap-write-check options should be used to enable the pre-0.17.05 mmap stressor behaviour.</p> <dl> 
<dt><b>--mmap-async</b></dt> 
<dd>enable file based memory mapping and use asynchronous msync'ing on each page, see --mmap-file.</dd> 
<dt><b>--mmap-bytes N</b></dt> 
<dd>allocate N bytes in total for all the mmap stressor instances, the default is 256 MB. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--mmap-file</b></dt> 
<dd>enable file based memory mapping and by default use synchronous msync'ing on each page.</dd> 
<dt><b>--mmap-madvise</b></dt> 
<dd>enable randomized <a href="/docs/linux/man/2-madvise/">madvise</a>(2) settings on pages.</dd> 
<dt><b>--mmap-mergeable</b></dt> 
<dd>mark pages as mergeable via <a href="/docs/linux/man/2-madvise/">madvise</a>(2) where possible.</dd> 
<dt><b>--mmap-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) mmap'd pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--mmap-mmap2</b></dt> 
<dd>use <a href="/docs/linux/man/2-mmap2/">mmap2</a>(2) for 4 K page aligned offsets if mmap2 is available, otherwise fall back to mmap.</dd> 
<dt><b>--mmap-mprotect</b></dt> 
<dd>change protection settings on each page of memory. Each time a page or a group of pages are mapped or remapped then this option will make the pages read-only, write-only, exec-only, and read-write.</dd> 
<dt><b>--mmap-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--mmap-odirect</b></dt> 
<dd>enable file based memory mapping and use O_DIRECT direct I/O.</dd> 
<dt><b>--mmap-ops N</b></dt> 
<dd>stop mmap stress workers after N bogo operations.</dd> 
<dt><b>--mmap-osync</b></dt> 
<dd>enable file based memory mapping and use O_SYNC synchronous I/O integrity completion.</dd> 
<dt><b>--mmap-slow-munmap</b></dt> 
<dd>enable page-by-page memory unmapping rather than attempting to memory unmap contiguous pages in one large unmapping. This can cause lock contention when running with many concurrent mmap stressors and will slow down the stressor.</dd> 
<dt><b>--mmap-stressful</b></dt> 
<dd>enable --mmap-file, --mmap-madvise, --mmap-mergeable, --mmap-mlock, --mmap-mprotect, --mmap-odirect, --mmap-slow-munmap</dd> 
<dt><b>--mmap-write-check</b></dt> 
<dd>write into each page a unique 64 bit check value for all pages and then read the value for a sanity check. This will force newly memory mapped pages to be faulted-in which slows down mmap bogo-op rate. This can also cause lock contention on page allocation and page unmapping on systems with many CPU threads and with cgroup memory accounting.</dd>
</dl> <dl> 
<dt><b>Random memory map/unmap stressor</b></dt> 

</dl> <dl> 
<dt><b>--mmapaddr N</b></dt> 
<dd>start N workers that memory map pages at a random memory location that is not already mapped. On 64 bit machines the random address is randomly chosen 32 bit or 64 bit address. If the mapping works a second page is memory mapped from the first mapped address. The stressor exercises mmap/munmap, mincore and segfault handling.</dd> 
<dt><b>--mmapaddr-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) mmap'd pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--mmapaddr-ops N</b></dt> 
<dd>stop after N random address mmap bogo operations.</dd>
</dl> <dl> 
<dt><b>Memory map Copy-on-Write and unmap stressor</b></dt> 

</dl> <dl> 
<dt><b>--mmapcow N</b></dt> 
<dd>start N workers that exercise page allocation, modification (forcing copy-on-write) and page unmapping. Regions of memory from 1 page to the maximum mappable size are allocated. Each page in the regions are then modified, cache flushed (where possible) and unmapped. This stressor produces a high page fault rate. For each region mapped there are 6 different randomized strategies taken to exercise each page:  <table> <tr> <td>Sequential page modify and unmap</td> </tr> <tr> <td>Sequential page modify and unmap (even pages, then odd pages)</td> </tr> <tr> <td>Prime size page strides, page modify and unmap</td> </tr> <tr> <td>Reverse sequential page modify and unmap</td> </tr> <tr> <td>Reverse sequential page modify and unmap (even pages, then odd pages)</td> </tr> <tr> <td>Single random page modify and unmap all pages</td> </tr> <tr> <td>Randomly selected page modify and modify</td> </tr> </table> </dd> 
<dt><b>--mmapcow-fork</b></dt> 
<dd>fork child process to exercise pages in parallel with parent to exercise page handling harder.</dd> 
<dt><b>--mmapcow-free</b></dt> 
<dd>after each page is modified and before each page is unmapped use <a href="/docs/linux/man/2-madvise/">madvise</a>(2) MADV_FREE (if it is available) to indicate the page is free</dd> 
<dt><b>--mmapcow-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) each modified page, this can increase the number of page faults. Only available with the mlock2 system call.</dd> 
<dt><b>--mmapcow-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--mmapcow-ops N</b></dt> 
<dd>stop after N pages are modified and unmapped</dd>
</dl> <dl> 
<dt><b>Forked memory map stressor</b></dt> 

</dl> <dl> 
<dt><b>--mmapfork N</b></dt> 
<dd>start N workers that each fork off 32 child processes, each of which tries to allocate some of the free memory left in the system (and trying to avoid any swapping). The child processes then hint that the allocation will be needed with <a href="/docs/linux/man/2-madvise/">madvise</a>(2) and then memset it to zero and hint that it is no longer needed with madvise before exiting. This produces significant amounts of VM activity, a lot of cache misses and with minimal swapping.</dd> 
<dt><b>--mmapfork-bytes N</b></dt> 
<dd>specify the size of memory mapped fork region size. One can specify the size in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--mmapfork-ops N</b></dt> 
<dd>stop after N mmapfork bogo operations.</dd> 
<dt><b>--mmapfork-procs N</b></dt> 
<dd>specify the number of child processes per worker to fork. The range is 1 to 256, with a default of 32.</dd>
</dl> <dl> 
<dt><b>Memory map files stressor</b></dt> 

</dl> <dl> 
<dt><b>--mmapfiles N</b></dt> 
<dd>start N workers that attempt to memory map and then unmap up to 512 × 1024 files into memory. The stressor will traverse /lib, /lib32, /lib64, /boot, /bin, /etc, /sbin, /usr, /var, /sys and /proc and attempt to memory map files in these directories. Note that mapping bogo-ops rate will depend on the speed of access to files on these file systems.</dd> 
<dt><b>--mmapfiles-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--mmapfiles-ops N</b></dt> 
<dd>stop after N memory map/unmap operations.</dd> 
<dt><b>--mmapfiles-populate</b></dt> 
<dd>The default is to perform a memory mapping and not fault any pages into physical memory. This option uses MAP_POPULATE when available and will also read the first byte in each page to ensure pages are faulted into memory to force memory population from file.</dd> 
<dt><b>--mmapfiles-shared</b></dt> 
<dd>The default is for private memory mapped files, however, with this option will use shared memory mappings.</dd>
</dl> <dl> 
<dt><b>Fixed address memory map stressor</b></dt> 

</dl> <dl> 
<dt><b>--mmapfixed N</b></dt> 
<dd>start N workers that perform fixed address allocations from the top virtual address down to 128 K. The allocated sizes are from 1 page to 8 pages and various random mmap flags are used MAP_SHARED/MAP_PRIVATE, MAP_LOCKED, MAP_NORESERVE, MAP_POPULATE. If successfully map'd then the allocation is remap'd first to a large range of addresses based on a random start and finally an address that is several pages higher in memory. Mappings and remappings are madvised with random madvise options to further exercise the mappings.</dd> 
<dt><b>--mmapfixed-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) mmap'd pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--mmapfixed-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--mmapfixed-ops N</b></dt> 
<dd>stop after N mmapfixed memory mapping bogo operations.</dd>
</dl> <dl> 
<dt><b>Huge page memory mapping stressor</b></dt> 

</dl> <dl> 
<dt><b>--mmaphuge N</b></dt> 
<dd>start N workers that attempt to mmap a set of huge pages and large huge page sized mappings. Successful mappings are madvised with MADV_NOHUGEPAGE and MADV_HUGEPAGE settings and then 1/64th of the normal small page size pages are touched. Finally, an attempt to unmap a small page size page at the end of the mapping is made (these may fail on huge pages) before the set of pages are unmapped. By default 8192 mappings are attempted per round of mappings or until swapping is detected.</dd> 
<dt><b>--mmaphuge-file</b></dt> 
<dd>attempt to mmap on a 16 MB temporary file and random 4 K offsets. If this fails, anonymous mappings are used instead.</dd> 
<dt><b>--mmaphuge-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) mmap'd huge pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--mmaphuge-mmaps N</b></dt> 
<dd>set the number of huge page mappings to attempt in each round of mappings. The default is 8192 mappings.</dd> 
<dt><b>--mmaphuge-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--mmaphuge-ops N</b></dt> 
<dd>stop after N mmaphuge bogo operations</dd>
</dl> <dl> 
<dt><b>Maximum memory mapping per process stressor</b></dt> 

</dl> <dl> 
<dt><b>--mmapmany N</b></dt> 
<dd>start N workers that attempt to create the maximum allowed per-process memory mappings. This is achieved by mapping 3 contiguous pages and then unmapping the middle page hence splitting the mapping into two. This is then repeated until the maximum allowed mappings or a maximum of 262144 mappings are made.</dd> 
<dt><b>--mmapmany-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) mmap'd huge pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--mmapmany-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--mmapmany-ops N</b></dt> 
<dd>stop after N mmapmany bogo operations</dd>
</dl> <dl> 
<dt><b>Memory map random mapping operations</b></dt> 

</dl> <dl> 
<dt><b>--mmaprandom N</b></dt> 
<dd>start N workers that exercise a random mix of memory map related system calls on randonmly sized mappings. The mappings are either anonymous mapped or file mapped (on a small file or on a memfd file where available). This exercises <a href="/docs/linux/man/2-mmap/">mmap</a>(2) (random options and flags), <a href="/docs/linux/man/2-munmap/">munmap</a>(2), <a href="/docs/linux/man/2-mlock/">mlock</a>(2), <a href="/docs/linux/man/2-munlock/">munlock</a>(2), <a href="/docs/linux/man/2-madvise/">madvise</a>(2), <a href="/docs/linux/man/3-posix_madvise/">posix_madvise</a>(3), <a href="/docs/linux/man/2-mincore/">mincore</a>(2), <a href="/docs/linux/man/2-mremap/">mremap</a>(2), <a href="/docs/linux/man/2-msync/">msync</a>(2), <a href="/docs/linux/man/2-mprotect/">mprotect</a>(2), <a href="/docs/linux/man/2-remap_file_pages/">remap_file_pages</a>(2), memory read, memory write and cache flushing. Where possible, randomized options are used to generate a mix of mostly valid (and some invalid) memory mapping operations. Metrics are reported for all successful system calls and memory operations.</dd> 
<dt><b>--mmaprandom-ops N</b></dt> 
<dd>stop after N random memory mapping bogo-operations. Generally, 1 bogo-op is one memory related system call (except for read/write/cache operations).</dd> 
<dt><b>--mmaprandom-mappings N</b></dt> 
<dd>select maximum number of memory mappings, the default is 1024, range 1 to 65536.</dd> 
<dt><b>--mmaprandom-maxpages N</b></dt> 
<dd>select maximum number of pages to be memory mapped, the default is 8, range 2 to 1024. The pages mapped are randomly chosen from 1 to maxpages.</dd> 
<dt><b>--mmaprandom-numa</b></dt> 
<dd>assign randomly chosen memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd>
</dl> <dl> 
<dt><b>Memory map torture stressor</b></dt> 

</dl> <dl> 
<dt><b>--mmaptorture N</b></dt> 
<dd>start N workers that exercise memory mapping operations on a shared file. Mappings of various random sizes are tortured with calls to <a href="/docs/linux/man/2-madvise/">madvise</a>(2), <a href="/docs/linux/man/2-mremap/">mremap</a>(2), <a href="/docs/linux/man/2-mprotect/">mprotect</a>(2), <a href="/docs/linux/man/2-msync/">msync</a>(2), <a href="/docs/linux/man/2-mlock/">mlock</a>(2), <a href="/docs/linux/man/2-munlock/">munlock</a>(2), mseal(2) and <a href="/docs/linux/man/2-mincore/">mincore</a>(2) while the underlying file is modified by writes, truncation and hole punching. Mapped data is read and written and sync'd back to file. For NUMA systems, pages are randomly placed across NUMA nodes. All this activity causes cache misses, exercises the TLB and causes IPI interrupts between CPUs.</dd> 
<dt><b>--mmaptorture-bytes N</b></dt> 
<dd>allocate N bytes in total for all the mmaptorture stressor instances, the default is 256 MB. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--mmaptorture-msync N</b></dt> 
<dd>memory mapped pages are msync'd various times per bogo-operation, this option specifies the percentage amount of the pages per msync operation are msync'd. The default is 10%. Specifying zero will disabled msync'ing.</dd> 
<dt><b>--mmaptorture-ops N</b></dt> 
<dd>stop after N iterations of memory mapping torture operations.</dd>
</dl> <dl> 
<dt><b>Kernel module loading stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--module N</b></dt> 
<dd>start N workers that use finit_module() to load the module specified or the hello test module, if is available. There are different ways to test loading modules. Using modprobe calls in a loop, using the kernel kernel module autoloader, and this stress-ng module stressor. To stress tests modprobe we can simply run the userspace modprobe program in a loop. To stress test the kernel module autoloader we can stress tests using the upstream kernel tools/testing/selftests/kmod/kmod.sh. This ends up calling modprobe in the end, and it has its own caps built-in to self protect the kernel from too many requests at the same time. The userspace modprobe call will also prevent calls if the same module exists already. The stress-ng modules stressor is designed to help stress test the finit_module() system call even if the module is already loaded, testing races that are otherwise hard to reproduce.</dd> 
<dt><b>--module-name NAME</b></dt> 
<dd>NAME of the module to use, for example: test_module, xfs, ext4. By default test_module is used so CONFIG_TEST_LKM must be enabled in the kernel. The module dependencies must be loaded prior to running these stressor tests, as this stresses running finit_module() not using modprobe.</dd> 
<dt><b>--module-no-modver</b></dt> 
<dd>ignore module modversions when using finit_module().</dd> 
<dt><b>--module-no-vermag</b></dt> 
<dd>ignore module versions when using finit_module().</dd> 
<dt><b>--module-no-unload</b></dt> 
<dd>do not unload the module right after loading it with finit_module().</dd> 
<dt><b>--module-ops N</b></dt> 
<dd>stop after N module load/unload cycles</dd>
</dl> <dl> 
<dt><b>Monte Carlo computations of π and e and various integrals stressor</b></dt> 

</dl> <dl> 
<dt><b>--monte-carlo N</b></dt> 
<dd>start N stressors that compute π and e (Euler's number) using Monte Carlo computational experiments with various random number generators.</dd> 
<dt><b>--monte-carlo-method [ all | e | exp | pi | sin | sqrt | squircle ]</b></dt> 
<dd>specify the computation to perform, options are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>use all monte carlo computation methods</td> </tr> <tr> <td>e</td> <td>compute Euler's constant e</td> </tr> <tr> <td>exp</td> <td>integrate exp(x ↑ 2) for x = 0..1</td> </tr> <tr> <td>pi</td> <td>compute π from the area of a circle</td> </tr> <tr> <td>sin</td> <td>integrate sin(x) for x = 0..π</td> </tr> <tr> <td>sqrt</td> <td>integrate sqrt(1 + x ↑ 4) for x = 0..1</td> </tr> <tr> <td>squircle</td> <td>area of a unit squircle x ↑ 4 + y ↑ 4 = 1</td> </tr> </table> </dd> 
<dt><b>--monte-carlo-ops N</b></dt> 
<dd>stop after N Monte Carlo computation experiments</dd> 
<dt><b>--monte-carlo-rand [ all | drand48 | getrandom | lcg | pcg32 | mwc64 | random | xorshift ]</b></dt> 
<dd>specify the random number generator to use, options are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>use all the random number generators</td> </tr> <tr> <td>arc4</td> <td>use the libc cryptographically-secure pseudorandom <a href="/docs/linux/man/3-arc4random/">arc4random</a>(3) number generator.</td> </tr> <tr> <td>drand48</td> <td>use the libc linear congruential algorithm <a href="/docs/linux/man/3-drand48/">drand48</a>(3) using 48-bit integer arithmetic.</td> </tr> <tr> <td>getrandom</td> <td>use the <a href="/docs/linux/man/2-getrandom/">getrandom</a>(2) system call for random values.</td> </tr> <tr> <td>lcg</td> <td>use a 32 bit Paker-Miller Linear Congruential Generator, with a division optimization.</td> </tr> <tr> <td>pcg32</td> <td>use a 32 bit O'Neill Permuted Congruential Generator.</td> </tr> <tr> <td>mwc64</td> <td>use the 64 bit stress-ng Multiply With Carry random number generator.</td> </tr> <tr> <td>random</td> <td>use the libc <a href="/docs/linux/man/3-random/">random</a>(3) Non-linear Additive Feedback random number generator.</td> </tr> <tr> <td>xorshift</td> <td>use a 32 bit Marsaglia shift-register random number generator.</td> </tr> </table> </dd> 
<dt><b>--monte-carlo-samples N</b></dt> 
<dd>specify the number of random number samples to use to compute π or e, default is 100000.</dd>
</dl> <dl> 
<dt><b>Multi-precision floating operations (mpfr) stressor</b></dt> 

</dl> <dl> 
<dt><b>--mpfr N</b></dt> 
<dd>start N workers that exercise multi-precision floating point operations using the GNU Multi-Precision Floating Point Reliable library (mpfr). Operations computed are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>apery</td> <td>calculate Apery's constant ζ(3); the sum of 1/(n ↑ 3).</td> </tr> <tr> <td>cosine</td> <td>compute cos(θ) for θ = 0 to 2π in 100 steps.</td> </tr> <tr> <td>euler</td> <td>compute e using n = (1 + (1 ÷ n)) ↑ n.</td> </tr> <tr> <td>exp</td> <td>compute 1000 exponentials.</td> </tr> <tr> <td>log</td> <td>computer 1000 natural logarithms.</td> </tr> <tr> <td>omega</td> <td>compute the omega constant defined by Ωe↑Ω = 1 using efficient iteration of Ωn+1 = (1 + Ωn) / (1 + e↑Ωn).</td> </tr> <tr> <td>phi</td> <td>compute the Golden Ratio ϕ using series.</td> </tr> <tr> <td>sine</td> <td>compute sin(θ) for θ = 0 to 2π in 100 steps.</td> </tr> <tr> <td>nsqrt</td> <td>compute square root using Newton-Raphson.</td> </tr> </table> </dd> 
<dt><b>--mpfr-ops N</b></dt> 
<dd>stop workers after N iterations of various multi-precision floating point operations.</dd> 
<dt><b>--mpfr-precision N</b></dt> 
<dd>specify the precision in binary digits of the floating point operations. The default is 1000 bits, the allowed range is 32 to 1000000 (very slow).</dd>
</dl> <dl> 
<dt><b>Memory protection stressor</b></dt> 

</dl> <dl> 
<dt><b>--mprotect N</b></dt> 
<dd>start N workers that exercise changing page protection settings and access memory after each change. 8 processes per worker contend with each other changing page protection settings on a shared memory region of just a few pages to cause TLB flushes. A read and write to the pages can cause segmentation faults and these are handled by the stressor. All combinations of page protection settings are exercised including invalid combinations.</dd> 
<dt><b>--mprotect-ops N</b></dt> 
<dd>stop after N mprotect calls.</dd>
</dl> <dl> 
<dt><b>POSIX message queue stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--mq N</b></dt> 
<dd>start N sender and receiver processes that continually send and receive messages using POSIX message queues. (Linux only).</dd> 
<dt><b>--mq-ops N</b></dt> 
<dd>stop after N bogo POSIX message send operations completed.</dd> 
<dt><b>--mq-size N</b></dt> 
<dd>specify size of POSIX message queue. The default size is 10 messages and most Linux systems this is the maximum allowed size for normal users. If the given size is greater than the allowed message queue size then a warning is issued and the maximum allowed size is used instead.</dd>
</dl> <dl> 
<dt><b>Memory remap stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--mremap N</b></dt> 
<dd>start N workers continuously calling <a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/2-mremap/">mremap</a>(2) and <a href="/docs/linux/man/2-munmap/">munmap</a>(2). The initial anonymous mapping is a large chunk (size specified by --mremap-bytes) and then iteratively halved in size by remapping all the way down to a page size and then back up to the original size. This worker is only available for Linux.</dd> 
<dt><b>--mremap-bytes N</b></dt> 
<dd>initially allocate N bytes per remap stress worker, the default is 256 MB. One can specify the size in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--mremap-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) remap'd pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--mremap-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--mremap-ops N</b></dt> 
<dd>stop mremap stress workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>Memory Sealing</b></dt> 

</dl> <dl> 
<dt><b>--mseal N</b></dt> 
<dd>start N memory sealing stressors that exercise <a href="/docs/linux/man/2-madvise/">madvise</a>(2), <a href="/docs/linux/man/2-mremap/">mremap</a>(2), <a href="/docs/linux/man/2-mprotect/">mprotect</a>(2) and mseal(2) operations on two pages of memory mapped anonymous private memory. Linux 6.10+ kernels only.</dd> 
<dt><b>--mseal-ops N</b></dt> 
<dd>stop after N msealed memory operations.</dd>
</dl> <dl> 
<dt><b>System V message IPC stressor</b></dt> 

</dl> <dl> 
<dt><b>--msg N</b></dt> 
<dd>start N sender and receiver processes that continually send and receive messages using System V message IPC.</dd> 
<dt><b>--msg-bytes N</b></dt> 
<dd>specify the size of the message being sent and received. Range 4 to 8192 bytes, default is 4 bytes.</dd> 
<dt><b>--msg-ops N</b></dt> 
<dd>stop after N bogo message send operations completed.</dd> 
<dt><b>--msg-types N</b></dt> 
<dd>select the quality of message types (mtype) to use. By default, msgsnd sends messages with a mtype of 1, this option allows one to send messages types in the range 1..N to exercise the message queue receive ordering. This will also impact throughput performance.</dd>
</dl> <dl> 
<dt><b>Synchronize file with memory map (msync) stressor</b></dt> 

</dl> <dl> 
<dt><b>--msync N</b></dt> 
<dd>start N stressors that msync data from a file backed memory mapping from memory back to the file and msync modified data from the file back to the mapped memory. This exercises the <a href="/docs/linux/man/2-msync/">msync</a>(2) MS_SYNC and MS_INVALIDATE sync operations.</dd> 
<dt><b>--msync-bytes N</b></dt> 
<dd>allocate N bytes for the memory mapped file, the default is 256 MB. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--msync-ops N</b></dt> 
<dd>stop after N msync bogo operations completed.</dd>
</dl> <dl> 
<dt><b>Synchronize file with memory map (msync) coherency stressor</b></dt> 

</dl> <dl> 
<dt><b>--msyncmany N</b></dt> 
<dd>start N stressors that memory map up to 32768 pages on the same page of a temporary file, change the first 32 bits in a page and msync the data back to the file. The other 32767 pages are examined to see if the 32 bit check value is msync'd back to these pages.</dd> 
<dt><b>--msyncmany-ops N</b></dt> 
<dd>stop after N msync calls in the msyncmany stressors are completed.</dd>
</dl> <dl> 
<dt><b>ISO C mtx (mutex) stressor</b></dt> 

</dl> <dl> 
<dt><b>--mtx N</b></dt> 
<dd>start N stressors that exercise ISO C mutex locking and unlocking.</dd> 
<dt><b>--mtx-ops N</b></dt> 
<dd>stop after N bogo mutex lock/unlock operations.</dd> 
<dt><b>--mtx-procs N</b></dt> 
<dd>By default 2 threads are used for locking/unlocking on a single mutex. This option allows the default to be changed to 2 to 64 concurrent threads.</dd>
</dl> <dl> 
<dt><b>Unmapping shared non-executable memory stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--munmap N</b></dt> 
<dd>start N stressors that exercise unmapping of shared non-executable mapped regions of child processes (Linux only). The unmappings map shared memory regions page by page with a prime sized stride that creates many temporary mapping holes. When the unmappings are complete the child will exit and a new one is started. Note that this may trigger segmentation faults in the child process, these are handled where possible by forcing the child process to call _exit(2).</dd> 
<dt><b>--munmap-ops N</b></dt> 
<dd>stop after N page unmappings.</dd>
</dl> <dl> 
<dt><b>Pthread mutex stressor</b></dt> 

</dl> <dl> 
<dt><b>--mutex N</b></dt> 
<dd>start N stressors that exercise pthread mutex locking and unlocking. If run with enough privilege then the FIFO scheduler is used and a random priority between 0 and 80% of the maximum FIFO priority level is selected for the locking operation. The minimum FIFO priority level is selected for the critical mutex section and unlocking operation to exercise random inverted priority scheduling.</dd> 
<dt><b>--mutex-affinity</b></dt> 
<dd>enable random CPU affinity changing between mutex lock and unlock.</dd> 
<dt><b>--mutex-ops N</b></dt> 
<dd>stop after N bogo mutex lock/unlock operations.</dd> 
<dt><b>--mutex-procs N</b></dt> 
<dd>By default 2 threads are used for locking/unlocking on a single mutex. This option allows the default to be changed to 2 to 64 concurrent threads.</dd>
</dl> <dl> 
<dt><b>High resolution and scheduler stressor via nanosleep calls</b></dt> 

</dl> <dl> 
<dt><b>--nanosleep N</b></dt> 
<dd>start N workers that each run pthreads that call <a href="/docs/linux/man/2-nanosleep/">nanosleep</a>(2) with random delays from 1 to 2↑18 nanoseconds. This should exercise the high resolution timers and scheduler.</dd> 
<dt><b>--nanosleep-method [ all | cstate | random | ns | us | ms ]</b></dt> 
<dd>select the nanosleep sleep duration method. By default, cstate residency durations (if they exist) and random durations are used. This option allows one to select one of the three methods:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>use cstate and random nanosecond durations.</td> </tr> <tr> <td>cstate</td> <td>use cstate nanosecond durations. It is recommended to also use --nanosleep-threads 1 to exercise less conconcurrent nanosleeps to allow CPUs to drop into deep C states.</td> </tr> <tr> <td>random</td> <td>use random nanosecond durations between 1 and 2↑18 nanoseconds.</td> </tr> <tr> <td>ns</td> <td>use 1ns (nanosecond) nanosleeps</td> </tr> <tr> <td>us</td> <td>use 1μs (microsecond) nanosleeps</td> </tr> <tr> <td>ms</td> <td>use 1ms (millisecond) nanosleeps</td> </tr> </table> </dd> 
<dt><b>--nanosleep-ops N</b></dt> 
<dd>stop the nanosleep stressor after N bogo nanosleep operations.</dd> 
<dt><b>--nanosleep-threads N</b></dt> 
<dd>specify the number of concurrent pthreads to run per stressor. The default is 8 and the allowed range is 1 to 1024.</dd>
</dl> <dl> 
<dt><b>Network device ioctl stressor</b></dt> 

</dl> <dl> 
<dt><b>--netdev N</b></dt> 
<dd>start N workers that exercise various netdevice <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands across all the available network devices. The ioctls exercised by this stressor are as follows: SIOCGIFCONF, SIOCGIFINDEX, SIOCGIFNAME, SIOCGIFFLAGS, SIOCGIFADDR, SIOCGIFNETMASK, SIOCGIFMETRIC, SIOCGIFMTU, SIOCGIFHWADDR, SIOCGIFMAP and SIOCGIFTXQLEN. See <a href="/docs/linux/man/7-netdevice/">netdevice</a>(7) for more details of these ioctl commands.</dd> 
<dt><b>--netdev-ops N</b></dt> 
<dd>stop after N netdev bogo operations are completed.</dd>
</dl> <dl> 
<dt><b>Netlink proc stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--netlink-proc N</b></dt> 
<dd>start N workers that spawn child processes and monitor fork/exec/exit process events via the proc netlink connector. Each event received is counted as a bogo op. This stressor can only be run on Linux and requires CAP_NET_ADMIN capability.</dd> 
<dt><b>--netlink-proc-ops N</b></dt> 
<dd>stop the proc netlink connector stressors after N bogo ops.</dd>
</dl> <dl> 
<dt><b>Netlink task stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--netlink-task N</b></dt> 
<dd>start N workers that collect task statistics via the netlink taskstats interface. This stressor can only be run on Linux and requires CAP_NET_ADMIN capability.</dd> 
<dt><b>--netlink-task-ops N</b></dt> 
<dd>stop the taskstats netlink connector stressors after N bogo ops.</dd>
</dl> <dl> 
<dt><b>Nice stressor</b></dt> 

</dl> <dl> 
<dt><b>--nice N</b></dt> 
<dd>start N CPU consuming workers that exercise the available nice levels. Each iteration forks off a child process that runs through all the nice levels running a busy loop for 0.1 seconds per level and then exits.</dd> 
<dt><b>--nice-ops N</b></dt> 
<dd>stop after N nice bogo nice loops</dd>
</dl> <dl> 
<dt><b>NO-OP CPU instruction stressor</b></dt> 

</dl> <dl> 
<dt><b>--nop N</b></dt> 
<dd>start N workers that consume CPU cycles issuing no-op instructions. This stressor is available if the assembler supports the &quot;nop&quot; instruction.</dd> 
<dt><b>--nop-instr INSTR</b></dt> 
<dd>use alternative nop instruction INSTR. For x86 CPUs INSTR can be one of nop, pause, nop2 (2 byte nop) through to nop15 (15 byte nop) and fnop. For ARM CPUs, INSTR can be one of nop or yield. For PPC64 CPUs, INSTR can be one of nop, mdoio, mdoom or yield. For S390 CPUs, INSTR can be one of nop or nopr. For other processors, INSTR is only nop. The random INSTR option selects a random mix of the available nop instructions. If the chosen INSTR generates an SIGILL signal, then the stressor falls back to the vanilla nop instruction.</dd> 
<dt><b>--nop-ops N</b></dt> 
<dd>stop nop workers after N no-op bogo operations. Each bogo-operation is equivalent to 256 loops of 256 no-op instructions.</dd>
</dl> <dl> 
<dt><b>/dev/null stressor</b></dt> 

</dl> <dl> 
<dt><b>--null N</b></dt> 
<dd>start N workers that exercise /dev/null with <a href="/docs/linux/man/2-write/">write</a>(2), <a href="/docs/linux/man/2-lseek/">lseek</a>(2), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2), <a href="/docs/linux/man/2-fallocate/">fallocate</a>(2) and <a href="/docs/linux/man/2-fdatasync/">fdatasync</a>(2) calls. For just /dev/null write benchmarking use the --null-write option.</dd> 
<dt><b>--null-ops N</b></dt> 
<dd>stop null stress workers after N /dev/null bogo operations.</dd> 
<dt><b>--null-write</b></dt> 
<dd>just write to /dev/null with 4 K writes with no additional exercising on /dev/null.</dd>
</dl> <dl> 
<dt><b>Migrate memory pages over NUMA nodes stressor</b></dt> 

</dl> <dl> 
<dt><b>--numa N</b></dt> 
<dd>start N workers that migrate stressors and a 4 MB memory mapped buffer around all the available NUMA nodes. This uses <a href="/docs/linux/man/2-migrate_pages/">migrate_pages</a>(2) to move the stressors and <a href="/docs/linux/man/2-mbind/">mbind</a>(2) and <a href="/docs/linux/man/2-move_pages/">move_pages</a>(2) to move the pages of the mapped buffer. After each move, the buffer is written to force activity over the bus which results in cache misses. This test will only run on hardware with NUMA enabled.  </dd> 
<dt><b>--numa-bytes N</b></dt> 
<dd>specify the total number bytes to be exercised by all the workers, the given size is divided by the number of workers and rounded to the nearest page size. The default is 4 MB per worker. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--numa-ops N</b></dt> 
<dd>stop NUMA stress workers after N bogo NUMA operations.</dd> 
<dt><b>--numa-shuffle-addr</b></dt> 
<dd>shuffle page order for the address list when calling <a href="/docs/linux/man/2-move_pages/">move_pages</a>(2)</dd> 
<dt><b>--numa-shuffle-node</b></dt> 
<dd>shuffle node order for the address list when calling <a href="/docs/linux/man/2-move_pages/">move_pages</a>(2)</dd>
</dl> <dl> 
<dt><b>NUMA page copying stressor</b></dt> 

</dl> <dl> 
<dt><b>--numacopy N</b></dt> 
<dd>start N workers that iterate over each NUMA node copying a local page of data to and from all the other NUMA nodes. The number of pages copied for each combination of node to node copy is output at the end of the run. The local node copies should be faster than the distant node copies. The stressor exercises NUMA node memory bus interconnect.</dd> 
<dt><b>--numacopy-affinity [ next | none | node | prev | random ]</b></dt> 
<dd>select the CPU affinity of copying process relative to the NODE where data is being copied from. This occurs 20 times per second. The options are described below:  <table> <tr> <td><b>Option</b></td> <td><b>Description</b></td> </tr> <tr> <td>next</td> <td>move process to a CPU associated with the next NUMA node. If there is no next node, use random CPU selection.</td> </tr> <tr> <td>none</td> <td>no process moving (default option)</td> </tr> <tr> <td>node</td> <td>move process to a CPU associated with the source NODE.</td> </tr> <tr> <td>prev</td> <td>move process to a CPU associated with the previous NUMA node. If there is no previous node, use random CPU selection.</td> </tr> <tr> <td>random</td> <td>move process to any random CPU.</td> </tr> </table> </dd> 
<dt><b>--numacopy-mode [ bind | interleave | preferred | weighted-interleave ]</b></dt> 
<dd>select mbind mode options, see <a href="/docs/linux/man/2-mbind/">mbind</a>(2) for an explanation of these modes.</dd> 
<dt><b>--numacopy-ops N</b></dt> 
<dd>stop after N NUMA copy bogo-operations. A bogo operation is 100 copies of pages to/from every node to every node.</dd>
</dl> <dl> 
<dt><b>Large pipe stressor</b></dt> 

</dl> <dl> 
<dt><b>--oom-pipe N</b></dt> 
<dd>start N workers that create as many pipes as allowed and exercise expanding and shrinking the pipes from the largest pipe size down to a page size. Data is written into the pipes and read out again to fill the pipe buffers. With the --aggressive mode enabled the data is not read out when the pipes are shrunk, causing the kernel to OOM processes aggressively. Running many instances of this stressor will force kernel to OOM processes due to the many large pipe buffer allocations.</dd> 
<dt><b>--oom-pipe-ops N</b></dt> 
<dd>stop after N bogo pipe expand/shrink operations.</dd>
</dl> <dl> 
<dt><b>Illegal instructions stressors</b></dt> 

</dl> <dl> 
<dt><b>--opcode N</b></dt> 
<dd>start N workers that fork off children that execute randomly generated executable code. This will generate issues such as illegal instructions, bus errors, segmentation faults, traps, floating point errors that are handled gracefully by the stressor.</dd> 
<dt><b>--opcode-method [ inc | mixed | random | text ]</b></dt> 
<dd>select the opcode generation method. By default, random bytes are used to generate the executable code. This option allows one to select one of the three methods:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>inc</td> <td>use incrementing 32 bit opcode patterns from 0x00000000 to 0xfffffff inclusive.</td> </tr> <tr> <td>mixed</td> <td>use a mix of incrementing 32 bit opcode patterns and random 32 bit opcode patterns that are also inverted, encoded with gray encoding and bit reversed.</td> </tr> <tr> <td>random</td> <td>generate opcodes using random bytes from a mwc random generator.</td> </tr> <tr> <td>text</td> <td>copies random chunks of code from the stress-ng text segment and randomly flips single bits in a random choice of 1/8th of the code.</td> </tr> </table> </dd> 
<dt><b>--opcode-ops N</b></dt> 
<dd>stop after N attempts to execute illegal code.</dd>
</dl> <dl> 
<dt><b>Opening file (open) stressor</b></dt> 

</dl> <dl> 
<dt><b>-o N, --open N</b></dt> 
<dd>start N workers that perform <a href="/docs/linux/man/2-open/">open</a>(2) and then <a href="/docs/linux/man/2-close/">close</a>(2) operations on /dev/zero. The maximum opens at one time is system defined, so the test will run up to this maximum, or 65536 open file descriptors, whichever comes first.</dd> 
<dt><b>--open-fd</b></dt> 
<dd>run a child process that scans /proc/$PID/fd and attempts to open the files that the stressor has opened. This exercises racing open/close operations on the proc interface.</dd> 
<dt><b>--open-max N</b></dt> 
<dd>try to open a maximum of N files (or up to the maximum per-process open file system limit). The value can be the number of files or a percentage of the maximum per-process open file system limit.</dd> 
<dt><b>--open-ops N</b></dt> 
<dd>stop the open stress workers after N bogo open operations.</dd>
</dl> <dl> 
<dt><b>OpenVPN DCO kernel driver stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--ovpn N</b></dt> 
<dd>start N workers that exercise the in-kernel OpenVPN data channel offload (ovpn) driver via its generic netlink API. Each worker creates an ovpn network interface and repeatedly issues a random mix of netlink commands against it: new peer, set peer, get peer, delete peer, new key, delete key, get key, swap keys, and connect. Keys are generated at runtime using <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2). Each successfully completed command loop is counted as one bogo op. This stressor requires the <b>ovpn</b> kernel module to be loaded, <b>libnl-3</b> to be present at build time, and <b>CAP_NET_ADMIN</b> capability.</dd> 
<dt><b>--ovpn-ops N</b></dt> 
<dd>stop the ovpn stressors after N bogo ops.</dd> 
<dt><b>--ovpn-tunnel</b></dt> 
<dd>instead of fuzzing the control plane, build a real two-endpoint DCO tunnel. Each worker takes a private network namespace and, inside it, creates two more network namespaces connected by a veth pair (the transport underlay, UDP or TCP and IPv4 or IPv6 chosen at random each cycle) and sets up an ovpn interface with a fixed shared key at each end; no interface is ever added to the host network namespace. It then keeps the tunnel live for a random period, mixing data-path traffic (the client injects packets so the kernel encrypts and decrypts them) with control-plane churn (the server creates, swaps and deletes peers and keys), and tears the tunnel down and rebuilds it, so the data path, the control plane and the teardown races are all exercised. Traffic is reported on all three axes a cycle varies over, as &quot;MB per sec encrypted, UDP transport, IPv4&quot; and the seven other combinations, taken from the kernel's own per-peer byte counters rather than estimated in userspace, and as a rate so that runs with different worker counts and timeouts stay comparable. Requires the <b>ovpn</b> kernel module plus CAP_SYS_ADMIN and CAP_NET_ADMIN; the stressor is skipped if no tunnel can be built.</dd>
</dl> <dl> 
<dt><b>Page table and TLB stressor</b></dt> 

</dl> <dl> 
<dt><b>--pagemove N</b></dt> 
<dd>start N workers that mmap a memory region (default 4 MB) and then shuffle pages to the virtual address of the previous page. Each page shuffle uses 3 mremap operations to move a page. This exercises page tables and Translation Lookaside Buffer (TLB) flushing.</dd> 
<dt><b>--pagemove-bytes N</b></dt> 
<dd>specify the size of the memory mapped region to be exercised. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--pagemove-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) mmap'd and mremap'd pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--pagemove-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--pagemove-ops N</b></dt> 
<dd>stop after N pagemove shuffling operations, where suffling all the pages in the mmap'd region is equivalent to 1 bogo-operation.</dd>
</dl> <dl> 
<dt><b>Page scattered mappings</b></dt> 

</dl> <dl> 
<dt><b>--pagescatter N</b></dt> 
<dd>start N workers that exercise memory mapping of batches of single single pages at randomly chosen addresses. Where possible, MAP_FIXED_NOREPLACE or MAP_FIXED <a href="/docs/linux/man/2-mmap/">mmap</a>(2) flags are used to try and mmap pages at fixed addresses across the address space, failing that a hinted address is used without these flags. Pages are then wrttien, read, set to PROT_NONE via <a href="/docs/linux/man/2-mprotect/">mprotect</a>(2) and then unmapped. This exercises page table traversal, the Translation Lookaside Buffer (TLB) and general page handling. The rate of these operations is also reported for the first stressor instance across the range of batches of single mappings.</dd> 
<dt><b>--pagescatter-numa</b></dt> 
<dd>assign memory mapped pages to NUMA nodes using a round-robin node selection. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--pagescatter-ops N</b></dt> 
<dd>stop after N bogo page mmapping operations.</dd> 
<dt><b>--pagescatter-order N</b></dt> 
<dd>attempt to map and use 2↑N maximum number of pages. This can be reduced to a lower value by the stressor if not enough free pages for all the pagescatter instances.</dd> 
<dt><b>--pagescatter-populate</b></dt> 
<dd>populate pages when they are memory paged rather than using copy-on-write page allocation when pages are written to.</dd>
</dl> <dl> 
<dt><b>Memory page swapping stressor</b></dt> 

</dl> <dl> 
<dt><b>--pageswap N</b></dt> 
<dd>start N workers that exercise page swap in and swap out. Pages are allocated and paged out using <a href="/docs/linux/man/2-madvise/">madvise</a>(2) MADV_PAGEOUT. When the maximum per process number of mmaps are reached or 65536 pages are allocated the pages are read to page them back in and unmapped in reverse mapping order.</dd> 
<dt><b>--pageswap-ops N</b></dt> 
<dd>stop after N page allocation bogo operations.</dd> 
<dt><b>--pageswap-pages N</b></dt> 
<dd>specify the maximum number of pages to be mmap'd per instance; range 1 to 1048576. The default is 65536 pages.</dd>
</dl> <dl> 
<dt><b>PCI sysfs stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--pci N</b></dt> 
<dd>exercise PCI sysfs by running N workers that read data (and mmap/unmap PCI config or PCI resource files). Linux only. Running as root will allow config and resource mmappings to be read and exercises PCI I/O mapping.</dd> 
<dt><b>--pci-dev xxxx:xx:xx.x</b></dt> 
<dd>specify a PCI device to exercise rather than exercise all PCI devices. The device is specified using the PCI device name xxxx:xx:xx.x where x is a hexadecimal digit.</dd> 
<dt><b>--pci-ops N</b></dt> 
<dd>stop pci stress workers after N PCI subdirectory exercising operations.</dd> 
<dt><b>--pci-ops-rate N</b></dt> 
<dd>specify the PCI bogo-ops per second rate. This is useful for PCI bandwidth limiting and on x86 systems this may reduce uncore transactions.</dd>
</dl> <dl> 
<dt><b>Personality stressor</b></dt> 

</dl> <dl> 
<dt><b>--personality N</b></dt> 
<dd>start N workers that attempt to set personality and get all the available personality types (process execution domain types) via the <a href="/docs/linux/man/2-personality/">personality</a>(2) system call. (Linux only).</dd> 
<dt><b>--personality-ops N</b></dt> 
<dd>stop personality stress workers after N bogo personality operations.</dd>
</dl> <dl> 
<dt><b>Mutex using Peterson algorithm stressor</b></dt> 

</dl> <dl> 
<dt><b>--peterson N</b></dt> 
<dd>start N workers that exercises mutex exclusion between two processes using shared memory with the Peterson Algorithm. Where possible this uses memory fencing and falls back to using GCC __sync_synchronize if they are not available. The stressors contain simple mutex and memory coherency sanity checks.</dd> 
<dt><b>--peterson-ops N</b></dt> 
<dd>stop peterson workers after N mutex operations.</dd>
</dl> <dl> 
<dt><b>Page mmap stressor</b></dt> 

</dl> <dl> 
<dt><b>--physpage N</b></dt> 
<dd>start N workers that use /proc/self/pagemap and /proc/kpagecount to determine the physical page and page count of a virtual mapped page and a page that is shared among all the stressors. Linux only and requires the CAP_SYS_ADMIN capabilities.</dd> 
<dt><b>--physpage-mtrr</b></dt> 
<dd>enable setting various memory type rage register (MTRR) types on physical pages (Linux and x86 only).</dd> 
<dt><b>--physpage-ops N</b></dt> 
<dd>stop physpage stress workers after N bogo physical address lookups.</dd>
</dl> <dl> 
<dt><b>Physical page mmap stressor (using /dev/mem)</b></dt> 

</dl> <dl> 
<dt><b>--physmmap N</b></dt> 
<dd>start N workers that try to mmap available System RAM (as specified by /proc/iomem) using /dev/mem and randomized private or shared pages. This requires CAP_SYS_ADMIN capabilities to fully read /proc/iomem and mmap onto /dev/mem. Note systems may be fully locked down and mmapping onto /dev/mem is impossible.</dd> 
<dt><b>--physmmap-ops N</b></dt> 
<dd>stop physmmap stress workers after N bogo mmap attempts.</dd> 
<dt><b>--physmmap-read</b></dt> 
<dd>perform 64 bit reads of all the data in each mmap'd page.</dd>
</dl> <dl> 
<dt><b>Process signals (pidfd_send_signal) stressor</b></dt> 

</dl> <dl> 
<dt><b>--pidfd N</b></dt> 
<dd>start N workers that exercise signal sending via the <a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a>(2) system call. This stressor creates child processes and checks if they exist and can be stopped, restarted and killed using the <a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a>(2) system call.</dd> 
<dt><b>--pidfd-ops N</b></dt> 
<dd>stop pidfd stress workers after N child processes have been created, tested and killed with pidfd_send_signal.</dd>
</dl> <dl> 
<dt><b>Localhost ICMP (ping) stressor</b></dt> 

</dl> <dl> 
<dt><b>--ping-sock N</b></dt> 
<dd>start N workers that send small randomized ICMP messages to the localhost across a range of ports (1024..65535) using a &quot;ping&quot; socket with an AF_INET domain, a SOCK_DGRAM socket type and an IPPROTO_ICMP protocol.</dd> 
<dt><b>--ping-sock-ops N</b></dt> 
<dd>stop the ping-sock stress workers after N ICMP messages are sent.</dd> 
<dt><b>--ping-sock-max-size N</b></dt> 
<dd>specify the maximum data size in bytes, with the range 9 to 65515 and the default as 12.</dd>
</dl> <dl> 
<dt><b>Large pipe stressor</b></dt> 

</dl> <dl> 
<dt><b>-p N, --pipe N</b></dt> 
<dd>start N workers that perform large pipe writes and reads to exercise pipe I/O. This exercises memory write and reads as well as context switching. Each worker has two processes, a reader and a writer.</dd> 
<dt><b>--pipe-data-size N</b></dt> 
<dd>specifies the size in bytes of each write to the pipe (range from 4 bytes to 4096 bytes). Setting a small data size will cause more writes to be buffered in the pipe, hence reducing the context switch rate between the pipe writer and pipe reader processes. The default size is the page size.</dd> 
<dt><b>--pipe-ops N</b></dt> 
<dd>stop pipe stress workers after N bogo pipe write operations.</dd> 
<dt><b>--pipe-readers N</b></dt> 
<dd>specify number of child reader processes reading on the pipe, default is 1.</dd> 
<dt><b>--pipe-size N</b></dt> 
<dd>specifies the size of the pipe in bytes (for systems that support the F_SETPIPE_SZ fcntl() command). Setting a small pipe size will cause the pipe to fill and block more frequently, hence increasing the context switch rate between the pipe writer and the pipe reader processes. As of version 0.15.11 the default size is 4096 bytes.</dd> 
<dt><b>--pipe-writers N</b></dt> 
<dd>specify number of child writer processes writing on the pipe, default is 1.</dd> 
<dt><b>--pipe-vmsplice</b></dt> 
<dd>use <a href="/docs/linux/man/2-vmsplice/">vmsplice</a>(2) to splice data pages to/from pipe. Requires pipe packet mode using O_DIRECT and buffer twice the size of the pipe to ensure verification data sequences.</dd>
</dl> <dl> 
<dt><b>Shared pipe stressor</b></dt> 

</dl> <dl> 
<dt><b>--pipeherd N</b></dt> 
<dd>start N workers that pass a 64 bit token counter to/from 100 child processes over a shared pipe. This forces a high context switch rate and can trigger a &quot;thundering herd&quot; of wakeups on processes that are blocked on pipe waits.</dd> 
<dt><b>--pipeherd-ops N</b></dt> 
<dd>stop pipe stress workers after N bogo pipe write operations.</dd> 
<dt><b>--pipeherd-procs N</b></dt> 
<dd>specify the number of child processes per stressor instance that share a pipe, range from 8 to 1024. The default is 100.</dd> 
<dt><b>--pipeherd-yield</b></dt> 
<dd>force a scheduling yield after each write, this increases the context switch rate.</dd>
</dl> <dl> 
<dt><b>Memory protection key mechanism stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--pkey N</b></dt> 
<dd>start N workers that change memory protection using a protection key pkey(2) and the <a href="/docs/linux/man/2-pkey_mprotect/">pkey_mprotect</a>(2) call (Linux only). This will try to allocate a pkey and use this for the page protection, however, if this fails then the special pkey -1 will be used (and the kernel will use the normal mprotect mechanism instead). Various page protection mixes of read/write/exec/none will be cycled through on randomly chosen pre-allocated pages.</dd> 
<dt><b>--pkey-ops N</b></dt> 
<dd>stop after N pkey_mprotect page protection cycles.</dd>
</dl> <dl> 
<dt><b>Stress-ng plugin stressor</b></dt> 

</dl> <dl> 
<dt><b>--plugin N</b></dt> 
<dd>start N workers that run user provided stressor functions loaded from a shared library. The shared library can contain one or more stressor functions prefixed with stress_ in their name. By default the plugin stressor will find all functions prefixed with stress_ in their name and exercise these one by one in a round-robin loop, but a specific stressor can be selected using the --plugin-method option. The stressor function takes no parameters and returns 0 for success and non-zero for failure (and will terminate the plugin stressor). Each time a stressor function is executed the bogo-op counter is incremented by one. The following example performs 10000 nop instructions per bogo-op:</dd>
</dl>

<pre>int stress_example(void)
{
        int i;
        for (i = 0; i &lt; 10000; i++) {
                __asm__ __volatile__(&quot;nop&quot;);
        }
        return 0;  /* Success */
}
</pre>
<p>and compile the source into a shared library as, for example:</p> 
<pre>gcc -fpic -shared -o example.so example.c
</pre>
<p>and run as using:</p> 
<pre>stress-ng --plugin 1 --plugin-so ./example.so
</pre><dl> 
<dt><b>--plugin-method function</b></dt> 
<dd>run a specific stressor function, specify the name without the leading stress_ prefix.</dd> 
<dt><b>--plugin-ops N</b></dt> 
<dd>stop after N iterations of the user provided stressor function(s).</dd> 
<dt><b>--plugin-so name</b></dt> 
<dd>specify the shared library containing the user provided stressor function(s).</dd>
</dl> <dl> 
<dt><b>Polling stressor</b></dt> 

</dl> <dl> 
<dt><b>-P N, --poll N</b></dt> 
<dd>start N workers that perform zero timeout polling via the <a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/2-ppoll/">ppoll</a>(2), <a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/2-pselect/">pselect</a>(2) and <a href="/docs/linux/man/3-sleep/">sleep</a>(3) calls. This wastes system and user time doing nothing.</dd> 
<dt><b>--poll-fds N</b></dt> 
<dd>specify the number of file descriptors to poll/ppoll/select/pselect on. The maximum number for select/pselect is limited by FD_SETSIZE and the upper maximum is also limited by the maximum number of pipe open descriptors allowed.</dd> 
<dt><b>--poll-ops N</b></dt> 
<dd>stop poll stress workers after N bogo poll operations.</dd> 
<dt><b>--poll-random-us N</b></dt> 
<dd>use a random timeout of N microseconds for <a href="/docs/linux/man/2-ppoll/">ppoll</a>(2) and <a href="/docs/linux/man/2-pselect/">pselect</a>(2) calls instead of the default of 20000 microseconds.</dd>
</dl> <dl> 
<dt><b>Power maths functions</b></dt> 

</dl> <dl> 
<dt><b>--powmath N</b></dt> 
<dd>start N workers that exercise various libm power functions with input values 0 to 1 in steps of 0.001; the results are sanity checked to ensure no variation occurs after each round of 10000 computations.</dd> 
<dt><b>--powmath-ops N</b></dt> 
<dd>stop after N power function bogo-operation loops.</dd> 
<dt><b>--powmath-method method</b></dt> 
<dd>specify a power function to exercise. Available power function stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the below power functions methods</td> </tr> <tr> <td>cpow</td> <td>complex double power function</td> </tr> <tr> <td>cpowf</td> <td>complex float power function</td> </tr> <tr> <td>cpowl</td> <td>complex long double power function</td> </tr> <tr> <td>csqrt</td> <td>complex double square root function (1/2 power)</td> </tr> <tr> <td>csqrtf</td> <td>complex float square root function (1/2 power)</td> </tr> <tr> <td>csqrtl</td> <td>complex long double square root function (1/2 power)</td> </tr> <tr> <td>cbrt</td> <td>double cube root function (1/3 power)</td> </tr> <tr> <td>cbrtf</td> <td>float cube root function (1/3 power)</td> </tr> <tr> <td>cbrtl</td> <td>long double cube root function (1/3 power)</td> </tr> <tr> <td>hypot</td> <td>double Euclidean distance function (hypotenuse)</td> </tr> <tr> <td>hypotf</td> <td>float Euclidean distance function (hypotenuse)</td> </tr> <tr> <td>hypotl</td> <td>long double Euclidean distance function (hypotenuse)</td> </tr> <tr> <td>pow</td> <td>double power function</td> </tr> <tr> <td>powf</td> <td>float power function</td> </tr> <tr> <td>powl</td> <td>long double power function</td> </tr> <tr> <td>sqrt</td> <td>double square root function (1/2 power)</td> </tr> <tr> <td>sqrtf</td> <td>float square root function (1/2 power)</td> </tr> <tr> <td>sqrtl</td> <td>long double square root function (1/2 power)</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>Prctl stressor</b></dt> 

</dl> <dl> 
<dt><b>--prctl N</b></dt> 
<dd>start N workers that exercise the majority of the <a href="/docs/linux/man/2-prctl/">prctl</a>(2) system call options. Each batch of prctl calls is performed inside a new child process to ensure the limit of prctl is contained inside a new process every time. Some prctl options are architecture specific, however, this stressor will exercise these even if they are not implemented.</dd> 
<dt><b>--prctl-ops N</b></dt> 
<dd>stop prctl workers after N batches of prctl calls</dd>
</dl> <dl> 
<dt><b>L3 cache prefetching stressor</b></dt> 

</dl> <dl> 
<dt><b>--prefetch N</b></dt> 
<dd>start N workers that benchmark prefetch and non-prefetch reads of a L3 cache sized buffer. The buffer is read with loops of 8 × 64 bit reads per iteration. In the prefetch cases, data is prefetched ahead of the current read position by various sized offsets, from 64 bytes to 8 K to find the best memory read throughput. The stressor reports the non-prefetch read rate and the best prefetched read rate. It also reports the prefetch offset and an estimate of the amount of time between the prefetch issue and the actual memory read operation. These statistics will vary from run-to-run due to system noise and CPU frequency scaling.</dd> 
<dt><b>--prefetch-l3-size N</b></dt> 
<dd>specify the size of the l3 cache</dd> 
<dt><b>--prefetch-method N</b></dt> 
<dd>select the prefetching method. Available methods are:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>builtin</td> <td>Use the __builtin_prefetch(3) function for prefetching. This is the default.</td> </tr> <tr> <td>builtinl0</td> <td>Use the __builtin_prefetch(3) function for prefetching, with a locality 0 hint.</td> </tr> <tr> <td>builtinl3</td> <td>Use the __builtin_prefetch(3) function for prefetching, with a locality 3 hint.</td> </tr> <tr> <td>dcbt</td> <td>Use the ppc64 dcbt instruction to fetch data into the L1 cache (ppc64 only).</td> </tr> <tr> <td>dcbtst</td> <td>Use the ppc64 dcbtst instruction to fetch data into the L1 cache (ppc64 only).</td> </tr> <tr> <td>prefetcht0</td> <td>Use the x86 prefetcht0 instruction to prefetch data into all levels of the cache hierarchy (x86 only).</td> </tr> <tr> <td>prefetcht1</td> <td>Use the x86 prefetcht1 instruction (temporal data with respect to first level cache) to prefetch data into level 2 cache and higher (x86 only).</td> </tr> <tr> <td>prefetcht2</td> <td>Use the x86 prefetcht2 instruction (temporal data with respect to second level cache) to prefetch data into level 2 cache and higher (x86 only).</td> </tr> <tr> <td>prefetchnta</td> <td>Use the x86 prefetchnta instruction (non-temporal data with respect to all cache levels) into a location close to the processor, minimizing cache pollution (x86 only).</td> </tr> <tr> <td>prfm_pldl1keep</td> <td>Use the aarch64 prfm instruction with pld1keep operation (retained or temporal prefetch, allocated in the cache normally) to prefetch data into level 1 of the cache hierarchy (aarch64 only).</td> </tr> <tr> <td>prfm_pldl2keep</td> <td>Use the aarch64 prfm instruction with pld1keep operation (retained or temporal prefetch, allocated in the cache normally) to prefetch data into level 2 of the cache hierarchy (aarch64 only).</td> </tr> <tr> <td>prfm_pldl3keep</td> <td>Use the aarch64 prfm instruction with pld1keep operation (retained or temporal prefetch, allocated in the cache normally) to prefetch data into level 3 of the cache hierarchy (aarch64 only).</td> </tr> <tr> <td>prfm_pldl1strm</td> <td>Use the aarch64 prfm instruction with pld1strm operation (streaming or non-temporal prefetch, for data that is used only once) to prefetch data into level 1 of the cache hierarchy (aarch64 only).</td> </tr> <tr> <td>prfm_pldl2strm</td> <td>Use the aarch64 prfm instruction with pld1strm operation (streaming or non-temporal prefetch, for data that is used only once) to prefetch data into level 2 of the cache hierarchy (aarch64 only).</td> </tr> <tr> <td>prfm_pldl3strm</td> <td>Use the aarch64 prfm instruction with pld1strm operation (streaming or non-temporal prefetch, for data that is used only once) to prefetch data into level 3 of the cache hierarchy (aarch64 only).</td> </tr> </table> </dd> 
<dt><b>--prefetch-ops N</b></dt> 
<dd>stop prefetch stressors after N benchmark operations</dd>
</dl> <dl> 
<dt><b>Prime number search (using large integers) stressor</b></dt> 

</dl> <dl> 
<dt><b>--prime N</b></dt> 
<dd>start N workers that find prime numbers using the GNU Multiple Precision Arithmetic Library for large integers. The GMP mpz_nextprime function is used to find primes and it uses a probabilistic algorithm to identify /bin/bash: line 1: :w: command not found to find larger and larger primes, hence the bogo-op rate will reduce over time.</dd> 
<dt><b>--prime-method [ factorial | inc | pwr2 | pwr10 ]</b></dt> 
<dd>selects the method of calculating the next value from where to start searching primes and hence how large the primes get. The default is inc, the methods to start searching for primes are described as follows.  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>factorial</td> <td>start of search based on factorial expansion. This grows rapidly.</td> </tr> <tr> <td>inc</td> <td>start of search based on increments by 2. This grows very slowly.</td> </tr> <tr> <td>pwr2</td> <td>start of search based on powers of 2. Grows relatively quickly.</td> </tr> <tr> <td>pwr10</td> <td>start of search based on powers of 10. Grows by 1 digit per iteration and grows quickly.</td> </tr> </table> </dd> 
<dt><b>--prime-ops N</b></dt> 
<dd>stop after finding N prime numbers.</dd> 
<dt><b>--prime-progress</b></dt> 
<dd>show the number of primes found and length of largest prime found. This is displayed either every 60 seconds or more than 60 seconds if it takes longer to find the next prime.</dd> 
<dt><b>--prime-start N</b></dt> 
<dd>start the prime search from value N. The value may be expressed as an integer value or as a floating point value (e.g. 1e200 to express a very large starting value).</dd>
</dl> <dl> 
<dt><b>Priority inversion stressor</b></dt> 

</dl> <dl> 
<dt><b>--prio-inv N</b></dt> 
<dd>start N workers that exercise mutex lock priority inversion scheduling. Three child processes run with low, medium and high FIFO scheduling priorities. The processes with low and high priorities share a mutex lock that both try to lock and unlock, aiming to make the low priority process block the high priority process. Meanwhile the middle priority process will run in priority over the low priority process, causing the high priority process to become unrunnable.</dd> 
<dt><b>--prio-inv-ops N</b></dt> 
<dd>stop after N bogo lock/unlock operations.</dd> 
<dt><b>--prio-inv-type [ inherit | none | protect ]</b></dt> 
<dd>select the mutex lock priority inversion type, described as follows:  <table> <tr> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>inherit</td> <td>The priority of the process owning the mutex lock is run with the highest priority of any other process waiting on the lock to avoid priority inversion deadlock.</td> </tr> <tr> <td>none</td> <td>The priority of the process owning the mutex lock is not affected by its mutex ownership. This may lead to the high priority process to become unrunnable on a single thread system.</td> </tr> <tr> <td>protect</td> <td>The priority of the process owning the mutex lock is given the priority of the mutex (in this stress test case, the maximum priority) during the lock ownership.</td> </tr> </table> </dd> 
<dt><b>--prio-inv-policy [ batch | ext | idle | fifo | other | rr ]</b></dt> 
<dd>select the scheduling policy. &quot;Normal&quot; policies (batch, ext, idle and other) can be selected as an unprivileged user, however &quot;Real Time&quot; policies (fifo and rr) can only be selected with the appropriate privilege. By default &quot;fifo&quot; is selected but it will fall back to &quot;other&quot; for unprivileged users.</dd>
</dl> <dl> 
<dt><b>Privileged CPU instructions stressor</b></dt> 

</dl> <dl> 
<dt><b>--priv-instr N</b></dt> 
<dd>start N workers that exercise various architecture specific privileged instructions that cannot be executed by userspace programs. These instructions will be trapped and processed by SIGSEGV or SIGILL signal handlers.</dd> 
<dt><b>--priv-instr-ops N</b></dt> 
<dd>stop priv-instr stressors after N rounds of executing privileged instructions.</dd>
</dl> <dl> 
<dt><b>/proc stressor</b></dt> 

</dl> <dl> 
<dt><b>--procfs N</b></dt> 
<dd>start N workers that read files from /proc and recursively read files from /proc/self (Linux only).</dd> 
<dt><b>--procfs-ops N</b></dt> 
<dd>stop procfs reading after N bogo read operations. Note, since the number of entries may vary between kernels, this bogo ops metric is probably very misleading.</dd>
</dl> <dl> 
<dt><b>pwrite/pread lseek I/O stressor</b></dt> 

</dl> <dl> 
<dt><b>--pseek N</b></dt> 
<dd>start N workers that exercise <a href="/docs/linux/man/2-pwrite/">pwrite</a>(2) and <a href="/docs/linux/man/2-pread/">pread</a>(2) with <a href="/docs/linux/man/2-lseek/">lseek</a>(2) positioning tests. Each worker has 4 sub-processes that perform repeated pwrite and pread operations using the same shared file descriptor. Two of the processes are started using pthreads (if available), another two processes are started with <a href="/docs/linux/man/2-fork/">fork</a>(2). Using pwrite and pread should perform I/O without altering the shared file descriptor file offset. The main worker process performs I/O using <a href="/docs/linux/man/2-lseek/">lseek</a>(2)/write(2) and <a href="/docs/linux/man/2-lseek/">lseek</a>(2)/read(2) calls that change the file offset; lseeks are sanity checked to see if they are being altered by pwrite and pread calls.</dd> 
<dt><b>--pseek-io-size N</b></dt> 
<dd>specify size of each write/read I/O operation in bytes. Size can be from 1 byte to 1 MB.</dd> 
<dt><b>--pseek-ops N</b></dt> 
<dd>stop after N writes by the main worker process.</dd> 
<dt><b>--pseek-rand</b></dt> 
<dd>normally each sub-process writes to a fix file offset, using this option will randomize the offset on each write/read cycle.</dd>
</dl> <dl> 
<dt><b>Pthread stressor</b></dt> 

</dl> <dl> 
<dt><b>--pthread N</b></dt> 
<dd>start N workers that iteratively creates and terminates multiple pthreads (the default is 1024 pthreads per worker). In each iteration, each newly created pthread waits until the worker has created all the pthreads and then they all terminate together.</dd> 
<dt><b>--pthread-max N</b></dt> 
<dd>create N pthreads per worker. If the product of the number of pthreads by the number of workers is greater than the soft limit of allowed pthreads then the maximum is re-adjusted down to the maximum allowed.</dd> 
<dt><b>--pthread-ops N</b></dt> 
<dd>stop pthread workers after N bogo pthread create operations.</dd>
</dl> <dl> 
<dt><b>Ptrace stressor</b></dt> 

</dl> <dl> 
<dt><b>--ptrace N</b></dt> 
<dd>start N workers that fork and trace system calls of a child process using <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2).</dd> 
<dt><b>--ptrace-ops N</b></dt> 
<dd>stop ptrace workers after N bogo system calls are traced.</dd>
</dl> <dl> 
<dt><b>Pointer Chasing stressor</b></dt> 

</dl> <dl> 
<dt><b>--ptr-chase N</b></dt> 
<dd>start N workers that chase memory pointers around page sized nodes of pointers. By default each stressor instance allocates 4096 pages of nodes, each node is an array of pointers that are randomly set to point to other node pages. The stressors follow randomly chosen pointers from each node, chasing around the entire node space. This exercises pointer fetching, pointer dereferencing and is a cache-read exercising stressor. The nodes are allocated with 50% of pages from the heap and 50% from mmap'd memory.</dd> 
<dt><b>--ptr-chase-ops N</b></dt> 
<dd>stop after N pointer chases</dd> 
<dt><b>--ptr-chase-pages N</b></dt> 
<dd>select the number of pages to allocate for the nodes.</dd>
</dl> <dl> 
<dt><b>Pseudo-terminals (pty) stressor</b></dt> 

</dl> <dl> 
<dt><b>--pty N</b></dt> 
<dd>start N workers that repeatedly attempt to open pseudoterminals and perform various pty <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls upon the ptys before closing them.</dd> 
<dt><b>--pty-max N</b></dt> 
<dd>try to open a maximum of N pseudoterminals, the default is 65536. The allowed range of this setting is 8..65536.</dd> 
<dt><b>--pty-ops N</b></dt> 
<dd>stop pty workers after N pty bogo operations.</dd>
</dl> <dl> 
<dt><b>Qsort stressor</b></dt> 

</dl> <dl> 
<dt><b>-Q, --qsort N</b></dt> 
<dd>start N workers that sort 32 bit integers using <a href="/docs/linux/man/3-qsort/">qsort</a>(3).</dd> 
<dt><b>--qsort-method [ qsort-libc | qsort-bm ]</b></dt> 
<dd>select either the libc implementation of qsort or the J. L. Bentley and M. D. McIlroy implementation of qsort. The default is the libc implementation.</dd> 
<dt><b>--qsort-ops N</b></dt> 
<dd>stop qsort stress workers after N bogo qsorts.</dd> 
<dt><b>--qsort-size N</b></dt> 
<dd>specify number of 32 bit integers to sort, default is 262144 (256 × 1024).</dd>
</dl> <dl> 
<dt><b>Quota stressor</b></dt> 

</dl> <dl> 
<dt><b>--quota N</b></dt> 
<dd>start N workers that exercise the Q_GETQUOTA, Q_GETFMT, Q_GETINFO, Q_GETSTATS and Q_SYNC <a href="/docs/linux/man/2-quotactl/">quotactl</a>(2) commands on all the available mounted block based file systems. Requires CAP_SYS_ADMIN capability to run.</dd> 
<dt><b>--quota-ops N</b></dt> 
<dd>stop quota stress workers after N bogo quotactl operations.</dd>
</dl> <dl> 
<dt><b>Process scheduler stressor</b></dt> 

</dl> <dl> 
<dt><b>--race-sched N</b></dt> 
<dd>start N workers that exercise rapid changing CPU affinity child processes both from the controlling stressor and by the child processes. Child processes are created and terminated rapidly with the aim to create race conditions where affinity changing occurs during process run states.</dd> 
<dt><b>--race-sched-method [ all | next | prev | rand | randinc | syncnext | syncprev ]</b></dt> 
<dd>Select the method moving a process to a specific CPU. Available methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the race-sched methods as listed below:</td> </tr> <tr> <td>next</td> <td>move a process to the next CPU, wrap around to zero when maximum CPU is reached.</td> </tr> <tr> <td>prev</td> <td>move a process to the previous CPU, wrap around to the maximum CPU when the first CPU is reached.</td> </tr> <tr> <td>rand</td> <td>move a process to any randomly chosen CPU.</td> </tr> <tr> <td>randinc</td> <td>move a process to the current CPU + a randomly chosen value 1..4, modulo the number of CPUs.</td> </tr> <tr> <td>syncnext</td> <td>move synchronously all the race-sched stressor processes to the next CPU every second; this loads just 1 CPU at a time in a round-robin method.</td> </tr> <tr> <td>syncprev</td> <td>move synchronously all the race-sched stressor processes to the previous CPU every second; this loads just 1 CPU at a time in a round-robin method.</td> </tr> </table> </dd> 
<dt><b>--race-sched-ops N</b></dt> 
<dd>stop after N process creation bogo-operations.</dd>
</dl> <dl> 
<dt><b>Radixsort stressor</b></dt> 

</dl> <dl> 
<dt><b>--radixsort N</b></dt> 
<dd>start N workers that sort random 8 byte strings using <a href="/docs/linux/man/3-radixsort/">radixsort</a>(3)</dd> 
<dt><b>--radixsort-method [ radixsort-libc | radixsort-nonlibc ]</b></dt> 
<dd>select either the libc implementation of radixsort or an optimized implementation of radixsort. The default is the libc implementation if it is available.</dd> 
<dt><b>--radixsort-ops N</b></dt> 
<dd>stop radixsort stress workers after N bogo radixsorts.</dd> 
<dt><b>--radixsort-size N</b></dt> 
<dd>specify number of strings to sort, default is 262144 (256 × 1024).</dd>
</dl> <dl> 
<dt><b>RAM filesystem stressor</b></dt> 

</dl> <dl> 
<dt><b>--ramfs N</b></dt> 
<dd>start N workers mounting a memory based file system using ramfs and tmpfs (Linux only). This alternates between mounting and umounting a ramfs or tmpfs file system using the traditional <a href="/docs/linux/man/2-mount/">mount</a>(2) and <a href="/docs/linux/man/2-umount/">umount</a>(2) system call as well as the newer Linux 5.2 <a href="/docs/linux/man/2-fsopen/">fsopen</a>(2), <a href="/docs/linux/man/2-fsmount/">fsmount</a>(2), <a href="/docs/linux/man/2-fsconfig/">fsconfig</a>(2) and <a href="/docs/linux/man/2-move_mount/">move_mount</a>(2) system calls if they are available. The default ram file system size is 2 MB.</dd> 
<dt><b>--ramfs-fill</b></dt> 
<dd>fill ramfs with zero'd data using <a href="/docs/linux/man/2-fallocate/">fallocate</a>(2) if it is available or multiple calls to <a href="/docs/linux/man/2-write/">write</a>(2) if not.</dd> 
<dt><b>--ramfs-ops N</b></dt> 
<dd>stop after N ramfs mount operations.</dd> 
<dt><b>--ramfs-size N</b></dt> 
<dd>set the ramfs size (must be multiples of the page size).</dd>
</dl> <dl> 
<dt><b>Raw device stressor</b></dt> 

</dl> <dl> 
<dt><b>--rawdev N</b></dt> 
<dd>start N workers that read the underlying raw drive device using direct IO reads. The device (with minor number 0) that stores the current working directory is the raw device to be read by the stressor. The read size is exactly the size of the underlying device block size. By default, this stressor will exercise all of the rawdev methods (see the --rawdev-method option). This is a Linux only stressor and requires root privilege to be able to read the raw device.</dd> 
<dt><b>--rawdev-method method</b></dt> 
<dd>Available rawdev stress methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the rawdev stress methods as listed below:</td> </tr> <tr> <td>sweep</td> <td>repeatedly read across the raw device from the 0th block to the end block in steps of the number of blocks on the device / 128 and back to the start again.</td> </tr> <tr> <td>wiggle</td> <td>repeatedly read across the raw device in 128 evenly steps with each step reading 1024 blocks backwards from each step.</td> </tr> <tr> <td>ends</td> <td>repeatedly read the first and last 128 start and end blocks of the raw device alternating from start of the device to the end of the device.</td> </tr> <tr> <td>random</td> <td>repeatedly read 256 random blocks</td> </tr> <tr> <td>burst</td> <td>repeatedly read 256 sequential blocks starting from a random block on the raw device.</td> </tr> </table> </dd> 
<dt><b>--rawdev-ops N</b></dt> 
<dd>stop the rawdev stress workers after N raw device read bogo operations.</dd>
</dl> <dl> 
<dt><b>Random list stressor</b></dt> 

</dl> <dl> 
<dt><b>--randlist N</b></dt> 
<dd>start N workers that creates a list of objects in randomized memory order and traverses the list setting and reading the objects. This is designed to exercise memory and cache thrashing. Normally the objects are allocated on the heap, however for objects of page size or larger there is a 1 in 16 chance of objects being allocated using shared anonymous memory mapping to mix up the address spaces of the allocations to create more TLB thrashing.</dd> 
<dt><b>--randist-compact</b></dt> 
<dd>Allocate all the list objects using one large heap allocation and divide this up for all the list objects. This removes the overhead of the heap keeping track of each list object, hence uses less memory.</dd> 
<dt><b>--randlist-items N</b></dt> 
<dd>Allocate N items on the list. By default, 100000 items are allocated.</dd> 
<dt><b>--randlist-ops N</b></dt> 
<dd>stop randlist workers after N list traversals</dd> 
<dt><b>--randlist-size N</b></dt> 
<dd>Allocate each item to be N bytes in size. By default, the size is 64 bytes of data payload plus the list handling pointer overhead.</dd>
</dl> <dl> 
<dt><b>Localhost raw socket stressor</b></dt> 

</dl> <dl> 
<dt><b>--rawsock N</b></dt> 
<dd>start N workers that send and receive packet data using raw sockets on the localhost. Requires CAP_NET_RAW to run.</dd> 
<dt><b>--rawsock-ops N</b></dt> 
<dd>stop rawsock workers after N packets are received.</dd> 
<dt><b>--rawsock-port P</b></dt> 
<dd>start at socket port P. For N rawsock worker processes, ports P to P + (N − 1) are used (wrapped to keep in range of 1024 to 65535). The default port is port 45000.</dd>
</dl> <dl> 
<dt><b>Localhost ethernet raw packets stressor</b></dt> 

</dl> <dl> 
<dt><b>--rawpkt N</b></dt> 
<dd>start N workers that sends and receives ethernet packets using raw packets on the localhost via the loopback device. Requires CAP_NET_RAW to run.</dd> 
<dt><b>--rawpkt-ops N</b></dt> 
<dd>stop rawpkt workers after N packets from the sender process are received.</dd> 
<dt><b>--rawpkt-port N</b></dt> 
<dd>start at port P. For N rawpkt worker processes, ports P to P + (N − 1) are used (wrapped to keep in range of 1024 to 65535). The default port is port 49920.</dd> 
<dt><b>--rawpkt-rxring N</b></dt> 
<dd>setup raw packets with RX ring with N number of blocks, this selects TPACKET_V. N must be one of 1, 2, 4, 8 or 16.</dd>
</dl> <dl> 
<dt><b>Localhost raw UDP packet stressor</b></dt> 

</dl> <dl> 
<dt><b>--rawudp N</b></dt> 
<dd>start N workers that send and receive UDP packets containing a process ID using raw sockets on the localhost. Requires CAP_NET_RAW to run.</dd> 
<dt><b>--rawudp-if NAME</b></dt> 
<dd>use network interface NAME. If the interface NAME does not exist, is not up or does not support the domain then the loopback (lo) interface is used as the default.</dd> 
<dt><b>--rawudp-ops N</b></dt> 
<dd>stop rawudp workers after N packets are received.</dd> 
<dt><b>--rawudp-port N</b></dt> 
<dd>start at port P. For N rawudp worker processes, ports P to P + (N − 1) are used (wrapped to keep in range of 1024 to 65535). The default port is port 50176.</dd>
</dl> <dl> 
<dt><b>Random number generator stressor</b></dt> 

</dl> <dl> 
<dt><b>--rdrand N</b></dt> 
<dd>start N workers that read a random number from an on-chip random number generator This uses the rdrand instruction on Intel x86 processors or the darn instruction on PowerPC processors.</dd> 
<dt><b>--rdrand-ops N</b></dt> 
<dd>stop rdrand stress workers after N bogo rdrand operations (1 bogo op = 2048 random bits successfully read).</dd> 
<dt><b>--rdrand-seed</b></dt> 
<dd>use rdseed instead of rdrand (x86 only).</dd>
</dl> <dl> 
<dt><b>Read-ahead stressor</b></dt> 

</dl> <dl> 
<dt><b>--readahead N</b></dt> 
<dd>start N workers that randomly seek and perform 4096 byte read/write I/O operations on a file with <a href="/docs/linux/man/2-readahead/">readahead</a>(2). The default file size is 64 MB. Readaheads and reads are batched into 16 readaheads and then 16 reads.</dd> 
<dt><b>--readahead-bytes N</b></dt> 
<dd>set the size of readahead file, the default is 1 GB. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--readahead-ops N</b></dt> 
<dd>stop readahead stress workers after N bogo read operations.</dd>
</dl> <dl> 
<dt><b>Reboot stressor</b></dt> 

</dl> <dl> 
<dt><b>--reboot N</b></dt> 
<dd>start N workers that exercise the <a href="/docs/linux/man/2-reboot/">reboot</a>(2) system call. When possible, it will create a process in a PID namespace and perform a reboot power off command that should shutdown the process. Also, the stressor exercises invalid reboot magic values and invalid reboots when there are insufficient privileges that will not actually reboot the system.</dd> 
<dt><b>--reboot-ops N</b></dt> 
<dd>stop the reboot stress workers after N bogo reboot cycles.</dd>
</dl> <dl> 
<dt><b>POSIX regular expressions stressor</b></dt> 

</dl> <dl> 
<dt><b>--regex N</b></dt> 
<dd>start N workers that compile various POSIX regular expressions and execute them against a set of text strings. This exercises the regex C library with a range of various simple and complex regex expressions.</dd> 
<dt><b>--regex-ops N</b></dt> 
<dd>stop after N regex compilations.</dd>
</dl> <dl> 
<dt><b>CPU registers stressor</b></dt> 

</dl> <dl> 
<dt><b>--regs N</b></dt> 
<dd>start N workers that shuffle data around the CPU registers exercising register move instructions. Each bogo-op represents 1000 calls of a shuffling function that shuffles the registers 32 times. Only implemented for the GCC compiler since this requires register annotations and optimization level 0 to compile appropriately.</dd> 
<dt><b>--regs-bitflip</b></dt> 
<dd>flip all the bits (invert) in each register after each register has been re-assigned. On some processors this may consume more power and generate more heat.</dd> 
<dt><b>--regs-ops N</b></dt> 
<dd>stop regs stressors after N bogo operations.</dd>
</dl> <dl> 
<dt><b>Memory page reordering stressor</b></dt> 

</dl> <dl> 
<dt><b>--remap N</b></dt> 
<dd>start N workers that map 512 pages and re-order these pages using the deprecated system call <a href="/docs/linux/man/2-remap_file_pages/">remap_file_pages</a>(2). Several page re-orderings are exercised: forward, reverse, random and many pages to 1 page.</dd> 
<dt><b>--remap-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) mmap'd huge pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--remap-ops N</b></dt> 
<dd>stop after N remapping bogo operations.</dd> 
<dt><b>--remap-pages N</b></dt> 
<dd>specify number of pages to remap, must be a power of 2, default is 512 pages.</dd>
</dl> <dl> 
<dt><b>Renaming file stressor</b></dt> 

</dl> <dl> 
<dt><b>-R N, --rename N</b></dt> 
<dd>start N workers that each create a file and then repeatedly rename it.</dd> 
<dt><b>--rename-ops N</b></dt> 
<dd>stop rename stress workers after N bogo rename operations.</dd>
</dl> <dl> 
<dt><b>Process rescheduling stressor</b></dt> 

</dl> <dl> 
<dt><b>--resched N</b></dt> 
<dd>start N workers that exercise process rescheduling. Each stressor spawns a child process for each of the positive nice levels and iterates over the nice levels from 0 to the lowest priority level (highest nice value). For each of the nice levels 1024 iterations over 3 non-real time scheduling policies SCHED_OTHER, SCHED_BATCH and SCHED_IDLE are set and a <a href="/docs/linux/man/2-sched_yield/">sched_yield</a>(2) occurs to force heavy rescheduling activity. When the -v verbose option is used the distribution of the number of yields across the nice levels is printed for the first stressor out of the N stressors.</dd> 
<dt><b>--resched-ops N</b></dt> 
<dd>stop after N rescheduling sched_yield calls.</dd>
</dl> <dl> 
<dt><b>System resources stressor</b></dt> 

</dl> <dl> 
<dt><b>--resources N</b></dt> 
<dd>start N workers that consume various system resources. Each worker will spawn a default of 256 child processes that iterate 1024 times consuming shared memory, heap, stack, temporary files and various file descriptors (eventfds, memoryfds, userfaultfds, pipes and sockets).</dd> 
<dt><b>--resources-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) mmap'd pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--resources-num N</b></dt> 
<dd>specify the number of resource loops used per child process to consume N allocation and accessing rounds of resources. The default is 1024.</dd> 
<dt><b>--resources-ops N</b></dt> 
<dd>stop after N resource child forks.</dd> 
<dt><b>--resources-procs N</b></dt> 
<dd>specify the number of child process to spawn per stressor instance, range 1 to 4096. The default is 256.</dd>
</dl> <dl> 
<dt><b>Writing temporary files in reverse position stressor</b></dt> 

</dl> <dl> 
<dt><b>--revio N</b></dt> 
<dd>start N workers continually writing in reverse position order to temporary files. The default mode is to stress test reverse position ordered writes with randomly sized sparse holes between each write. With the --aggressive option enabled without any --revio-opts options the revio stressor will work through all the --revio-opt options one by one to cover a range of I/O options.</dd> 
<dt><b>--revio-bytes N</b></dt> 
<dd>write N bytes for each revio process, the default is 1 GB. One can specify the size as % of free space on the file system or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--revio-opts list</b></dt> 
<dd>specify various stress test options as a comma separated list. Options are the same as --hdd-opts but without the iovec option and with a readahead option to force a readahead action over the entire file once it has been completely written.</dd> 
<dt><b>--revio-ops N</b></dt> 
<dd>stop revio stress workers after N bogo operations.</dd> 
<dt><b>--revio-write-size N</b></dt> 
<dd>specify size of each write in bytes. Size can be from 1 byte to 4 MB.</dd>
</dl> <dl> 
<dt><b>Ring pipes stressor</b></dt> 

</dl> <dl> 
<dt><b>--ring-pipe N</b></dt> 
<dd>start N workers that move data around a ring of pipes using poll to detect when data is ready to copy. By default, 256 pipes are used with two 4096 byte items of data being copied around the ring of pipes. Data is copied using read and write system calls. If the splice system call is available then one can use splice to use more efficient in-kernel data passing instead of buffer copying.</dd> 
<dt><b>--ring-pipe-num N</b></dt> 
<dd>specify the number of pipes to use. Ranges from 4 to 262144, default is 256.</dd> 
<dt><b>--ring-pipe-ops N</b></dt> 
<dd>stop after N pipe data transfers.</dd> 
<dt><b>--ring-pipe-size N</b></dt> 
<dd>specify the size of data being copied in bytes. Ranges from 1 to 4096, default is 4096.</dd> 
<dt><b>--ring-pipe-splice</b></dt> 
<dd>enable splice to move data between pipes (only if splice() is available).</dd>
</dl> <dl> 
<dt><b>Rlimit stressor</b></dt> 

</dl> <dl> 
<dt><b>--rlimit N</b></dt> 
<dd>start N workers that exceed resource limits via setting rlimit(2) and trying to exceed these limits, generating SIGXCPU, SIGXFSZ and SIGSEGV signals.</dd> 
<dt><b>--rlimit-ops N</b></dt> 
<dd>stop after N bogo resource limited SIGXCPU, SIGXFSZ and SIGSEGV signals have been caught.</dd>
</dl> <dl> 
<dt><b>VM reverse-mapping stressor</b></dt> 

</dl> <dl> 
<dt><b>--rmap N</b></dt> 
<dd>start N workers that exercise the VM reverse-mapping. This creates 16 processes per worker that write/read multiple file-backed memory mappings. There are 64 lots of 4 page mappings made onto the file, with each mapping overlapping the previous by 3 pages and at least 1 page of non-mapped memory between each of the mappings. Data is synchronously msync'd to the file 1 in every 256 iterations in a random manner.</dd> 
<dt><b>--rmap-ops N</b></dt> 
<dd>stop after N bogo rmap memory writes/reads.</dd> 
<dt><b>--rmap-procs N</b></dt> 
<dd>specify the number of processes per worker to exercise the reverse mapping. The range is 8 to 256, with a default of 16.</dd>
</dl> <dl> 
<dt><b>Read-only file system stressor</b></dt> 

</dl> <dl> 
<dt><b>--rofs N</b></dt> 
<dd>start N workers that exercise read-only mounted file systems. By default this will try and exercise all mounted read-only file systems with <a href="/docs/linux/man/2-access/">access</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-lstat/">lstat</a>(2), <a href="/docs/linux/man/2-listxattr/">listxattr</a>(2), <a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/2-lseek/">lseek</a>(2), <a href="/docs/linux/man/2-flock/">flock</a>(2) and <a href="/docs/linux/man/2-statx/">statx</a>(2) system calls.</dd> 
<dt><b>--rofs-dir directory</b></dt> 
<dd>specify a directory where a read-only file system is mounted, this overrides the default to find mounted read-only file systems.</dd> 
<dt><b>--rofs-ops N</b></dt> 
<dd>stop after N read-only file system bogo-operations.</dd>
</dl> <dl> 
<dt><b>1 bit rotation stressor</b></dt> 

</dl> <dl> 
<dt><b>--rotate N</b></dt> 
<dd>start N workers that exercise 1 bit rotates left and right of unsigned integer variables. The default will rotate four 8, 16, 32, 64 (and if supported 128) bit values 10000 times in a loop per bogo-op.</dd> 
<dt><b>--rotate-method method</b></dt> 
<dd>specify the method of rotation to use. The `all' method uses all the methods and is the default.  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>exercise with all the rotate stressor methods (see below):</td> </tr> <tr> <td>rol8</td> <td>8 bit unsigned rotate left by 1 bit</td> </tr> <tr> <td>ror8</td> <td>8 bit unsigned rotate right by 1 bit</td> </tr> <tr> <td>rol16</td> <td>16 bit unsigned rotate left by 1 bit</td> </tr> <tr> <td>ror16</td> <td>16 bit unsigned rotate right by 1 bit</td> </tr> <tr> <td>rol32</td> <td>32 bit unsigned rotate left by 1 bit</td> </tr> <tr> <td>ror32</td> <td>32 bit unsigned rotate right by 1 bit</td> </tr> <tr> <td>rol64</td> <td>64 bit unsigned rotate left by 1 bit</td> </tr> <tr> <td>ror64</td> <td>64 bit unsigned rotate right by 1 bit</td> </tr> <tr> <td>rol128</td> <td>128 bit unsigned rotate left by 1 bit</td> </tr> <tr> <td>ror128</td> <td>128 bit unsigned rotate right by 1 bit</td> </tr> </table> </dd> 
<dt><b>--rotate-ops N</b></dt> 
<dd>stop after N bogo rotate operations.</dd>
</dl> <dl> 
<dt><b>Restartable sequences (rseq) stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--rseq N</b></dt> 
<dd>start N workers that exercise restartable sequences via the rseq(2) system call. This loops over a long duration critical section that is likely to be interrupted. A rseq abort handler keeps count of the number of interruptions and a SIGSEGV handler also tracks any failed rseq aborts that can occur if there is a mismatch in a rseq check signature. Linux only.</dd> 
<dt><b>--rseq-ops N</b></dt> 
<dd>stop after N bogo rseq operations. Each bogo rseq operation is equivalent to 10000 iterations over a long duration rseq handled critical section.</dd>
</dl> <dl> 
<dt><b>Real-time clock stressor</b></dt> 

</dl> <dl> 
<dt><b>--rtc N</b></dt> 
<dd>start N workers that exercise the real time clock (RTC) interfaces via /dev/rtc and /sys/class/rtc/rtc0. No destructive writes (modifications) are performed on the RTC. This is a Linux only stressor.</dd> 
<dt><b>--rtc-ops N</b></dt> 
<dd>stop after N bogo RTC interface accesses.</dd>
</dl> <dl> 
<dt><b>Scheduler mix stressor</b></dt> 

</dl> <dl> 
<dt><b>--schedmix N</b></dt> 
<dd>start N workers that each start child processes that repeatedly select random a scheduling policy and then executes a short duration randomly chosen time consuming activity. This exercises rapid rescheduling of processes and generates a large amount of scheduling timer interrupts.</dd> 
<dt><b>--schedmix-cpumix</b></dt> 
<dd>move child processes to randomly chosen CPUs for CPU mixing</dd> 
<dt><b>--schedmix-ops N</b></dt> 
<dd>stop after N scheduling mixed operations.</dd> 
<dt><b>--schedmix-procs N</b></dt> 
<dd>specify the number of child processes to run for each stressor instance, range from 1 to 64, default is 16.</dd>
</dl> <dl> 
<dt><b>Scheduling policy stressor</b></dt> 

</dl> <dl> 
<dt><b>--schedpolicy N</b></dt> 
<dd>start N workers that set the worker to various available scheduling policies out of SCHED_OTHER, SCHED_BATCH, SCHED_IDLE, SCHED_FIFO, SCHED_RR, SCHED_DEADLINE and SCHED_EXT. For the real time scheduling policies a random sched priority is selected between the minimum and maximum scheduling priority settings.</dd> 
<dt><b>--schedpolicy-cpumix</b></dt> 
<dd>move child processes to randomly chosen CPUs for CPU mixing</dd> 
<dt><b>--schedpolicy-ops N</b></dt> 
<dd>stop after N bogo scheduling policy changes.</dd> 
<dt><b>--schedpolicy-rand</b></dt> 
<dd>Select scheduling policy randomly so that the new policy is always different to the previous policy. The default is to work through the scheduling policies sequentially.</dd>
</dl> <dl> 
<dt><b>Stream control transmission protocol (SCTP) stressor</b></dt> 

</dl> <dl> 
<dt><b>--sctp N</b></dt> 
<dd>start N workers that perform network sctp stress activity using the Stream Control Transmission Protocol (SCTP). This involves client/server processes performing rapid connect, send/receives and disconnects on the local host.</dd> 
<dt><b>--sctp-domain D</b></dt> 
<dd>specify the domain to use, the default is ipv4. Currently ipv4 and ipv6 are supported.</dd> 
<dt><b>--sctp-if NAME</b></dt> 
<dd>use network interface NAME. If the interface NAME does not exist, is not up or does not support the domain then the loopback (lo) interface is used as the default.</dd> 
<dt><b>--sctp-max-size N</b></dt> 
<dd>specify the maximum data size in bytes, with the range 16 to 65535 and the default as 8192.</dd> 
<dt><b>--sctp-ops N</b></dt> 
<dd>stop sctp workers after N bogo operations.</dd> 
<dt><b>--sctp-port P</b></dt> 
<dd>start at sctp port P. For N sctp worker processes, ports P to P + (N − 1) are used (wrapped to keep in range of 1024 to 65535). The default port is port 50176.</dd> 
<dt><b>--sctp-sched [ fc | fcfs | prio | rr | wfq ]</b></dt> 
<dd>specify SCTP scheduler, one of fc (fair capacity), fcfs (first come first served, the default), prio (priority), rr (round-robin) or wfq (weighted fair queueing)</dd>
</dl> <dl> 
<dt><b>File sealing (SEAL) stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--seal N</b></dt> 
<dd>start N workers that exercise the <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) SEAL commands on a page sized anonymous file created using <a href="/docs/linux/man/2-memfd_create/">memfd_create</a>(2). After each SEAL command is issued the stressor also sanity checks if the seal operation has sealed the file correctly. (Linux only).</dd> 
<dt><b>--seal-ops N</b></dt> 
<dd>stop after N bogo seal operations.</dd>
</dl> <dl> 
<dt><b>Secure computing stressor</b></dt> 

</dl> <dl> 
<dt><b>--seccomp N</b></dt> 
<dd>start N workers that exercise the Secure Computing system call filtering. Each worker creates child processes that write a short message to /dev/null and then exits. 2% of the child processes have a seccomp filter that disallows the write system call and hence it is killed by seccomp with a SIGSYS. Note that this stressor can generate many audit log messages each time the child is killed. Requires CAP_SYS_ADMIN to run.</dd> 
<dt><b>--seccomp-ops N</b></dt> 
<dd>stop seccomp stress workers after N seccomp filter tests.</dd>
</dl> <dl> 
<dt><b>Secret memory stressor (Linux ≥ 5.11)</b></dt> 

</dl> <dl> 
<dt><b>--secretmem N</b></dt> 
<dd>start N workers that mmap pages using file mapping off a <a href="/docs/linux/man/2-memfd_secret/">memfd_secret</a>(2) file descriptor. Each stress loop iteration will expand the mappable region by 3 pages using ftruncate and mmap and touches the pages. The pages are then fragmented by unmapping the middle page and then umapping the first and last pages. This tries to force page fragmentation and also trigger out of memory (OOM) kills of the stressor when the secret memory is exhausted. Note this is a Linux 5.11+ only stressor and the kernel needs to be booted with &quot;secretmem=&quot; option to allocate a secret memory reservation.</dd> 
<dt><b>--secretmem-ops N</b></dt> 
<dd>stop secretmem stress workers after N stress loop iterations.</dd>
</dl> <dl> 
<dt><b>File seek stressor</b></dt> 

</dl> <dl> 
<dt><b>--seek N</b></dt> 
<dd>start N workers that randomly seeks and performs 512 byte read/write I/O operations on a file. The default file size is 16 GB.</dd> 
<dt><b>--seek-ops N</b></dt> 
<dd>stop seek stress workers after N bogo seek operations.</dd> 
<dt><b>--seek-punch</b></dt> 
<dd>punch randomly located 8 K holes into the file to cause more extents to force a more demanding seek stressor, (Linux only).</dd> 
<dt><b>--seek-size N</b></dt> 
<dd>specify the size of the file in bytes. Small file sizes allow the I/O to occur in the cache, causing greater CPU load. Large file sizes force more I/O operations to drive causing more wait time and more I/O on the drive. One can specify the size in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd>
</dl> <dl> 
<dt><b>POSIX semaphore stressor</b></dt> 

</dl> <dl> 
<dt><b>--sem N</b></dt> 
<dd>start N workers that perform POSIX semaphore wait and post operations. By default, a parent and 4 children are started per worker to provide some contention on the semaphore. This stresses fast semaphore operations and produces rapid context switching.</dd> 
<dt><b>--sem-ops N</b></dt> 
<dd>stop semaphore stress workers after N bogo semaphore operations.</dd> 
<dt><b>--sem-procs N</b></dt> 
<dd>start N child workers per worker to provide contention on the semaphore, the default is 4 and a maximum of 64 are allowed.</dd> 
<dt><b>--sem-shared</b></dt> 
<dd>share the semaphore across all sem stressor instances. Normally each semaphore stressor shares a semaphore with its child processes, this option produces more locking contention and less throughput by sharing a semaphore across all semaphore stressor processes.</dd>
</dl> <dl> 
<dt><b>System V semaphore stressor</b></dt> 

</dl> <dl> 
<dt><b>--sem-sysv N</b></dt> 
<dd>start N workers that perform System V semaphore wait and post operations. By default, a parent and 4 children are started per worker to provide some contention on the semaphore. This stresses fast semaphore operations and produces rapid context switching.</dd> 
<dt><b>--sem-sysv-ops N</b></dt> 
<dd>stop semaphore stress workers after N bogo System V semaphore operations.</dd> 
<dt><b>--sem-sysv-procs N</b></dt> 
<dd>start N child processes per worker to provide contention on the System V semaphore, the default is 4 and a maximum of 64 are allowed.</dd> 
<dt><b>--sem-sysv-setall</b></dt> 
<dd>sets the semval values for all the semaphores in the child's semaphore set. This depends on the semctl SETALL op being defined and GETALL succeeding and is an opt-in option as it will affect the semaphore being exercised.</dd>
</dl> <dl> 
<dt><b>Sendfile stressor</b></dt> 

</dl> <dl> 
<dt><b>--sendfile N</b></dt> 
<dd>start N workers that send an empty file to /dev/null using the <a href="/docs/linux/man/2-sendfile/">sendfile</a>(2) call. This operation spends nearly all the time in the kernel. The default sendfile size is 4 MB. The sendfile options are for Linux only.</dd> 
<dt><b>--sendfile-ops N</b></dt> 
<dd>stop sendfile workers after N sendfile bogo operations.</dd> 
<dt><b>--sendfile-size N</b></dt> 
<dd>specify the size to be copied with each sendfile call. The default size is 4 MB. One can specify the size in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd>
</dl> <dl> 
<dt><b>Sessions stressor</b></dt> 

</dl> <dl> 
<dt><b>--session N</b></dt> 
<dd>start N workers that create child and grandchild processes that set and get their session ids. 25% of the grandchild processes are not waited for by the child to create orphaned sessions that need to be reaped by init.</dd> 
<dt><b>--session-ops N</b></dt> 
<dd>stop session workers after N child processes are spawned and reaped.</dd>
</dl> <dl> 
<dt><b>Setting data in the Kernel stressor</b></dt> 

</dl> <dl> 
<dt><b>--set N</b></dt> 
<dd>start N workers that call system calls that try to set data in the kernel, currently these are: <a href="/docs/linux/man/2-setgid/">setgid</a>(2), <a href="/docs/linux/man/2-sethostname/">sethostname</a>(2), <a href="/docs/linux/man/2-setpgid/">setpgid</a>(2), <a href="/docs/linux/man/2-setpgrp/">setpgrp</a>(2), <a href="/docs/linux/man/2-setuid/">setuid</a>(2), <a href="/docs/linux/man/2-setgroups/">setgroups</a>(2), <a href="/docs/linux/man/2-setreuid/">setreuid</a>(2), <a href="/docs/linux/man/2-setregid/">setregid</a>(2), <a href="/docs/linux/man/2-setresuid/">setresuid</a>(2), <a href="/docs/linux/man/2-setresgid/">setresgid</a>(2) and <a href="/docs/linux/man/2-setrlimit/">setrlimit</a>(2). Some of these system calls are OS specific.</dd> 
<dt><b>--set-ops N</b></dt> 
<dd>stop set workers after N bogo set operations.</dd>
</dl> <dl> 
<dt><b>Shellsort stressor</b></dt> 

</dl> <dl> 
<dt><b>--shellsort N</b></dt> 
<dd>start N workers that sort 32 bit integers using shellsort(3).</dd> 
<dt><b>--shellsort-ops N</b></dt> 
<dd>stop shellsort stress workers after N bogo shellsorts.</dd> 
<dt><b>--shellsort-size N</b></dt> 
<dd>specify number of 32 bit integers to sort, default is 262144 (256 × 1024).</dd>
</dl> <dl> 
<dt><b>POSIX shared memory stressor</b></dt> 

</dl> <dl> 
<dt><b>--shm N</b></dt> 
<dd>start N workers that open and allocate shared memory objects using the POSIX shared memory interfaces. By default, the test will repeatedly create and destroy 32 shared memory objects, each of which is 8 MB in size.</dd> 
<dt><b>--shm-bytes N</b></dt> 
<dd>specify the size of the POSIX shared memory objects to be created. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--shm-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) shared memory objects into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--shm-objs N</b></dt> 
<dd>specify the number of shared memory objects to be created.</dd> 
<dt><b>--shm-ops N</b></dt> 
<dd>stop after N POSIX shared memory create and destroy bogo operations are complete.</dd>
</dl> <dl> 
<dt><b>System V shared memory stressor</b></dt> 

</dl> <dl> 
<dt><b>--shm-sysv N</b></dt> 
<dd>start N workers that allocate shared memory using the System V shared memory interface. By default, the test will repeatedly create and destroy 8 shared memory segments, each of which is 8 MB in size.</dd> 
<dt><b>--shm-sysv-bytes N</b></dt> 
<dd>specify the size of the shared memory segment to be created. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--shm-sysv-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) shared memory segment into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--shm-sysv-ops N</b></dt> 
<dd>stop after N shared memory create and destroy bogo operations are complete.</dd> 
<dt><b>--shm-sysv-segs N</b></dt> 
<dd>specify the number of shared memory segments to be created. The default is 8 segments.</dd>
</dl> <dl> 
<dt><b>SIGABRT stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigabrt N</b></dt> 
<dd>start N workers that create children that are killed by SIGABRT signals or by calling <a href="/docs/linux/man/3-abort/">abort</a>(3).</dd> 
<dt><b>--sigabrt-ops N</b></dt> 
<dd>stop the sigabrt workers after N SIGABRT signals are successfully handled.</dd>
</dl> <dl> 
<dt><b>SIGBUS stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigbus N</b></dt> 
<dd>start N workers that rapidly create and catch bus errors generated via misaligned access and accessing a file backed memory mapping that does not have file storage to back the page being accessed.</dd> 
<dt><b>--sigbus-ops N</b></dt> 
<dd>stop sigbus stress workers after N bogo bus errors.</dd>
</dl> <dl> 
<dt><b>SIGCHLD stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigchld N</b></dt> 
<dd>start N workers that create children to generate SIGCHLD signals. This exercises children that exit (CLD_EXITED), get killed (CLD_KILLED), get stopped (CLD_STOPPED) or continued (CLD_CONTINUED).</dd> 
<dt><b>--sigchld-ops N</b></dt> 
<dd>stop the sigchld workers after N SIGCHLD signals are successfully handled.</dd>
</dl> <dl> 
<dt><b>SIGFD stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--sigfd N</b></dt> 
<dd>start N workers that generate SIGRT signals and are handled by reads by a child process using a file descriptor set up using <a href="/docs/linux/man/2-signalfd/">signalfd</a>(2). (Linux only). This will generate a heavy context switch load when all CPUs are fully loaded.</dd> 
<dt><b>--sigfd-ops</b></dt> 
<dd>stop sigfd workers after N bogo SIGUSR1 signals are sent.</dd>
</dl> <dl> 
<dt><b>SIGFPE stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigfpe N</b></dt> 
<dd>start N workers that rapidly cause division by zero SIGFPE faults.</dd> 
<dt><b>--sigfpe-ops N</b></dt> 
<dd>stop sigfpe stress workers after N bogo SIGFPE faults.</dd>
</dl> <dl> 
<dt><b>SIGHUP stressor</b></dt> 

</dl> <dl> 
<dt><b>--sighup N</b></dt> 
<dd>start N workers that generate SIGHUP signals using raise(2) and by killing a group leader process with a child process indirectly receiving SIGHUP when it loses the group leader.</dd> 
<dt><b>--sighup-ops N</b></dt> 
<dd>stop sighup stressor workers after N SIGHUP signals</dd>
</dl> <dl> 
<dt><b>SIGILL stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigill N</b></dt> 
<dd>start N workers that execute illegal instructions to generate SIGILL signals.</dd> 
<dt><b>--sigill-ops N</b></dt> 
<dd>stop sigill stressor workers after N SIGILL signals</dd>
</dl> <dl> 
<dt><b>SIGIO stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigio N</b></dt> 
<dd>start N workers that read data from a child process via a pipe and generate SIGIO signals. This exercises asynchronous I/O via SIGIO.</dd> 
<dt><b>--sigio-ops N</b></dt> 
<dd>stop sigio stress workers after handling N SIGIO signals.</dd>
</dl> <dl> 
<dt><b>Signal stressor</b></dt> 

</dl> <dl> 
<dt><b>--signal N</b></dt> 
<dd>start N workers that exercise the signal system call three different signal handlers, SIG_IGN (ignore), a SIGCHLD handler and SIG_DFL (default action). For the SIGCHLD handler, the stressor sends itself a SIGCHLD signal and checks if it has been handled. For other handlers, the stressor checks that the SIGCHLD handler has not been called. This stress test calls the signal system call directly when possible and will try to avoid the C library attempt to replace signal with the more modern sigaction system call.</dd> 
<dt><b>--signal-ops N</b></dt> 
<dd>stop signal stress workers after N rounds of signal handler setting.</dd>
</dl> <dl> 
<dt><b>Nested signal handling stressor</b></dt> 

</dl> <dl> 
<dt><b>--signest N</b></dt> 
<dd>start N workers that exercise nested signal handling. A signal is raised and inside the signal handler a different signal is raised, working through a list of signals to exercise. An alternative signal stack is used that is large enough to handle all the nested signal calls. The -v option will log the approximate size of the stack required and the average stack size per nested call.</dd> 
<dt><b>--signest-ops N</b></dt> 
<dd>stop after handling N nested signals.</dd>
</dl> <dl> 
<dt><b>Pending signals stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigpending N</b></dt> 
<dd>start N workers that check if SIGUSR1 signals are pending. This stressor masks SIGUSR1, generates a SIGUSR1 signal and uses <a href="/docs/linux/man/2-sigpending/">sigpending</a>(2) to see if the signal is pending. Then it unmasks the signal and checks if the signal is no longer pending.</dd> 
<dt><b>--sigpending-ops N</b></dt> 
<dd>stop sigpending stress workers after N bogo sigpending pending/unpending checks.</dd>
</dl> <dl> 
<dt><b>SIGPIPE stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigpipe N</b></dt> 
<dd>start N workers that repeatedly spawn off child processes that exit before a parent can complete a pipe write, causing a SIGPIPE signal. The child processes are either spawned using <a href="/docs/linux/man/2-clone/">clone</a>(2) if it is available or use the slower <a href="/docs/linux/man/2-fork/">fork</a>(2) instead.</dd> 
<dt><b>--sigpipe-ops N</b></dt> 
<dd>stop N workers after N SIGPIPE signals have been caught and handled.</dd>
</dl> <dl> 
<dt><b>Signal queueing stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigq N</b></dt> 
<dd>start N workers that rapidly send SIGUSR1 signals using <a href="/docs/linux/man/3-sigqueue/">sigqueue</a>(3) to child processes that wait for the signal via <a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a>(2).</dd> 
<dt><b>--sigq-ops N</b></dt> 
<dd>stop sigq stress workers after N bogo signal send operations.</dd>
</dl> <dl> 
<dt><b>Real-time signals stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigrt N</b></dt> 
<dd>start N workers that each create child processes to handle SIGRTMIN to SIGRMAX real time signals. The parent sends each child process a RT signal via siqueue(2) and the child process waits for this via <a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a>(2). When the child receives the signal it then sends a RT signal to one of the other child processes also via <a href="/docs/linux/man/2-sigqueue/">sigqueue</a>(2).</dd> 
<dt><b>--sigrt-ops N</b></dt> 
<dd>stop sigrt stress workers after N bogo sigqueue signal send operations.</dd>
</dl> <dl> 
<dt><b>SIGSEGV stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigsegv N</b></dt> 
<dd>start N workers that rapidly create and catch segmentation faults generated via illegal memory access, illegal vdso system calls, illegal port reads, illegal interrupts or access to x86 time stamp counter.</dd> 
<dt><b>--sigsegv-ops N</b></dt> 
<dd>stop sigsegv stress workers after N bogo segmentation faults.</dd>
</dl> <dl> 
<dt><b>SIGSTOP stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigstop N</b></dt> 
<dd>start N workers that have a child process that stops itself with SIGSTOP and a parent process that detects this with a SIGCHLD so that it can resume the child with a SIGCONT signal.</dd> 
<dt><b>--sigstop-ops N</b></dt> 
<dd>stop after N kills using SIGSTOP and SIGCONT</dd>
</dl> <dl> 
<dt><b>Waiting for process signals stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigsuspend N</b></dt> 
<dd>start N workers that each spawn off 4 child processes that wait for a SIGUSR1 signal from the parent using <a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a>(2). The parent sends SIGUSR1 signals to each child in rapid succession. Each sigsuspend wakeup is counted as one bogo operation.</dd> 
<dt><b>--sigsuspend-ops N</b></dt> 
<dd>stop sigsuspend stress workers after N bogo sigsuspend wakeups.</dd>
</dl> <dl> 
<dt><b>SIGTRAP stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigtrap N</b></dt> 
<dd>start N workers that exercise the SIGTRAP signal. For systems that support SIGTRAP, the signal is generated using raise(SIGTRAP). Only x86 Linux systems the SIGTRAP is also generated by an int 3 instruction.</dd> 
<dt><b>--sigtrap-ops N</b></dt> 
<dd>stop sigtrap stress workers after N SIGTRAP signals have been handled.</dd>
</dl> <dl> 
<dt><b>SIGURG stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigurg N</b></dt> 
<dd>start workers that exercise the SIGURG signal by sending out-of-band data over a TCP/IP IPv4 socket stream.</dd> 
<dt><b>--sigurg-ops N</b></dt> 
<dd>stop sigurg stressor workers after N SIGURG signals have been handled.</dd>
</dl> <dl> 
<dt><b>SIGVTARLM stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigvtalrm N</b></dt> 
<dd>start N workers that exercise the SIGVTALRM signal using an ITIMER_VIRTUAL itimer and a busy loop that consumes CPU time calling getitimer for the ITIMER_VIRTUAL timer.</dd> 
<dt><b>--sigvtalrm-ops N</b></dt> 
<dd>stop sigvtalrm stress workers after N SIGVTALRM signals have been handled.</dd>
</dl> <dl> 
<dt><b>SIGXCPU stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigxcpu N</b></dt> 
<dd>start N workers that exercise the SIGXCPU stressor. A busy loop generates SIGXCPU signals by setting a 0 second run time limit followed by a <a href="/docs/linux/man/2-sched_yield/">sched_yield</a>(2) call.</dd> 
<dt><b>--sigxcpu-ops N</b></dt> 
<dd>stop sigsxcpu stress workers after N bogo SIGXCPU signal attempts.</dd>
</dl> <dl> 
<dt><b>SIGXFSZ stressor</b></dt> 

</dl> <dl> 
<dt><b>--sigxfsz N</b></dt> 
<dd>start N workers that exercise the SIGXFSZ stressor. A random 32 bit file size limit is set and data is written outside this size limit to generate a SIGXFSZ signal.</dd> 
<dt><b>--sigxfsz-ops N</b></dt> 
<dd>stop sigsxfsz stress workers after N bogo SIGXFSZ signal attempts.</dd>
</dl> <dl> 
<dt><b>Random memory and processor cache line stressor via a skiplist</b></dt> 

</dl> <dl> 
<dt><b>--skiplist N</b></dt> 
<dd>start N workers that store and then search for integers using a skiplist. By default, 65536 integers are added and searched. This is a useful method to exercise random access of memory and processor cache.</dd> 
<dt><b>--skiplist-ops N</b></dt> 
<dd>stop the skiplist worker after N skiplist store and search cycles are completed.</dd> 
<dt><b>--skiplist-size N</b></dt> 
<dd>specify the size (number of integers) to store and search in the skiplist. Size can be from 1 K to 4 M.</dd>
</dl> <dl> 
<dt><b>Time interrupts and context switches stressor</b></dt> 

</dl> <dl> 
<dt><b>--sleep N</b></dt> 
<dd>start N workers that spawn off multiple threads that each perform multiple sleeps of ranges 1us to 0.1s. This creates multiple context switches and timer interrupts.</dd> 
<dt><b>--sleep-max P</b></dt> 
<dd>start P threads per worker. The default is 1024, the maximum allowed is 30000.</dd> 
<dt><b>--sleep-ops N</b></dt> 
<dd>stop after N sleep bogo operations.</dd>
</dl> <dl> 
<dt><b>System management interrupts (SMI) stressor</b></dt> 

</dl> <dl> 
<dt><b>--smi N</b></dt> 
<dd>start N workers that attempt to generate system management interrupts (SMIs) into the x86 ring -2 system management mode (SMM) by exercising the advanced power management (APM) port 0xb2. This requires the --pathological option and root privilege and is only implemented on x86 Linux platforms. This probably does not work in a virtualized environment. The stressor will attempt to determine the time stolen by SMIs with some naïve benchmarking.</dd> 
<dt><b>--smi-ops N</b></dt> 
<dd>stop after N attempts to trigger the SMI.</dd>
</dl> <dl> 
<dt><b>Network socket stressor</b></dt> 

</dl> <dl> 
<dt><b>-S N, --sock N</b></dt> 
<dd>start N workers that perform various socket stress activity. This involves a pair of client/server processes performing rapid connects, sends, receives and disconnects on the local host.</dd> 
<dt><b>--sock-domain D</b></dt> 
<dd>specify the domain to use, the default is ipv4. Currently ipv4, ipv6 and unix are supported.</dd> 
<dt><b>--sock-if NAME</b></dt> 
<dd>use network interface NAME. If the interface NAME does not exist, is not up or does not support the domain then the loopback (lo) interface is used as the default.</dd> 
<dt><b>--sock-msgs N</b></dt> 
<dd>send N messages per connect, send/receive, disconnect iteration. The default is 1000 messages. If N is too small then the rate is throttled back by the overhead of socket connect and disconnect (on Linux, one needs to increase /proc/sys/net/netfilter/nf_conntrack_max to allow more connections).</dd> 
<dt><b>--sock-nodelay</b></dt> 
<dd>This disables the TCP Nagle algorithm, so data segments are always sent as soon as possible. This stops data from being buffered before being transmitted, hence resulting in poorer network utilisation and more context switches between the sender and receiver.</dd> 
<dt><b>--sock-ops N</b></dt> 
<dd>stop socket stress workers after N bogo operations.</dd> 
<dt><b>--sock-opts [ random | send | sendmsg | sendmmsg ]</b></dt> 
<dd>by default, messages are sent using <a href="/docs/linux/man/2-send/">send</a>(2). This option allows one to specify the sending method using <a href="/docs/linux/man/2-send/">send</a>(2), <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2), <a href="/docs/linux/man/2-sendmmsg/">sendmmsg</a>(2) or a random selection of one of these 3 on each iteration. Note that sendmmsg is only available for Linux systems that support this system call.</dd> 
<dt><b>--sock-port P</b></dt> 
<dd>start at socket port P. For N socket worker processes, ports P to P + (N − 1) are used (wrapped to keep in range of 1024 to 65535). The default port is port 50944.</dd> 
<dt><b>--sock-protocol P</b></dt> 
<dd>Use the specified protocol P, default is tcp. Options are tcp and mptcp (if supported by the operating system).</dd> 
<dt><b>--sock-type [ stream | seqpacket ]</b></dt> 
<dd>specify the socket type to use. The default type is stream. seqpacket currently only works for the unix socket domain.</dd> 
<dt><b>--sock-zerocopy</b></dt> 
<dd>enable zerocopy for send and recv calls if the MSG_ZEROCOPY is supported.</dd>
</dl> <dl> 
<dt><b>Socket abusing stressor</b></dt> 

</dl> <dl> 
<dt><b>--sockabuse N</b></dt> 
<dd>start N workers that abuse a socket file descriptor with various file based systems that don't normally act on sockets. The kernel should handle these illegal and unexpected calls gracefully.</dd> 
<dt><b>--sockabuse-ops N</b></dt> 
<dd>stop after N iterations of the socket abusing stressor loop.</dd> 
<dt><b>--sockabuse-port P</b></dt> 
<dd>start at socket port P. For N sockabuse worker processes, ports P to P + (N − 1) are used (wrapped to keep in range of 1024 to 65535). The default port is port 51200.</dd>
</dl> <dl> 
<dt><b>Socket diagnostic stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--sockdiag N</b></dt> 
<dd>start N workers that exercise the Linux sock_diag netlink socket diagnostics (Linux only). This currently requests diagnostics using UDIAG_SHOW_NAME, UDIAG_SHOW_VFS, UDIAG_SHOW_PEER, UDIAG_SHOW_ICONS, UDIAG_SHOW_RQLEN and UDIAG_SHOW_MEMINFO for the AF_UNIX family of socket connections.</dd> 
<dt><b>--sockdiag-ops N</b></dt> 
<dd>stop after receiving N sock_diag diagnostic messages.</dd>
</dl> <dl> 
<dt><b>Socket file descriptor stressor</b></dt> 

</dl> <dl> 
<dt><b>--sockfd N</b></dt> 
<dd>start N workers that pass file descriptors over a UNIX domain socket using the <a href="/docs/linux/man/3-cmsg/">CMSG</a>(3) ancillary data mechanism. For each worker, a pair of client/server processes are created, the server opens as many file descriptors on /dev/null as possible and passes these over the socket to a client that reads these from the CMSG data and immediately closes the files.</dd> 
<dt><b>--sockfd-ops N</b></dt> 
<dd>stop sockfd stress workers after N bogo operations.</dd> 
<dt><b>--sockfd-port P</b></dt> 
<dd>start at socket port P. For N sockfd worker processes, ports P to P + (N − 1) are used (wrapped to keep in range of 1024 to 65535). The default port is port 51456.</dd> 
<dt><b>--sockfd-reuse</b></dt> 
<dd>reuse the file descriptor by passing it back from the receiver to the sender and re-sending it again rather than opening /dev/null each time.</dd>
</dl> <dl> 
<dt><b>Opening network socket stressor</b></dt> 

</dl> <dl> 
<dt><b>--sockmany N</b></dt> 
<dd>start N workers that use a client process to attempt to open as many as 100000 TCP/IP socket connections to a server on port 10000.</dd> 
<dt><b>--sockmany-if NAME</b></dt> 
<dd>use network interface NAME. If the interface NAME does not exist, is not up or does not support the domain then the loopback (lo) interface is used as the default.</dd> 
<dt><b>--sockmany-max-size N</b></dt> 
<dd>specify the maximum data size in bytes, with the range 1 to 32768 and the default as 8.</dd> 
<dt><b>--sockmany-ops N</b></dt> 
<dd>stop after N connections.</dd> 
<dt><b>--sockmany-port P</b></dt> 
<dd>start at socket port P. For N sockmany worker processes, ports P to P + (N − 1) are used (wrapped to keep in range of 1024 to 65535). The default port is port 51712.</dd>
</dl> <dl> 
<dt><b>Socket I/O stressor</b></dt> 

</dl> <dl> 
<dt><b>--sockpair N</b></dt> 
<dd>start N workers that perform socket pair I/O read/writes. This involves a pair of client/server processes performing randomly sized socket I/O operations.</dd> 
<dt><b>--sockpair-max-size N</b></dt> 
<dd>specify the maximum data size in bytes, with the range 1 to 65535 and the default as 4096.</dd> 
<dt><b>--sockpair-ops N</b></dt> 
<dd>stop socket pair stress workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>Softlockup stressor</b></dt> 

</dl> <dl> 
<dt><b>--softlockup N</b></dt> 
<dd>start N workers that flip between with the &quot;real-time&quot; SCHED_FIO and SCHED_RR scheduling policies at the highest priority to force softlockups. This can only be run with CAP_SYS_NICE capability and for best results the number of stressors should be at least the number of online CPUs. When running, this is practically impossible to stop and it will force softlockup issues and may trigger watchdog timeout reboots.</dd> 
<dt><b>--softlockup-ops N</b></dt> 
<dd>stop softlockup stress workers after N bogo scheduler policy changes.</dd>
</dl> <dl> 
<dt><b>Sparse matrix stressor</b></dt> 

</dl> <dl> 
<dt><b>--sparsematrix N</b></dt> 
<dd>start N workers that exercise 3 different sparse matrix implementations based on hashing, Judy array (for 64 bit systems), 2-d circular linked-lists, memory mapped 2-d matrix (non-sparse), quick hashing (on preallocated nodes) and red-black tree. The sparse matrix is populated with values, random values potentially non-existing values are read, known existing values are read and known existing values are marked as zero. This default 500 × 500 sparse matrix is used and 5000 items are put into the sparse matrix making it 2% utilized.</dd> 
<dt><b>--sparsematrix-items N</b></dt> 
<dd>populate the sparse matrix with N items. If N is greater than the number of elements in the sparse matrix then N will be capped to create at 100% full sparse matrix.</dd> 
<dt><b>--sparsematrix-method [ all | hash | hashjudy | judy | list | mmap | qhash | rb ]</b></dt> 
<dd>specify the type of sparse matrix implementation to use. The `all' method uses all the methods and is the default.  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>exercise with all the sparsematrix stressor methods (see below):</td> </tr> <tr> <td>hash</td> <td>use a hash table and allocate nodes on the heap for each unique value at a (x, y) matrix position.</td> </tr> <tr> <td>hashjudy</td> <td>use a hash table for x coordinates and a Judy array for y coordinates for values at a (x, y) matrix position.</td> </tr> <tr> <td>judy</td> <td>use a Judy array with a unique 1-to-1 mapping of (x, y) matrix position into the array.</td> </tr> <tr> <td>list</td> <td>use a circular linked-list for sparse y positions each with circular linked-lists for sparse x positions for the (x, y) matrix coordinates.</td> </tr> <tr> <td>mmap</td> <td>use a non-sparse mmap the entire 2-d matrix space. Only (x, y) matrix positions that are referenced will get physically mapped. Note that large sparse matrices cannot be mmap'd due to lack of virtual address limitations, and too many referenced pages can trigger the out of memory killer on Linux.</td> </tr> <tr> <td>qhash</td> <td>use a hash table with pre-allocated nodes for each unique value. This is a quick hash table implementation, nodes are not allocated each time with calloc and are allocated from a pre-allocated pool leading to quicker hash table performance than the hash method.</td> </tr> <tr> <td>rb</td> <td>use a red-black balanced tree using one tree node for each unique value at a (x, y) matrix position.</td> </tr> <tr> <td>splay</td> <td>use a splay tree using one tree node for each unique value at a (x, y) matrix position.</td> </tr> </table> </dd> 
<dt><b>--sparsematrix-ops N</b></dt> 
<dd>stop after N sparsematrix test iterations.</dd> 
<dt><b>--sparsematrix-size N</b></dt> 
<dd>use a N × N sized sparse matrix</dd>
</dl> <dl> 
<dt><b>POSIX process spawn (posix_spawn) stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--spawn N</b></dt> 
<dd>start N workers continually spawn children using <a href="/docs/linux/man/3-posix_spawn/">posix_spawn</a>(3) that exec stress-ng and then exit almost immediately. Currently Linux only.</dd> 
<dt><b>--spawn-ops N</b></dt> 
<dd>stop spawn stress workers after N bogo spawns.</dd>
</dl> <dl> 
<dt><b>Speculative Rollback stressor</b></dt> 

</dl> <dl> 
<dt><b>--spec-rollback N</b></dt> 
<dd>start N workers that try to force branch misprediction and rollback flushes of a mispredicted pipeline. By default, data is fetched from a random value from an array of 256 64 bit integers as part of the misprediction logic.</dd> 
<dt><b>--spec-rollback-ops N</b></dt> 
<dd>stop after N × 1024 branch misprediction operations.</dd> 
<dt><b>--spec-rollback-size N</b></dt> 
<dd>set the random data array size to N elements. This is 256 by default, minimum 16 to maximum of 8388608. Optimal when N is a power of 2.</dd>
</dl> <dl> 
<dt><b>Spin on memory for process synchronization stressor</b></dt> 

</dl> <dl> 
<dt><b>--spinmem N</b></dt> 
<dd>start N workers that use a shared memory page to keep two processes synchronized using busy spin loops. One process is a writer that increments a value in memory slot 0 and spin waits for the data to appear in memory slot 1. The other process spin waits for the data to change in slot 0 and copies the changed value into memory slot 1. The stressor benchmarks the time for the transactions to occur between both processes. Note that the optimal number of stressors is half the number of online CPUs in a system. By default 32 bit write/reads are used.</dd> 
<dt><b>--spinmem-affinity</b></dt> 
<dd>move spinmem stressor processes to randomly selected CPUs every million spinmem transactions.</dd> 
<dt><b>--spinmem-method method</b></dt> 
<dd>select the size of the memory write/reads, the default is 32 bit. 128 bit and/or atomic read/writes may not be supported by some toolchains. The spinmem methods are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>8bit</td> <td>8 bit read/writes</td> </tr> <tr> <td>16bit</td> <td>16 bit read/writes</td> </tr> <tr> <td>32bit</td> <td>32 bit read/writes</td> </tr> <tr> <td>64bit</td> <td>64 bit read/writes</td> </tr> <tr> <td>128bit</td> <td>128 bit read/writes (may not be supported)</td> </tr> <tr> <td>8bitatomic</td> <td>8 bit atomic read/writes (may not be supported)</td> </tr> <tr> <td>16bitatomic</td> <td>16 bit atomic read/writes (may not be supported)</td> </tr> <tr> <td>32bitatomic</td> <td>32 bit atomic read/writes (may not be supported)</td> </tr> <tr> <td>64bitatomic</td> <td>64 bit atomic read/writes (may not be supported)</td> </tr> </table> </dd> 
<dt><b>--spinmem-ops N</b></dt> 
<dd>stop after N spinmem bogo operations. A bogo operation is 1000 transactions between the two spinmem processes.</dd> 
<dt><b>--spinmem-yield</b></dt> 
<dd>force scheduling yields after each spinmem read/write operation</dd>
</dl> <dl> 
<dt><b>Splice stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--splice N</b></dt> 
<dd>move data from /dev/zero to /dev/null through a pipe without any copying between kernel address space and user address space using <a href="/docs/linux/man/2-splice/">splice</a>(2). This is only available for Linux.</dd> 
<dt><b>--splice-bytes N</b></dt> 
<dd>transfer N bytes per splice call, the default is 64 K. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--splice-ops N</b></dt> 
<dd>stop after N bogo splice operations.</dd>
</dl> <dl> 
<dt><b>Stack stressor</b></dt> 

</dl> <dl> 
<dt><b>--stack N</b></dt> 
<dd>start N workers that rapidly cause and catch stack overflows by use of large recursive stack allocations. Much like the brk stressor, this can eat up pages rapidly and may trigger the kernel OOM killer on the process, however, the killed stressor is respawned again by a monitoring parent process.</dd> 
<dt><b>--stack-fill</b></dt> 
<dd>the default action is to touch the lowest page on each stack allocation. This option touches all the pages by filling the new stack allocation with zeros which forces physical pages to be allocated and hence is more aggressive.</dd> 
<dt><b>--stack-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) stack pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--stack-ops N</b></dt> 
<dd>stop stack stress workers after N bogo stack overflows.</dd> 
<dt><b>--stack-pageout</b></dt> 
<dd>force stack pages out to swap (available when <a href="/docs/linux/man/2-madvise/">madvise</a>(2) supports MADV_PAGEOUT).</dd> 
<dt><b>--stack-unmap</b></dt> 
<dd>unmap a single page in the middle of a large buffer allocated on the stack on each stack allocation. This forces the stack mapping into multiple separate allocation mappings.</dd>
</dl> <dl> 
<dt><b>Dirty page and stack exception stressor</b></dt> 

</dl> <dl> 
<dt><b>--stackmmap N</b></dt> 
<dd>start N workers that use a 2 MB stack that is memory mapped onto a temporary file. A recursive function works down the stack and flushes dirty stack pages back to the memory mapped file using <a href="/docs/linux/man/2-msync/">msync</a>(2) until the end of the stack is reached (stack overflow). This exercises dirty page and stack exception handling.</dd> 
<dt><b>--stackmmap-ops N</b></dt> 
<dd>stop workers after N stack overflows have occurred.</dd>
</dl> <dl> 
<dt><b>Statmount and listmount system call stressor</b></dt> 

</dl> <dl> 
<dt><b>--statmount N</b></dt> 
<dd>start N workers that find mounts on / via listmount and get mount information on the mount IDs using statmount. (Linux only).</dd> 
<dt><b>--statmount-ops N</b></dt> 
<dd>stop workers after iterating on mounts N times.</dd>
</dl> <dl> 
<dt><b>Libc string functions stressor</b></dt> 

</dl> <dl> 
<dt><b>--str N</b></dt> 
<dd>start N workers that exercise various libc string functions on random strings.</dd> 
<dt><b>--str-method strfunc</b></dt> 
<dd>select a specific libc string function to stress. Available string functions to stress are: all, index, rindex, strcasecmp, strcat, strchr, strcoll, strcmp, strcpy, strlen, strncasecmp, strncat, strncmp, strrchr and strxfrm. See <a href="/docs/linux/man/3-string/">string</a>(3) for more information on these string functions. The `all' method is the default and will exercise all the string methods.</dd> 
<dt><b>--str-ops N</b></dt> 
<dd>stop after N bogo string operations.</dd>
</dl> <dl> 
<dt><b>STREAM memory stressor</b></dt> 

</dl> <dl> 
<dt><b>--stream N</b></dt> 
<dd>start N workers exercising a memory bandwidth stressor very loosely based on the STREAM &quot;Sustainable Memory Bandwidth in High Performance Computers&quot; benchmarking tool by John D. McCalpin, Ph.D. This stressor allocates 3 buffers that are at the size of the CPU L3 cache and continually performs rounds of following computations on large arrays of double precision floating point numbers:  <table> <tr> <td><b>Operation</b></td> <td><b>Description</b></td> </tr> <tr> <td>copy</td> <td>c[i] = a[i]</td> </tr> <tr> <td>scale</td> <td>b[i] = scalar × c[i]</td> </tr> <tr> <td>add</td> <td>c[i] = a[i] + b[i]</td> </tr> <tr> <td>triad</td> <td>a[i] = b[i] + (c[i] × scalar)</td> </tr> </table> </dd>
</dl> <p>Since this is loosely based on a variant of the STREAM benchmark code, DO NOT submit results based on this as it is intended to in stress-ng just to stress memory and compute and NOT intended for STREAM accurate tuned or non-tuned benchmarking whatsoever. Use the official STREAM benchmarking tool if you desire accurate and standardised STREAM benchmarks.</p>
<p>The stressor calculates the memory read rate, memory write rate and floating point operations rate. These will differ from the maximum theoretical read/write/compute rates because of loop overheads and the use of volatile pointers to ensure the compiler does not optimize out stores.</p> <dl> 
<dt><b>--stream-discontiguous</b></dt> 
<dd>attempt to make mmap'd physical pages discontiguous by forcing pages to pages to be in `randomly' mixed physical page locations.</dd> 
<dt><b>--stream-index N</b></dt> 
<dd>specify the number of stream indices used to index into the data arrays a, b and c. This adds indirection into the data lookup by using randomly shuffled indexing into the three data arrays. Level 0 (no indexing) is the default, and 3 is where all 3 arrays are indexed via 3 different randomly shuffled indexes. The higher the index setting the more impact this has on L1, L2 and L3 caching and hence forces higher memory read/write latencies.</dd> 
<dt><b>--stream-l3-size N</b></dt> 
<dd>specify the CPU Level 3 cache size in bytes. One can specify the size in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g. If the L3 cache size is not provided, then stress-ng will attempt to determine the cache size, and failing this, will default the size to 4 MB.</dd> 
<dt><b>--stream-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) the stream buffers into memory to prevent them from being swapped out.</dd> 
<dt><b>--stream-madvise [ collapse | hugepage | nohugepage | normal ]</b></dt> 
<dd>specify the <a href="/docs/linux/man/2-madvise/">madvise</a>(2) options used on the memory mapped buffer used in the stream stressor. Non-linux systems will only have the `normal' madvise advice. The default is `normal'.</dd> 
<dt><b>--stream-ops N</b></dt> 
<dd>stop after N stream bogo operations, where a bogo operation is one round of copy, scale, add and triad operations.</dd> 
<dt><b>--stream-prefetch</b></dt> 
<dd>compilers such as gcc have optimization options to insert prefetching into memory fetch loops that may improve read performance. This option enables this optimization, however, it may lead to degraded performance if the compiler does not insert the prefetching in the correct places. Best to enable this for the default --stream-index 0 setting.</dd>
</dl> <dl> 
<dt><b>String to/from Numeric conversions stressor</b></dt> 

</dl> <dl> 
<dt><b>--strnum 1</b></dt> 
<dd>start N workers that exercise various libc string to/from numeric conversion functions. Every 1000 bogo iterations a new randomized set of signed and unsigned integers (int, long, long long) and floating point values (float, double, long double) are generated and conversions are performed on them to string values and from string values back to their original type.</dd> 
<dt><b>--strnum-ops N</b></dt> 
<dd>stop after N bogo string/numeric conversion operations.</dd> 
<dt><b>--strnum-method method</b></dt> 
<dd>select the preferred conversion function, these are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>select all the available conversion methods</td> </tr> <tr> <td>atoi</td> <td>convert a string to a signed integer using atoi()</td> </tr> <tr> <td>atol</td> <td>convert a string to a signed long integer using atol()</td> </tr> <tr> <td>atoll</td> <td>convert a string to a signed long long integer using atoll()</td> </tr> <tr> <td>strtoul</td> <td>convert a string to an unsigned long integer using strtoul()</td> </tr> <tr> <td>strtoull</td> <td>convert a string to an unsigned long long integer using stroull()</td> </tr> <tr> <td>sscanf-i</td> <td>convert a string to a signed integer using sscanf()</td> </tr> <tr> <td>sscanf-li</td> <td>convert a string to a signed long integer using sscanf()</td> </tr> <tr> <td>sscanf-lli</td> <td>convert a string to a signed long long integer using sscanf()</td> </tr> <tr> <td>sscanf-u</td> <td>convert a string to an unsigned integer using sscanf()</td> </tr> <tr> <td>sscanf-lu</td> <td>convert a string to an unsigned long integer using sscanf()</td> </tr> <tr> <td>sscanf-llu</td> <td>convert a string to an unsigned long long integer using sscanf()</td> </tr> <tr> <td>snprintf-i</td> <td>convert a signed integer to a string using snprintf()</td> </tr> <tr> <td>snprintf-li</td> <td>convert a signed long integer to a string using snprintf()</td> </tr> <tr> <td>snprintf-lli</td> <td>convert a signed long long integer to a string using snprintf()</td> </tr> <tr> <td>strtof</td> <td>convert a string to a float using strtof()</td> </tr> <tr> <td>strtod</td> <td>convert a string to a double using strtof()</td> </tr> <tr> <td>strtold</td> <td>convert a string to a long double using strtof()</td> </tr> <tr> <td>sscanf-f</td> <td>convert a string to a float using sscanf()</td> </tr> <tr> <td>sscanf-d</td> <td>convert a string to a double using sscanf()</td> </tr> <tr> <td>sscanf-ld</td> <td>convert a string to a long double using sscanf()</td> </tr> <tr> <td>strfromf</td> <td>convert a float to a string using strfromf()</td> </tr> <tr> <td>strfromd</td> <td>convert a double to a string using strfromd()</td> </tr> <tr> <td>strfroml</td> <td>convert a long double to a string using strfroml()</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>Swap partitions stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--swap N</b></dt> 
<dd>start N workers that add and remove small randomly sized swap partitions (Linux only). Note that if too many swap partitions are added then the stressors may exit with exit code 3 (not enough resources). Requires CAP_SYS_ADMIN to run. The swap stressor also generates bogus swap headers to exercise the kernel swap header checks and hence warnings appear in the kernel log.</dd> 
<dt><b>--swap-ops N</b></dt> 
<dd>stop the swap workers after N swapon/swapoff iterations.</dd> 
<dt><b>--swap-self</b></dt> 
<dd>attempt to swap out pages of the stressor.</dd>
</dl> <dl> 
<dt><b>Context switching between mutually tied processes stressor</b></dt> 

</dl> <dl> 
<dt><b>-s N, --switch N</b></dt> 
<dd>start N workers that force context switching between two mutually blocking/unblocking tied processes. By default message passing over a pipe is used, but different methods are available.</dd> 
<dt><b>--switch-freq F</b></dt> 
<dd>run the context switching at the frequency of F context switches per second. Note that the specified switch rate may not be achieved because of CPU speed and memory bandwidth limitations.</dd> 
<dt><b>--switch-method [ mq | pipe | sem-sysv ]</b></dt> 
<dd>select the preferred context switch block/run synchronization method, these are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>mq</td> <td>use posix message queue with a 1 item size. Messages are passed between a sender and receiver process.</td> </tr> <tr> <td>pipe</td> <td>single character messages are passed down a single character sized pipe between a sender and receiver process.</td> </tr> <tr> <td>sem-sysv</td> <td>a SYSV semaphore is used to block/run two processes.</td> </tr> </table> </dd> 
<dt><b>--switch-ops N</b></dt> 
<dd>stop context switching workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>Symlink stressor</b></dt> 

</dl> <dl> 
<dt><b>--symlink N</b></dt> 
<dd>start N workers creating and removing symbolic links.</dd> 
<dt><b>--symlink-ops N</b></dt> 
<dd>stop symlink stress workers after N bogo operations.</dd> 
<dt><b>--symlink-sync</b></dt> 
<dd>sync dirty data and metadata to disk.</dd>
</dl> <dl> 
<dt><b>Partial file syncing (sync_file_range) stressor</b></dt> 

</dl> <dl> 
<dt><b>--sync-file N</b></dt> 
<dd>start N workers that perform a range of data syncs across a file using <a href="/docs/linux/man/2-sync_file_range/">sync_file_range</a>(2). Three mixes of syncs are performed, from start to the end of the file, from end of the file to the start, and a random mix. A random selection of valid sync types are used, covering the SYNC_FILE_RANGE_WAIT_BEFORE, SYNC_FILE_RANGE_WRITE and SYNC_FILE_RANGE_WAIT_AFTER flag bits.</dd> 
<dt><b>--sync-file-bytes N</b></dt> 
<dd>specify the size of the file to be sync'd. One can specify the size as % of free space on the file system in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--sync-file-ops N</b></dt> 
<dd>stop sync-file workers after N bogo sync operations.</dd>
</dl> <dl> 
<dt><b>CPU synchronized loads stressor</b></dt> 

</dl> <dl> 
<dt><b>--syncload N</b></dt> 
<dd>start N workers that produce sporadic short lived loads synchronized across N stressor processes. By default repeated cycles of 125ms busy load followed by 62.5ms sleep occur across all the workers in step to create bursts of load to exercise C state transitions and CPU frequency scaling. The busy load and sleeps have ±10% jitter added to try exercising scheduling patterns.</dd> 
<dt><b>--syncload-msbusy M</b></dt> 
<dd>specify the busy load duration in milliseconds.</dd> 
<dt><b>--syncload-mssleep M</b></dt> 
<dd>specify the sleep duration in milliseconds.</dd> 
<dt><b>--syncload-ops N</b></dt> 
<dd>stop syncload workers after N load/sleep cycles.</dd>
</dl> <dl> 
<dt><b>System calls bad address and fault handling stressor</b></dt> 

</dl> <dl> 
<dt><b>--sysbadaddr N</b></dt> 
<dd>start N workers that pass bad addresses to system calls to exercise bad address and fault handling. The addresses used are null pointers, read only pages, write only pages, unmapped addresses, text only pages, unaligned addresses and top of memory addresses.</dd> 
<dt><b>--sysbadaddr-ops N</b></dt> 
<dd>stop the sysbadaddr stressors after N bogo system calls.</dd>
</dl> <dl> 
<dt><b>System calls stressor</b></dt> 

</dl> <dl> 
<dt><b>--syscall N</b></dt> 
<dd>start N workers that exercise a range of available system calls. System calls that fail due to lack of capabilities or errors are ignored. The stressor will try to maximize the rate of system calls being executed based the entire time taken to setup, run and cleanup after each system call.</dd> 
<dt><b>--syscall-method method</b></dt> 
<dd>select the choice of system calls to be executed based on the fastest test duration times. Note that this includes the time to setup, execute the system call and cleanup afterwards. The available methods are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>select all the available system calls</td> </tr> <tr> <td>fast10</td> <td>select the fastest 10% system call tests</td> </tr> <tr> <td>fast25</td> <td>select the fastest 25% system call tests</td> </tr> <tr> <td>fast50</td> <td>select the fastest 50% system call tests</td> </tr> <tr> <td>fast75</td> <td>select the fastest 75% system call tests</td> </tr> <tr> <td>fast90</td> <td>select the fastest 90% system call tests</td> </tr> <tr> <td>geomean1</td> <td>select tests that are less or equal to the geometric mean of all the test times</td> </tr> <tr> <td>geomean1</td> <td>select tests that are less or equal to 2 × the geometric mean of all the test times</td> </tr> <tr> <td>geomean1</td> <td>select tests that are less or equal to 3 × the geometric mean of all the test times</td> </tr> </table> </dd> 
<dt><b>--syscall-rank [ name | average | min | max ]</b></dt> 
<dd>select ranking of top fastest system calls, ranked by system call name, average duration, minimum duration or maximum duration.</dd> 
<dt><b>--syscall-ops N</b></dt> 
<dd>stop after N system calls</dd> 
<dt><b>--sycsall-top N</b></dt> 
<dd>report the fastest top N system calls. Setting N to zero will report all the system calls that could be exercised.</dd>
</dl> <dl> 
<dt><b>System information stressor</b></dt> 

</dl> <dl> 
<dt><b>--sysinfo N</b></dt> 
<dd>start N workers that continually read system and process specific information. This reads the process user and system times using the <a href="/docs/linux/man/2-times/">times</a>(2) system call. For Linux systems, it also reads overall system statistics using the <a href="/docs/linux/man/2-sysinfo/">sysinfo</a>(2) system call and also the file system statistics for all mounted file systems using <a href="/docs/linux/man/2-statfs/">statfs</a>(2).</dd> 
<dt><b>--sysinfo-ops N</b></dt> 
<dd>stop the sysinfo workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>System calls with invalid arguments stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--sysinval N</b></dt> 
<dd>start N workers that exercise system calls in random order with permutations of invalid arguments to force kernel error handling checks. The stress test auto-detects system calls that cause processes to crash or exit prematurely and will blocklist these after several repeated breakages. System call arguments that cause system calls to work successfully are also detected an blocklisted too. Linux only.</dd> 
<dt><b>--sysinval-ops N</b></dt> 
<dd>stop sysinval workers after N system call attempts.</dd>
</dl> <dl> 
<dt><b>/sys sysfs stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--sysfs N</b></dt> 
<dd>start N workers that recursively read files from /sys (Linux only). This may cause specific kernel drivers to emit messages into the kernel log.</dd> 
<dt><b>--sysfs-ops N</b></dt> 
<dd>stop sysfs reading after N bogo read operations. Note, since the number of entries may vary between kernels, this bogo ops metric is probably very misleading.</dd>
</dl> <dl> 
<dt><b>Tee stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--tee N</b></dt> 
<dd>move data from a writer process to a reader process through pipes and to /dev/null without any copying between kernel address space and user address space using <a href="/docs/linux/man/2-tee/">tee</a>(2). This is only available for Linux.</dd> 
<dt><b>--tee-ops N</b></dt> 
<dd>stop after N bogo tee operations.</dd>
</dl> <dl> 
<dt><b>Timer event stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>-T N, --timer N</b></dt> 
<dd>start N workers creating timer events at a default rate of 1 MHz (Linux only); this can create many thousands of timer clock interrupts. Each timer event is caught by a signal handler and counted as a bogo timer op.</dd> 
<dt><b>--timer-freq F</b></dt> 
<dd>run timers at F Hz; range from 1 to 1000000000 Hz (Linux only). By selecting an appropriate frequency stress-ng can generate hundreds of thousands of interrupts per second. Note: it is also worth using --timer-slack 0 for high frequencies to stop the kernel from coalescing timer events.</dd> 
<dt><b>--timer-ops N</b></dt> 
<dd>stop timer stress workers after N bogo timer events (Linux only).</dd> 
<dt><b>--timer-rand</b></dt> 
<dd>select a timer frequency based around the timer frequency ±12.5% random jitter. This tries to force more variability in the timer interval to make the scheduling less predictable.</dd>
</dl> <dl> 
<dt><b>Timerfd stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--timerfd N</b></dt> 
<dd>start N workers creating timerfd events at a default rate of 1 MHz (Linux only); this can create many thousands of timer clock events. Timer events are waited for on the timer file descriptor using <a href="/docs/linux/man/2-select/">select</a>(2) and then read and counted as a bogo timerfd op.</dd> 
<dt><b>--timerfs-fds N</b></dt> 
<dd>try to use a maximum of N timerfd file descriptors per stressor.</dd> 
<dt><b>--timerfd-freq F</b></dt> 
<dd>run timers at F Hz; range from 1 to 1000000000 Hz (Linux only). By selecting an appropriate frequency stress-ng can generate hundreds of thousands of interrupts per second.</dd> 
<dt><b>--timerfd-ops N</b></dt> 
<dd>stop timerfd stress workers after N bogo timerfd events (Linux only).</dd> 
<dt><b>--timerfd-rand</b></dt> 
<dd>select a timerfd frequency based around the timer frequency ±12.5% random jitter. This tries to force more variability in the timer interval to make the scheduling less predictable.</dd>
</dl> <dl> 
<dt><b>Timer Mix stressor</b></dt> 

</dl> <dl> 
<dt><b>--timermix N</b></dt> 
<dd>start N workers creating timer and itimer signals at a high rate, this can create many thousands of timer clock interrupts per second. Each signal that gets handled is counted as a bogo-operation. For timers, the following clocks types (where available) are used: CLOCK_REALTIME, CLOCK_MONOTONIC, CLOCK_PROCESS_CPUTIME_ID, CLOCK_THREAD_CPUTIME_ID, CLOCK_BOOTTIME and CLOCK_TAI. For itimers, the following interval timer types are used: ITIMER_REAL, ITIMER_VIRTUAL and ITIMER_PROF. Some systems may support none or a subset of these timer or itimer types. The frequency of the itimers is auto-adjusted to try and maximize the timer interrupt rate.</dd> 
<dt><b>--timermix-ops N</b></dt> 
<dd>stop after N signals from timers and itimers.</dd>
</dl> <dl> 
<dt><b>Time warp stressor</b></dt> 

</dl> <dl> 
<dt><b>--time-warp N</b></dt> 
<dd>start N workers that read the system time and where appropriate for monotonic clocks perform a check for reverse time warping. At the end of the run there are time wrap-around checks. This stressor exercises <a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2) on all available clocks, <a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a>(2), <a href="/docs/linux/man/2-time/">time</a>(2) and <a href="/docs/linux/man/2-getrusage/">getrusage</a>(2) to check for unexpected time behaviour. Note that only some clocks are reliably monotonic.</dd> 
<dt><b>--time-warp-ops N</b></dt> 
<dd>stop after N rounds of checking all the available clocks and time fetching system calls.</dd>
</dl> <dl> 
<dt><b>NUMA Translation lookaside buffer shootdowns stressor</b></dt> 

</dl> <dl> 
<dt><b>--tlb-numa N</b></dt> 
<dd>start N workers that force Translation Lookaside Buffer (TLB) shootdowns with pages being bound to randomly selected NUMA nodes and stressor pthreads being moved to randomly selected CPUs. On x86 systems, the largest number of TLB entries in L1 or L2 caches is used to determine the number of pages being mmap'd in total by all the stressor instances. Other systems use a default of 512 entries. Note that this stressor can be used on non-NUMA systems.</dd> 
<dt><b>--tlb-numa-entries N</b></dt> 
<dd>specify the number of TLB entries to override the default.</dd> 
<dt><b>--tlb-numa-nombind</b></dt> 
<dd>disable NUMA memory policy changes that move pages to NUMA nodes using <a href="/docs/linux/man/2-mbind/">mbind</a>(2).</dd> 
<dt><b>--tlb-numa-nopageout</b></dt> 
<dd>disable randomized page-outs of mmap'd pages. This reduces the number of TLB shootdowns.</dd> 
<dt><b>--tlb-ops N</b></dt> 
<dd>stop after N tlb pthread loop operations. This may not necessary relate to any real TLB throughput metric. For reliable metrics, use the --metrics option.</dd>
</dl> <dl> 
<dt><b>Translation lookaside buffer shootdowns stressor</b></dt> 

</dl> <dl> 
<dt><b>--tlb-shootdown N</b></dt> 
<dd>start N workers that force Translation Lookaside Buffer (TLB) shootdowns. This is achieved by creating up to 16 child processes that all share a region of memory and these processes are shared amongst the available CPUs. The processes adjust the page mapping settings causing TLBs to be force flushed on the other processors, causing the TLB shootdowns.</dd> 
<dt><b>--tlb-shootdown-ops N</b></dt> 
<dd>stop after N bogo TLB shootdown operations are completed.</dd>
</dl> <dl> 
<dt><b>Tmpfs stressor</b></dt> 

</dl> <dl> 
<dt><b>--tmpfs N</b></dt> 
<dd>start N workers that create a temporary file on an available tmpfs file system and perform various file based mmap operations upon it.</dd> 
<dt><b>--tmpfs-mmap-async</b></dt> 
<dd>enable file based memory mapping and use asynchronous msync'ing on each page, see --tmpfs-mmap-file.</dd> 
<dt><b>--tmpfs-mmap-file</b></dt> 
<dd>enable tmpfs file based memory mapping and by default use synchronous msync'ing on each page.</dd> 
<dt><b>--tmpfs-ops N</b></dt> 
<dd>stop tmpfs stressors after N bogo mmap operations.</dd>
</dl> <dl> 
<dt><b>Touching files stressor</b></dt> 

</dl> <dl> 
<dt><b>--touch N</b></dt> 
<dd>touch files by using <a href="/docs/linux/man/2-open/">open</a>(2) or <a href="/docs/linux/man/2-creat/">creat</a>(2) and then closing and unlinking them. The filename contains the bogo-op number and is incremented on each touch operation, hence this fills the dentry cache. Note that the user time and system time may be very low as most of the run time is waiting for file I/O and this produces very large bogo-op rates for the very low CPU time used.</dd> 
<dt><b>--touch-method [ random | open | creat ]</b></dt> 
<dd>select the method the file is created, either randomly using <a href="/docs/linux/man/2-open/">open</a>(2) or create(2), just using <a href="/docs/linux/man/2-open/">open</a>(2) with the O_CREAT open flag, or with <a href="/docs/linux/man/2-creat/">creat</a>(2).</dd> 
<dt><b>--touch-ops N</b></dt> 
<dd>stop the touch workers after N file touches.</dd> 
<dt><b>--touch-opts [ all | direct | dsync | excl | noatime | sync ]</b></dt> 
<dd>specify various file open options as a comma separated list. Options are as follows:  <table> <tr> <td><b>Option</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>use all the open options, namely direct, dsync, excl, noatime and sync</td> </tr> <tr> <td>direct</td> <td>try to minimize cache effects of the I/O to and from this file, using the O_DIRECT open flag.</td> </tr> <tr> <td>dsync</td> <td>ensure output has been transferred to underlying hardware and file metadata has been updated using the O_DSYNC open flag.</td> </tr> <tr> <td>excl</td> <td>fail if file already exists (it should not).</td> </tr> <tr> <td>noatime</td> <td>do not update the file last access time if the file is read.</td> </tr> <tr> <td>sync</td> <td>ensure output has been transferred to underlying hardware using the O_SYNC open flag.</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>Tree data structures stressor</b></dt> 

</dl> <dl> 
<dt><b>--tree N</b></dt> 
<dd>start N workers that exercise tree data structures. The default is to add, find and remove 250000 32 bit integers into AVL (avl), binary, btree, red-black (rb), splay (splay) and treap trees. The intention of this stressor is to exercise memory and cache with the various tree operations.</dd> 
<dt><b>--tree-method [ all | avl | binary | btree | rb | splay | treap ]</b></dt> 
<dd>specify the tree to be used. By default, all the trees are used (the `all' option).</dd> 
<dt><b>--tree-ops N</b></dt> 
<dd>stop tree stressors after N bogo ops. A bogo op covers the addition, finding and removing all the items into the tree(s).</dd> 
<dt><b>--tree-size N</b></dt> 
<dd>specify the size of the tree, where N is the number of 64 bit integers to be added into the tree.</dd>
</dl> <dl> 
<dt><b>Trigonometric functions stressor</b></dt> 

</dl> <dl> 
<dt><b>--trig N</b></dt> 
<dd>start N workers that exercise sin, cos, sincos (where available) and tan libm trigonometric functions using float, double and long double floating point variants. Each function is exercised 10000 times per bogo-operation.</dd> 
<dt><b>--trig-method function</b></dt> 
<dd>specify a trigonometric stress function. By default, all the functions are exercised sequentially, however one can specify just one function to be used if required. Available options are as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate through all of the following trigonometric functions</td> </tr> <tr> <td>cos</td> <td>cosine (double precision)</td> </tr> <tr> <td>cosf</td> <td>cosine (float precision)</td> </tr> <tr> <td>cosl</td> <td>cosine (long double precision)</td> </tr> <tr> <td>sin</td> <td>sine (double precision)</td> </tr> <tr> <td>sinf</td> <td>sine (float precision)</td> </tr> <tr> <td>sinl</td> <td>sine (long double precision)</td> </tr> <tr> <td>sincos</td> <td>sine and cosine (double precision)</td> </tr> <tr> <td>sincosf</td> <td>sine and cosine (float precision)</td> </tr> <tr> <td>sincosl</td> <td>sine and cosine (long double precision)</td> </tr> <tr> <td>tan</td> <td>tangent (double precision)</td> </tr> <tr> <td>tanf</td> <td>tangent (float precision)</td> </tr> <tr> <td>tanl </td> <td>tangent (long double precision)</td> </tr> </table> </dd> 
<dt><b>--trig-ops N</b></dt> 
<dd>stop after N bogo-operations.</dd>
</dl> <dl> 
<dt><b>Time stamp counter (TSC) stressor</b></dt> 

</dl> <dl> 
<dt><b>--tsc N</b></dt> 
<dd>start N workers that read the Time Stamp Counter (TSC) 256 times per loop iteration (bogo operation). This exercises the tsc instruction for x86, the mftb instruction for ppc64, the rdcycle instruction for RISC-V, the tick instruction on SPARC and the rdtime.d instruction for Loong64.</dd> 
<dt><b>--tsc-lfence</b></dt> 
<dd>add lfence after each tsc read to force serialization (x86 only).</dd> 
<dt><b>--tsc-ops N</b></dt> 
<dd>stop the tsc workers after N bogo operations are completed.</dd> 
<dt><b>--tsc-rdtscp</b></dt> 
<dd>use the rdtscp instruction instead of rdtsc (x86 only). This also disables the --tsc-lfence option.</dd>
</dl> <dl> 
<dt><b>Binary tree search stressor</b></dt> 

</dl> <dl> 
<dt><b>--tsearch N</b></dt> 
<dd>start N workers that insert, search and delete 32 bit integers on a binary tree using <a href="/docs/linux/man/3-tsearch/">tsearch</a>(3), <a href="/docs/linux/man/3-tfind/">tfind</a>(3) and <a href="/docs/linux/man/3-tdelete/">tdelete</a>(3). By default, there are 65536 randomized integers used in the tree. This is a useful method to exercise random access of memory and processor cache.</dd> 
<dt><b>--tsearch-ops N</b></dt> 
<dd>stop the tsearch workers after N bogo tree operations are completed.</dd> 
<dt><b>--tsearch-size N</b></dt> 
<dd>specify the size (number of 32 bit integers) in the array to tsearch. Size can be from 1 K to 4 M.</dd>
</dl> <dl> 
<dt><b>Network tunnel stressor</b></dt> 

</dl> <dl> 
<dt><b>--tun N</b></dt> 
<dd>start N workers that create a network tunnel device and sends and receives packets over the tunnel using UDP and then destroys it. A new random 192.168.*.* IPv4 address is used each time a tunnel is created.</dd> 
<dt><b>--tun-ops N</b></dt> 
<dd>stop after N iterations of creating/sending/receiving/destroying a tunnel.</dd> 
<dt><b>--tun-port P</b></dt> 
<dd>start at port P. For N tun worker processes, ports P to P + (N + 16) − 1 are used (wrapped to keep in range of 1024 to 65535). The default port is port 51968.</dd> 
<dt><b>--tun-tap</b></dt> 
<dd>use network tap device using level 2 frames (bridging) rather than a tun device for level 3 raw packets (tunnelling).</dd>
</dl> <dl> 
<dt><b>UDP network stressor</b></dt> 

</dl> <dl> 
<dt><b>--udp N</b></dt> 
<dd>start N workers that transmit data using UDP. This involves a pair of client/server processes performing rapid connects, sends, receives and disconnects on the local host. Data is transmitted in increasing size from at least 16 bytes to the maximux data size (default of 1024 bytes) in increasing steps of 16 .</dd> 
<dt><b>--udp-domain D</b></dt> 
<dd>specify the domain to use, the default is ipv4. Currently ipv4 and ipv6 are supported.</dd> 
<dt><b>--udp-gro</b></dt> 
<dd>enable UDP-GRO (Generic Receive Offload) if supported.</dd> 
<dt><b>--udp-if NAME</b></dt> 
<dd>use network interface NAME. If the interface NAME does not exist, is not up or does not support the domain then the loopback (lo) interface is used as the default.</dd> 
<dt><b>--udp-lite</b></dt> 
<dd>use the UDP-Lite (RFC 3828) protocol (only for ipv4 and ipv6 domains). Note that UDP-Lite was removed from Linux 7.1 and this option will fail.</dd> 
<dt><b>--udp-max-size N</b></dt> 
<dd>specify the maximum data size in bytes, range 16 to 65507.</dd> 
<dt><b>--udp-ops N</b></dt> 
<dd>stop udp stress workers after N bogo operations.</dd> 
<dt><b>--udp-port P</b></dt> 
<dd>start at port P. For N udp worker processes, ports P to P + (N − 1) are used (wrapped to keep in range of 1024 to 65535). The default port is port 52224.</dd>
</dl> <dl> 
<dt><b>UDP flooding stressor</b></dt> 

</dl> <dl> 
<dt><b>--udp-flood N</b></dt> 
<dd>start N workers that attempt to flood the host with UDP packets to randomly selected ports. The IP address of the packets are currently not spoofed. This is only available on systems that support AF_PACKET.</dd> 
<dt><b>--udp-flood-domain D</b></dt> 
<dd>specify the domain to use, the default is ipv4. Currently ipv4 and ipv6 are supported.</dd> 
<dt><b>--udp-flood-if NAME</b></dt> 
<dd>use network interface NAME. If the interface NAME does not exist, is not up or does not support the domain then the loopback (lo) interface is used as the default.</dd> 
<dt><b>--udp-flood-max-size N</b></dt> 
<dd>specify the maximum data size in bytes, range 1 to 65507.</dd> 
<dt><b>--udp-flood-ops N</b></dt> 
<dd>stop udp-flood stress workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>File umask stressor</b></dt> 

</dl> <dl> 
<dt><b>--umask N</b></dt> 
<dd>start N workers that exercise setting umask and creating/fstat'ing/closing/unlinking a file and checking if the file mode is set correctly. This exercises umask mask values from octal 0000 to 0777 inclusive.</dd> 
<dt><b>--umask-ops N</b></dt> 
<dd>stop after N rounds of exercising umask values 0000 to 0777.</dd>
</dl> <dl> 
<dt><b>Umount stressor</b></dt> 

</dl> <dl> 
<dt><b>--umount N</b></dt> 
<dd>start N workers that exercise mounting and racy unmounting of small tmpfs and ramfs file systems. Three child processes are invoked, one to mount, another to force umount and a third to exercise /proc/mounts. Small random delays are used between mount and umount calls to try to trigger race conditions on the umount calls.</dd> 
<dt><b>--umount-ops N</b></dt> 
<dd>stop umount workers after N successful bogo mount/umount operations.</dd>
</dl> <dl> 
<dt><b>Unlink stressor</b></dt> 

</dl> <dl> 
<dt><b>--unlink N</b></dt> 
<dd>start N workers that each run 4 processes per worker that create, open, unlink and close 1024 files in randomized order to exercise unlinking (removal) of files. This attempts to create races on file creation, linking and unlinking.</dd> 
<dt><b>--unlink-ops N</b></dt> 
<dd>stop after N bogo rounds of unlink operations on 1024 files by the controlling worker.</dd>
</dl> <dl> 
<dt><b>Unshare stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--unshare N</b></dt> 
<dd>start N workers that each fork off 32 child processes, each of which exercises the <a href="/docs/linux/man/2-unshare/">unshare</a>(2) system call by disassociating parts of the process execution context. (Linux only).</dd> 
<dt><b>--unshare-ops N</b></dt> 
<dd>stop after N bogo unshare operations.</dd>
</dl> <dl> 
<dt><b>Uprobe stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--uprobe N</b></dt> 
<dd>start N workers that trace the entry to libc function <a href="/docs/linux/man/2-getpid/">getpid</a>(2) using the Linux uprobe kernel tracing mechanism. This requires CAP_SYS_ADMIN capabilities and a modern Linux uprobe capable kernel.</dd> 
<dt><b>--uprobe-ops N</b></dt> 
<dd>stop uprobe tracing after N trace events of the function that is being traced.</dd>
</dl> <dl> 
<dt><b>/dev/urandom stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>-u N, --urandom N</b></dt> 
<dd>start N workers reading /dev/urandom (Linux only). This will load the kernel random number source.</dd> 
<dt><b>--urandom-ops N</b></dt> 
<dd>stop urandom stress workers after N urandom bogo read operations (Linux only).</dd>
</dl> <dl> 
<dt><b>Page faults stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--userfaultfd N</b></dt> 
<dd>start N workers that generate write page faults on a small anonymously mapped memory region and handle these faults using the user space fault handling via the <a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a>(2) mechanism. This will generate a large quantity of major page faults and also context switches during the handling of the page faults. (Linux only).</dd> 
<dt><b>--userfaultfd-bytes N</b></dt> 
<dd>mmap N bytes per userfaultfd worker to page fault on, the default is 16 MB. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--userfaultfd-ops N</b></dt> 
<dd>stop userfaultfd stress workers after N page faults.</dd>
</dl> <dl> 
<dt><b>SIGSYS stressor</b></dt> 

</dl> <dl> 
<dt><b>--usersyscall N</b></dt> 
<dd>start N workers that exercise the Linux prctl userspace system call mechanism. A userspace system call is handled by a SIGSYS signal handler and exercised with the system call disabled (ENOSYS) and enabled (via SIGSYS) using prctl PR_SET_SYSCALL_USER_DISPATCH.</dd> 
<dt><b>--usersyscall-ops N</b></dt> 
<dd>stop after N successful userspace syscalls via a SIGSYS signal handler.</dd>
</dl> <dl> 
<dt><b>File timestamp stressor</b></dt> 

</dl> <dl> 
<dt><b>--utime N</b></dt> 
<dd>start N workers updating file timestamps. This is mainly CPU bound when the default is used as the system flushes metadata changes only periodically.</dd> 
<dt><b>--utime-fsync</b></dt> 
<dd>force metadata changes on each file timestamp update to be flushed to disk. This forces the test to become I/O bound and will result in many dirty metadata writes.</dd> 
<dt><b>--utime-ops N</b></dt> 
<dd>stop utime stress workers after N utime bogo operations.</dd>
</dl> <dl> 
<dt><b>Varying load stressor</b></dt> 

</dl> <dl> 
<dt><b>--varyload N</b></dt> 
<dd>start N workers that vary the system load using 1 to N runnable varyload stressor instances. Depending on the --varyload-type the number of varyload instances running at any moment of time is changed to scale up or scale down the running load. Varyload instances are temporarily stopped and started by a controlling instance sending SIGSTOP and SIGCONT signals to these processes.</dd> 
<dt><b>--varyload-ops N</b></dt> 
<dd>stop ater N varyload 1ms bogo cycles</dd> 
<dt><b>--varyload-ms M</b></dt> 
<dd>vary the load every M milliseconds (from 1 to 3600000 milliseconds). The load is changed based on the --varyload-type option.</dd> 
<dt><b>--varyload-sched P</b></dt> 
<dd>select the scheduler policy, may be one of batch, deadline, ext, fifo, idle, rr or other.</dd> 
<dt><b>--varyload-method M</b></dt> 
<dd>select CPU loading method. The available methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>randomly select any one of all the following methods:</td> </tr> <tr> <td>fma</td> <td>perform multiply-add operations, on modern processors these may be compiled into fused-multiply-add instructions.</td> </tr> <tr> <td>getpid</td> <td>get the stressor's PID via <a href="/docs/linux/man/2-getpid/">getpid</a>(2).</td> </tr> <tr> <td>inc64</td> <td>increment a 64 bit integer.</td> </tr> <tr> <td>memmove</td> <td>copy (move) a 1 MB buffer using <a href="/docs/linux/man/3-memmove/">memmove</a>(3).</td> </tr> <tr> <td>memread</td> <td>read from a 1 MB buffer using fast memory reads.</td> </tr> <tr> <td>memset</td> <td>write to a 1 MB buffer using <a href="/docs/linux/man/3-memset/">memset</a>(3).</td> </tr> <tr> <td>mcw64</td> <td>compute 64 bit random numbers using a mwc random generator.</td> </tr> <tr> <td>nop</td> <td>waste cycles using no-op instructions.</td> </tr> <tr> <td>pause</td> <td>stop execution using CPU pause/yield or memory barrier instructions where available.</td> </tr> <tr> <td>procname</td> <td>where possible, change the stressor process name.</td> </tr> <tr> <td>random</td> <td>a random mix of all the workload methods, changing the workload method on every spin-loop.</td> </tr> <tr> <td>strnum</td> <td>a mix of string to/from numeric conversions, can make x86 systems hot.</td> </tr> <tr> <td>sqrt</td> <td>perform double precision floating point <a href="/docs/linux/man/3-sqrt/">sqrt</a>(3) and <a href="/docs/linux/man/3-hypot/">hypot</a>(3) math operations.</td> </tr> <tr> <td>time</td> <td>get the current time via <a href="/docs/linux/man/2-time/">time</a>(2).</td> </tr> <tr> <td>vecfp</td> <td>perform multiplication and addition on a vector of 64 double precision floating point values.</td> </tr> <tr> <td>vecint</td> <td>perform multiplication and addition on a vector of 256 unsigned 8 bit integers.</td> </tr> </table> </dd> 
<dt><b>--varyload-type T</b></dt> 
<dd>select the varying load type. The available types are described as follows:  <table> <tr> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>cycle through all the varyload types, running each type for 20 seconds at a time.</td> </tr> <tr> <td>brown</td> <td>repeatedly vary the load using brown noise, using random increment/decrement in load.</td> </tr> <tr> <td>triangle</td> <td>repeatedly vary the load from 1 up to N and then down to 1 in increments of 1.</td> </tr> <tr> <td>saw-inc</td> <td>repeatedly vary the load from 1 to N in increments of 1 and then directly back down to 1.</td> </tr> <tr> <td>saw-dec</td> <td>repeatedly vary the load from N down to 1 in decrements of 1 and then directly back up to N.</td> </tr> <tr> <td>pulse</td> <td>repeatedly vary the load directly from 1 to N and then directly back down to 1.</td> </tr> <tr> <td>random</td> <td>randomly select load in range 1..N.</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>Virtual dynamic shared object stressor</b></dt> 

</dl> <dl> 
<dt><b>--vdso N</b></dt> 
<dd>start N workers that repeatedly call each of the system call functions in the vDSO (virtual dynamic shared object). The vDSO is a shared library that the kernel maps into the address space of all user-space applications to allow fast access to kernel data to some system calls without the need of performing an expensive system call.</dd> 
<dt><b>--vdso-func F</b></dt> 
<dd>Instead of calling all the vDSO functions, just call the vDSO function F. The functions depend on the kernel being used, but are typically <a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2), <a href="/docs/linux/man/2-getcpu/">getcpu</a>(2), <a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a>(2) and <a href="/docs/linux/man/2-time/">time</a>(2).</dd> 
<dt><b>--vdso-ops N</b></dt> 
<dd>stop after N vDSO functions calls.</dd>
</dl> <dl> 
<dt><b>Vector integer comparison operations stressor</b></dt> 

</dl> <dl> 
<dt><b>--veccmp N</b></dt> 
<dd>start N workers that perform various unsigned integer math comparison operations on various 128 bit vectors. A mix of integer vector comparison operations are performed on the following vectors: 16 × 8 bits, 8 × 16 bits, 4 × 32 bits, 2 × 64 bits, and if supported 1 × 128 bits. The metrics produced by this mix depend on the processor architecture and the vector math optimisations produced by the compiler.</dd> 
<dt><b>--veccmp-ops N</b></dt> 
<dd>stop after N bogo vector integer comparison operations.</dd>
</dl> <dl> 
<dt><b>Vector floating point operations stressor</b></dt> 

</dl> <dl> 
<dt><b>--vecfp N</b></dt> 
<dd>start N workers that exericise floating point (single and double precision) addition, multiplication, division and negation on vectors of 128, 64, 32, 16 and 8 floating point values. The -v option will show the approximate throughput in millions of floating pointer operations per second for each operation. For x86, the gcc/clang target clones attribute has been used to produce vector optimizations for a range of mmx, sse, avx and processor features.</dd> 
<dt><b>--vecfp-method method</b></dt> 
<dd>specify a vecfp stress method. By default, all the stress methods are exercised sequentially, however one can specify just one method to be used if required.  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate through all of the following vector methods</td> </tr> <tr> <td>floatv128add</td> <td>addition of a vector of 128 single precision floating point values</td> </tr> <tr> <td>floatv64add</td> <td>addition of a vector of 64 single precision floating point values</td> </tr> <tr> <td>floatv32add</td> <td>addition of a vector of 32 single precision floating point values</td> </tr> <tr> <td>floatv16add </td> <td>addition of a vector of 16 single precision floating point values</td> </tr> <tr> <td>floatv8add</td> <td>addition of a vector of 8 single precision floating point values</td> </tr> <tr> <td>floatv128mul</td> <td>multiplication of a vector of 128 single precision floating point values</td> </tr> <tr> <td>floatv64mul</td> <td>multiplication of a vector of 64 single precision floating point values</td> </tr> <tr> <td>floatv32mul</td> <td>multiplication of a vector of 32 single precision floating point values</td> </tr> <tr> <td>floatv16mul</td> <td>multiplication of a vector of 16 single precision floating point values</td> </tr> <tr> <td>floatv8mul</td> <td>multiplication of a vector of 8 single precision floating point values</td> </tr> <tr> <td>floatv128div</td> <td>division of a vector of 128 single precision floating point values</td> </tr> <tr> <td>floatv64div</td> <td>division of a vector of 64 single precision floating point values</td> </tr> <tr> <td>floatv32div</td> <td>division of a vector of 32 single precision floating point values</td> </tr> <tr> <td>floatv16div</td> <td>division of a vector of 16 single precision floating point values</td> </tr> <tr> <td>floatv8div</td> <td>division of a vector of 8 single precision floating point values</td> </tr> <tr> <td>doublev128add</td> <td>addition of a vector of 128 double precision floating point values</td> </tr> <tr> <td>doublev64add</td> <td>addition of a vector of 64 double precision floating point values</td> </tr> <tr> <td>doublev32add</td> <td>addition of a vector of 32 double precision floating point values</td> </tr> <tr> <td>doublev16add</td> <td>addition of a vector of 16 double precision floating point values</td> </tr> <tr> <td>doublev8add</td> <td>addition of a vector of 8 double precision floating point values</td> </tr> <tr> <td>doublev128mul</td> <td>multiplication of a vector of 128 double precision floating point values</td> </tr> <tr> <td>doublev64mul</td> <td>multiplication of a vector of 64 double precision floating point values</td> </tr> <tr> <td>doublev32mul</td> <td>multiplication of a vector of 32 double precision floating point values</td> </tr> <tr> <td>doublev16mul</td> <td>multiplication of a vector of 16 double precision floating point values</td> </tr> <tr> <td>doublev8mul</td> <td>multiplication of a vector of 8 double precision floating point values</td> </tr> <tr> <td>doublev128div</td> <td>division of a vector of 128 double precision floating point values</td> </tr> <tr> <td>doublev64div</td> <td>division of a vector of 64 double precision floating point values</td> </tr> <tr> <td>doublev32div</td> <td>division of a vector of 32 double precision floating point values</td> </tr> <tr> <td>doublev16div</td> <td>division of a vector of 16 double precision floating point values</td> </tr> <tr> <td>doublev8div</td> <td>division of a vector of 8 double precision floating point values</td> </tr> <tr> <td>doublev128neg</td> <td>negation of a vector of 128 double precision floating point values</td> </tr> <tr> <td>doublev64neg</td> <td>negation of a vector of 64 double precision floating point values</td> </tr> <tr> <td>doublev32neg</td> <td>negation of a vector of 32 double precision floating point values</td> </tr> <tr> <td>doublev16neg</td> <td>negation of a vector of 16 double precision floating point values</td> </tr> <tr> <td>doublev8neg</td> <td>negation of a vector of 8 double precision floating point values</td> </tr> </table> </dd> 
<dt><b>--vecfp-ops N</b></dt> 
<dd>stop after N vector floating point bogo-operations. Each bogo-op is equivalent to 65536 loops of 2 vector operations. For example, one bogo-op on a 16 wide vector is equivalent to 65536 × 2 × 16 floating point operations.</dd>
</dl> <dl> 
<dt><b>Vector math operations stressor</b></dt> 

</dl> <dl> 
<dt><b>--vecmath N</b></dt> 
<dd>start N workers that perform various unsigned integer math operations on various 128 bit vectors. A mix of vector math operations are performed on the following vectors: 16 × 8 bits, 8 × 16 bits, 4 × 32 bits, 2 × 64 bits and where supported 1 × 128 bits. The metrics produced by this mix depend on the processor architecture and the vector math optimisations produced by the compiler.</dd> 
<dt><b>--vecmath-ops N</b></dt> 
<dd>stop after N bogo vector integer math operations.</dd>
</dl> <dl> 
<dt><b>Shuffled vector math operations stressor</b></dt> 

</dl> <dl> 
<dt><b>--vecshuf N</b></dt> 
<dd>start N workers that shuffle data on various 64 byte vectors comprised of 8, 16, 32, 64 and 128 bit unsigned integers. The integers are shuffled around the vector with 4 shuffle operations per loop, 65536 loops make up one bogo-op of shuffling. The data shuffling rates and shuffle operation rates are logged when using the -v option. This stressor exercises vector load, shuffle/permute, packing/unpacking and store operations.</dd> 
<dt><b>--vecshuf-method method</b></dt> 
<dd>specify a vector shuffling stress method. By default, all the stress methods are exercised sequentially, however one can specify just one method to be used if required.  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate through all of the following vector methods</td> </tr> <tr> <td>u8x64</td> <td>shuffle a vector of 64 unsigned 8 bit integers</td> </tr> <tr> <td>u16x32</td> <td>shuffle a vector of 32 unsigned 16 bit integers</td> </tr> <tr> <td>u32x16</td> <td>shuffle a vector of 16 unsigned 32 bit integers</td> </tr> <tr> <td>u64x8</td> <td>shuffle a vector of 8 unsigned 64 bit integers</td> </tr> <tr> <td>u128x4</td> <td>shuffle a vector of 4 unsigned 128 bit integers (when supported)</td> </tr> </table> </dd> 
<dt><b>--vecshuf-ops N</b></dt> 
<dd>stop after N bogo vector shuffle ops. One bogo-op is equivalent of 4 × 65536 vector shuffle operations on 64 bytes of vector data.</dd>
</dl> <dl> 
<dt><b>Wide vector math operations stressor</b></dt> 

</dl> <dl> 
<dt><b>--vecwide N</b></dt> 
<dd>start N workers that perform various 8 bit math operations on vectors of 4, 8, 16, 32, 64, 128, 256, 512, 1024 and 2048 bytes. With the -v option the relative compute performance vs the expected compute performance based on total run time is shown for the first vecwide worker. The vecwide stressor exercises various processor vector instruction mixes and how well the compiler can map the vector operations to the target instruction set.</dd> 
<dt><b>--vecwide-ops N</b></dt> 
<dd>stop after N bogo vector operations (2048 iterations of a mix of vector instruction operations).</dd>
</dl> <dl> 
<dt><b>File based authenticity protection (verity) stressor</b></dt> 

</dl> <dl> 
<dt><b>--verity N</b></dt> 
<dd>start N workers that exercise read-only file based authenticity protection using the verity ioctls FS_IOC_ENABLE_VERITY and FS_IOC_MEASURE_VERITY. This requires file systems with verity support (currently ext4 and f2fs on Linux) with the verity feature enabled. The test attempts to creates a small file with multiple small extents and enables verity on the file and verifies it. It also checks to see if the file has verity enabled with the FS_VERITY_FL bit set on the file flags.</dd> 
<dt><b>--verity-ops N</b></dt> 
<dd>stop the verity workers after N file create, enable verity, check verity and unlink cycles.</dd>
</dl> <dl> 
<dt><b>vfork stressor</b></dt> 

</dl> <dl> 
<dt><b>--vfork N</b></dt> 
<dd>start N workers continually vforking children that immediately exit.</dd> 
<dt><b>--vfork-max P</b></dt> 
<dd>create P processes and then wait for them to exit per iteration. The default is just 1; higher values will create many temporary zombie processes that are waiting to be reaped. One can potentially fill up the process table using high values for --vfork-max and --vfork.</dd> 
<dt><b>--vfork-ops N</b></dt> 
<dd>stop vfork stress workers after N bogo operations.</dd>
</dl> <dl> 
<dt><b>vfork processes as much as possible stressor</b></dt> 

</dl> <dl> 
<dt><b>--vforkmany N</b></dt> 
<dd>start N workers that spawn off a chain of vfork children until the process table fills up and/or vfork fails. vfork can rapidly create child processes and the parent process has to wait until the child dies, so this stressor rapidly fills up the process table.</dd> 
<dt><b>--vforkmany-ops N</b></dt> 
<dd>stop vforkmany stressors after N vforks have been made.</dd> 
<dt><b>--vforkmany-vm</b></dt> 
<dd>enable detrimental performance virtual memory advice using <a href="/docs/linux/man/2-madvise/">madvise</a>(2) on all pages of the vforked process. Where possible this will try to set every page in the new process with using <a href="/docs/linux/man/2-madvise/">madvise</a>(2) MADV_MERGEABLE, MADV_WILLNEED, MADV_HUGEPAGE and MADV_RANDOM flags. Linux only.</dd> 
<dt><b>--vforkmany-vm-bytes N</b></dt> 
<dd>mmap N bytes per vm worker for more memory pressure, the default is 64 MB. This also enables the --vforkmany-vm option. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd>
</dl> <dl> 
<dt><b>Memory allocate and write stressor</b></dt> 

</dl> <dl> 
<dt><b>-m N, --vm N</b></dt> 
<dd>start N workers continuously calling <a href="/docs/linux/man/2-mmap/">mmap</a>(2)/munmap(2) and writing to the allocated memory. Note that this can cause systems to trip the kernel OOM killer on Linux systems if not enough physical memory and swap is not available.</dd> 
<dt><b>--vm-bytes N</b></dt> 
<dd>mmap N bytes in total, this is shared by each vm worker, the default is 256 MB. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--vm-discontiguous</b></dt> 
<dd>attempt to make mmap'd physical pages discontiguous by forcing pages to pages to be in `randomly' mixed physical page locations.</dd> 
<dt><b>--vm-flush</b></dt> 
<dd>cache flush mapped memory after each memory region has been completely written to.</dd> 
<dt><b>--vm-hang N</b></dt> 
<dd>sleep N seconds before unmapping memory, the default is zero seconds. Specifying 0 will do an infinite wait.</dd> 
<dt><b>--vm-keep</b></dt> 
<dd>do not continually unmap and map memory, just keep on re-writing to it.</dd> 
<dt><b>--vm-locked</b></dt> 
<dd>Lock the pages of the mapped region into memory using mmap MAP_LOCKED (since Linux 2.5.37). This is similar to locking memory as described in <a href="/docs/linux/man/2-mlock/">mlock</a>(2).</dd> 
<dt><b>--vm-madvise advice</b></dt> 
<dd>Specify the madvise `advice' option used on the memory mapped regions used in the vm stressor. Non-linux systems will only have the `normal' madvise advice, linux systems support `collapse', `dontneed', `hugepage', `mergeable' , `nohugepage', `normal', `random', `sequential', `unmergeable' and `willneed' advice. If this option is not used then the default is to pick the random madvise advice for each mmap call. See <a href="/docs/linux/man/2-madvise/">madvise</a>(2) for more details.</dd> 
<dt><b>--vm-method method</b></dt> 
<dd>specify a vm stress method. By default, all the stress methods are exercised sequentially, however one can specify just one method to be used if required. Each of the vm workers have 3 phases:</dd>
</dl> <p>1. Initialised. The anonymously memory mapped region is set to a known pattern.</p>
<p>2. Exercised. Memory is modified in a known predictable way. Some vm workers alter memory sequentially, some use small or large strides to step along memory.</p>
<p>3. Checked. The modified memory is checked to see if it matches the expected result.</p>
<p>The vm methods containing `prime' in their name have a stride of the largest prime less than 2↑64, allowing them to thoroughly step through memory and touch all locations just once while also doing without touching memory cells next to each other. This strategy exercises the cache and page non-locality.</p>
<p>Since the memory being exercised is virtually mapped then there is no guarantee of touching page addresses in any particular physical order. These workers should not be used to test that all the system's memory is working correctly either, use tools such as memtest86 instead.</p>
<p>The vm stress methods are intended to exercise memory in ways to possibly find memory issues and to try to force thermal errors.</p>
<p>Available vm stress methods are described as follows:</p>

<table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the vm stress methods as listed below.</td> </tr> <tr> <td>cache-lines</td> <td>work through memory in 64 byte cache sized steps writing a single byte per cache line. When the write is complete, the memory is read to verify the values are written correctly.</td> </tr> <tr> <td>cache-stripe</td> <td>work through memory in 64 byte cache sized chunks, writing in ascending address order on even offsets and descending address order on odd offsets.</td> </tr> <tr> <td>checkerboard</td> <td>work through memory writing alternative zero/one bit values into memory in a mixed checkerboard pattern. Memory is swapped around to ensure every bit is read, bit flipped and re-written and then re-read for verification.</td> </tr> <tr> <td>flip</td> <td>sequentially work through memory 8 times, each time just one bit in memory flipped (inverted). This will effectively invert each byte in 8 passes.</td> </tr> <tr> <td>fwdrev</td> <td>write to even addressed bytes in a forward direction and odd addressed bytes in reverse direction. the contents are sanity checked once all the addresses have been written to.</td> </tr> <tr> <td>galpat-0</td> <td>galloping pattern zeros. This sets all bits to 0 and flips just 1 in 4096 bits to 1. It then checks to see if the 1s are pulled down to 0 by their neighbours or if the neighbours have been pulled up to 1.</td> </tr> <tr> <td>galpat-1</td> <td>galloping pattern ones. This sets all bits to 1 and flips just 1 in 4096 bits to 0. It then checks to see if the 0s are pulled up to 1 by their neighbours or if the neighbours have been pulled down to 0.</td> </tr> <tr> <td>gray</td> <td>fill the memory with sequential gray codes (these only change 1 bit at a time between adjacent bytes) and then check if they are set correctly.</td> </tr> <tr> <td>grayflip</td> <td>fill memory with adjacent bytes of gray code and inverted gray code pairs to change as many bits at a time between adjacent bytes and check if these are set correctly.</td> </tr> <tr> <td>incdec</td> <td>work sequentially through memory twice, the first pass increments each byte by a specific value and the second pass decrements each byte back to the original start value. The increment/decrement value changes on each invocation of the stressor.</td> </tr> <tr> <td>inc-nybble</td> <td>initialise memory to a set value (that changes on each invocation of the stressor) and then sequentially work through each byte incrementing the bottom 4 bits by 1 and the top 4 bits by 15.</td> </tr> <tr> <td>lfsr32</td> <td>fill memory with values generated from a 32 bit Galois linear feedback shift register using the polynomial x↑32 + x↑31 + x↑29 + x + 1. This generates a ring of 2↑32 − 1 unique values (all 32 bit values except for 0).</td> </tr> <tr> <td>modulo-x</td> <td>fill memory over 23 iterations. Each iteration starts one byte further along from the start of the memory and steps along in 23 byte strides. In each stride, the first byte is set to a random pattern and all other bytes are set to the inverse. Then it checks to see if the first byte contains the expected random pattern. This exercises cache store/reads as well as seeing if neighbouring cells influence each other.</td> </tr> <tr> <td>move-inv</td> <td>sequentially fill memory at 64 bits at a time with random values, and then check if the memory is set correctly. Next, sequentially invert each 64 bit pattern and again check if the memory is set as expected.</td> </tr> <tr> <td>mscan</td> <td>fill each bit in each byte with 1s then check these are set, fill each bit in each byte with 0s and check these are clear.</td> </tr> <tr> <td>one-zero</td> <td>set all memory bits to one and then check if any bits are not one. Next, set all the memory bits to zero and check if any bits are not zero.</td> </tr> <tr> <td>prime-0</td> <td>iterate 8 times by stepping through memory in very large prime strides, clearing just one bit at a time in every byte. Then check to see if all bits are set to zero.</td> </tr> <tr> <td>prime-1</td> <td>iterate 8 times by stepping through memory in very large prime strides, setting just one bit at a time in every byte. Then check to see if all bits are set to one.</td> </tr> <tr> <td>prime-gray-0</td> <td>first step through memory in very large prime strides, clearing just one bit (based on a gray code) in every byte. Next, repeat this but clear the other 7 bits. Then check to see if all bits are set to zero.</td> </tr> <tr> <td>prime-gray-1</td> <td>first step through memory in very large prime stridesm setting just one bit (based on a gray code) in every byte. Next, repeat this but set the other 7 bits. Then check to see if all bits are set to one.</td> </tr> <tr> <td>prime-incdec</td> <td>step through memory in large prime steps incrementing bytes and then re-do again decrementing bytes.</td> </tr> <tr> <td>rand-set</td> <td>sequentially work through memory in 64 bit chunks setting bytes in the chunk to the same 8 bit random value. The random value changes on each chunk. Check that the values have not changed.</td> </tr> <tr> <td>rand-sum</td> <td>sequentially set all memory to random values and then summate the number of bits that have changed from the original set values.</td> </tr> <tr> <td>read64</td> <td>sequentially read memory using 32 × 64 bit reads per bogo loop. Each loop equates to one bogo operation. This exercises raw memory reads.</td> </tr> <tr> <td>ror</td> <td>fill memory with a random pattern and then sequentially rotate 64 bits of memory right by one bit, then check the final load/rotate/stored values.</td> </tr> <tr> <td>rowhammer</td> <td>try to force memory corruption using the rowhammer memory stressor. This fetches two 32 bit integers from memory and forces a cache flush on the two addresses multiple times. This has been known to force bit flipping on some hardware, especially with lower frequency memory refresh cycles.</td> </tr> <tr> <td>swap</td> <td>fill memory in 64 byte chunks with random patterns. Then swap each 64 chunk with a randomly chosen chunk. Finally, reverse the swap to put the chunks back to their original place and check if the data is correct. This exercises adjacent and random memory load/stores.</td> </tr> <tr> <td>walk-0a</td> <td>in the given memory mapping, work through a range of specially chosen addresses working through address lines to see if any address lines are stuck low. This works best with physical memory addressing, however, exercising these virtual addresses has some value too.</td> </tr> <tr> <td>walk-0d</td> <td>for each byte in memory, walk through each data line setting them to low (and the others are set high) and check that the written value is as expected. This checks if any data lines are stuck.</td> </tr> <tr> <td>walk-1a</td> <td>in the given memory mapping, work through a range of specially chosen addresses working through address lines to see if any address lines are stuck high. This works best with physical memory addressing, however, exercising these virtual addresses has some value too.</td> </tr> <tr> <td>walk-1d</td> <td>for each byte in memory, walk through each data line setting them to high (and the others are set low) and check that the written value is as expected. This checks if any data lines are stuck.</td> </tr> <tr> <td>walk-flush</td> <td>walk through memory a byte at a time writing/flushing/reading 8 bytes of incrementing 8 bit data. For architectures that support user space cache flushing this will cause high data cache miss rates.</td> </tr> <tr> <td>write64</td> <td>sequentially write to memory using 32 × 64 bit writes per bogo loop. Each loop equates to one bogo operation. This exercises raw memory writes. Note that memory writes are not checked at the end of each test iteration.</td> </tr> <tr> <td>write64ds</td> <td>sequentially write to memory using 32 × 64 bit direct store writes per bogo loop. Each loop equates to one bogo operation. This exercises cacheless write combining (WC) memory type protocol for memory writes and is only available on x86 systems with the movediri instruction built with gcc and clang compilers. Note that memory writes are not checked at the end of each test iteration.</td> </tr> <tr> <td>write64nt</td> <td>sequentially write to memory using 32 × 64 bit non-temporal writes per bogo loop. Each loop equates to one bogo operation. This exercises cacheless raw memory writes and is only available on x86 sse2 capable systems built with gcc and clang compilers. Note that memory writes are not checked at the end of each test iteration.</td> </tr> <tr> <td>write1024v</td> <td>sequentially write to memory using 1 × 1024 bit vector write per bogo loop (only available if the compiler supports vector types). Each loop equates to one bogo operation. This exercises raw memory writes. Note that memory writes are not checked at the end of each test iteration.</td> </tr> <tr> <td>wrrd128nt</td> <td>write to memory in 128 bit chunks using non-temporal writes (bypassing the cache). Each chunk is written 4 times to hammer the memory. Then check to see if the data is correct using non-temporal reads if they are available or normal memory reads if not. Only available with processors that provide non-temporal 128 bit writes.</td> </tr> <tr> <td>zero-one</td> <td>set all memory bits to zero and then check if any bits are not zero. Next, set all the memory bits to one and check if any bits are not one.</td> </tr>
</table> <dl> 
<dt><b>--vm-nt</b></dt> 
<dd>use non-temporal stores and loads for 64 bit and 128 bit memory writes and reads, disabled for systems that do not support x86 non-temporal memory operations (normal stores and loads are used instead).</dd> 
<dt><b>--vm-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--vm-ops N</b></dt> 
<dd>stop vm workers after N bogo operations.</dd> 
<dt><b>--vm-populate</b></dt> 
<dd>populate (prefault) page tables for the memory mappings; this can stress swapping. Only available on systems that support MAP_POPULATE (since Linux 2.5.46).</dd>
</dl> <dl> 
<dt><b>Virtual memory addressing stressor</b></dt> 

</dl> <dl> 
<dt><b>--vm-addr N</b></dt> 
<dd>start N workers that exercise virtual memory addressing using various methods to walk through a memory mapped address range. This will exercise mapped private addresses from 8 MB to 64 MB per worker and try to generate cache and TLB inefficient addressing patterns. Each method will set the memory to a random pattern in a write phase and then sanity check this in a read phase.</dd> 
<dt><b>--vm-addr-method method</b></dt> 
<dd>specify a vm address stress method. By default, all the stress methods are exercised sequentially, however one can specify just one method to be used if required.</dd>
</dl> <p>Available vm address stress methods are described as follows:</p>

<table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>iterate over all the vm stress methods as listed below.</td> </tr> <tr> <td>bitposn</td> <td>iteratively write to memory in powers of 2 strides of max_stride to 1 and then read check memory in powers of 2 strides 1 to max_stride where max_stride is half the size of the memory mapped region. All bit positions of the memory address space are bit flipped in the striding.</td> </tr> <tr> <td>dec</td> <td>work through the address range backwards sequentially, byte by byte.</td> </tr> <tr> <td>decinv</td> <td>like dec, but with all the relevant address bits inverted.</td> </tr> <tr> <td>flip</td> <td>address memory using gray coded addresses and their inverse to flip as many address bits per write/read operation</td> </tr> <tr> <td>gray</td> <td>work through memory with gray coded addresses so that each change of address just changes 1 bit compared to the previous address.</td> </tr> <tr> <td>grayinv</td> <td>like gray, but with the all relevant address bits inverted, hence all bits change apart from 1 in the address range.</td> </tr> <tr> <td>inc</td> <td>work through the address range forwards sequentially, byte by byte.</td> </tr> <tr> <td>incinv </td> <td>like inc, but with all the relevant address bits inverted.</td> </tr> <tr> <td>pwr2</td> <td>work through memory addresses in steps of powers of two.</td> </tr> <tr> <td>pwr2inv</td> <td>like pwr2, but with the all relevant address bits inverted.</td> </tr> <tr> <td>rev</td> <td>work through the address range with the bits in the address range reversed.</td> </tr> <tr> <td>revinv</td> <td>like rev, but with all the relevant address bits inverted.</td> </tr>
</table> <dl> 
<dt><b>--vm-addr-mlock</b></dt> 
<dd>attempt to <a href="/docs/linux/man/2-mlock/">mlock</a>(2) pages into memory causing more memory pressure by preventing pages from swapped out.</dd> 
<dt><b>--vm-addr-numa</b></dt> 
<dd>assign memory mapped pages to randomly selected NUMA nodes. This is disabled for systems that do not support NUMA.</dd> 
<dt><b>--vm-addr-ops N</b></dt> 
<dd>stop N workers after N bogo addressing passes.</dd>
</dl> <dl> 
<dt><b>Memory transfer between parent and child processes stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--vm-rw N</b></dt> 
<dd>start N workers that transfer memory to/from a parent/child using <a href="/docs/linux/man/2-process_vm_writev/">process_vm_writev</a>(2) and <a href="/docs/linux/man/2-process_vm_readv/">process_vm_readv</a>(2). This feature is only supported on Linux. Memory transfers are only verified if the --verify option is enabled.</dd> 
<dt><b>--vm-rw-bytes N</b></dt> 
<dd>mmap N bytes per vm-rw worker, the default is 16 MB. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--vm-rw-ops N</b></dt> 
<dd>stop vm-rw workers after N memory read/writes.</dd>
</dl> <dl> 
<dt><b>Memory unmap from a child process stressor</b></dt> 

</dl> <dl> 
<dt><b>--vm-segv N</b></dt> 
<dd>start N workers that create a child process that unmaps its address space causing a SIGSEGV on return from the unmap.</dd> 
<dt><b>--vm-segv-ops N</b></dt> 
<dd>stop after N bogo vm-segv SIGSEGV faults.</dd>
</dl> <dl> 
<dt><b>Vmsplice stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--vm-splice N</b></dt> 
<dd>move data from memory to /dev/null through a pipe without any copying between kernel address space and user address space using <a href="/docs/linux/man/2-vmsplice/">vmsplice</a>(2) and <a href="/docs/linux/man/2-splice/">splice</a>(2). This is only available for Linux.</dd> 
<dt><b>--vm-splice-bytes N</b></dt> 
<dd>transfer N bytes per vmsplice call, the default is 64 K. One can specify the size as % of total available memory or in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g.</dd> 
<dt><b>--vm-splice-ops N</b></dt> 
<dd>stop after N bogo vm-splice operations.</dd>
</dl> <dl> 
<dt><b>Virtual Memory Area (VMA) stressor</b></dt> 

</dl> <dl> 
<dt><b>--vma N</b></dt> 
<dd>start M workers that create pthreads to <a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/2-munmap/">munmap</a>(2), <a href="/docs/linux/man/2-mlock/">mlock</a>(2), <a href="/docs/linux/man/2-munlock/">munlock</a>(2), <a href="/docs/linux/man/2-madvise/">madvise</a>(2), <a href="/docs/linux/man/2-msync/">msync</a>(2), <a href="/docs/linux/man/2-mprotect/">mprotect</a>(2), <a href="/docs/linux/man/2-mincore/">mincore</a>(2) and access 32 pages in a randomly selected virtual memory address space. This is designed to trip races on VMA page modifications. Every 15 seconds a different virtual address space is randomly chosen.</dd> 
<dt><b>--vma-ops N</b></dt> 
<dd>stop the vma stressors after N successful memory mappings.</dd>
</dl> <dl> 
<dt><b>Vector neural network instructions stressor</b></dt> 

</dl> <dl> 
<dt><b>--vnni N</b></dt> 
<dd>start N workers that exercise vector neural network instructions (VNNI) used in convolutional neural network loops. A 256 byte vector is operated upon using 8 bit multiply with 16 bit summation, 16 bit multiply and 32 bit summation, and 8 bit summation. When processor features allow, these operations use 512, 256 and 128 bit vector operations. Generic non-vectorized code variants are also provided (which may be vectorized by more advanced optimising compilers).</dd> 
<dt><b>--vnni-intrinsic</b></dt> 
<dd>just use the vnni methods that use intrinsic VNNI instructions and ignore the generic non-vectorized methods.</dd> 
<dt><b>--vnni-method N</b></dt> 
<dd>select the VNNI method to be exercised, may be one of:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>exercise all the following VNNI methods</td> </tr> <tr> <td>vpaddb512</td> <td>8 bit vector addition using 512 bit vector operations on 64 × 8 bit integers, (x86 vpaddb)</td> </tr> <tr> <td>vpaddb256</td> <td>8 bit vector addition using 256 bit vector operations on 32 × 8 bit integers, (x86 vpaddb)</td> </tr> <tr> <td>vpaddb128</td> <td>8 bit vector addition using 128 bit vectors operations on 32 × 8 bit integers, (x86 vpaddb)</td> </tr> <tr> <td>vpaddb</td> <td>8 bit vector addition using 8 bit sequential addition (may be vectorized by the compiler)</td> </tr> <tr> <td>vpdpbusd512</td> <td>8 bit vector multiplication of unsigned and signed 8 bit values followed by 16 bit summation using 512 bit vector operations on 64 × 8 bit integers, (x86 vpdpbusd)</td> </tr> <tr> <td>vpdpbusd256</td> <td>8 bit vector multiplication of unsigned and signed 8 bit values followed by 16 bit summation using 256 bit vector operations on 32 × 8 bit integers, (x86 vpdpbusd)</td> </tr> <tr> <td>vpdpbusd128</td> <td>8 bit vector multiplication of unsigned and signed 8 bit values followed by 16 bit summation using 128 bit vector operations on 32 × 8 bit integers, (x86 vpdpbusd)</td> </tr> <tr> <td>vpdpbusd</td> <td>8 bit vector multiplication of unsigned and signed 8 bit values followed by 16 bit summation using sequential operations (may be vectorized by the compiler)</td> </tr> <tr> <td>vpdpwssd512</td> <td>16 bit vector multiplication of unsigned and signed 16 bit values followed by 32 bit summation using 512 bit vector operations on 64 × 8 bit integers, (x86 vpdpwssd)</td> </tr> <tr> <td>vpdpwssd256</td> <td>16 bit vector multiplication of unsigned and signed 16 bit values followed by 32 bit summation using 256 bit vector operations on 64 × 8 bit integers, (x86 vpdpwssd)</td> </tr> <tr> <td>vpdpwssd128</td> <td>16 bit vector multiplication of unsigned and signed 16 bit values followed by 32 bit summation using 128 bit vector operations on 64 × 8 bit integers, (x86 vpdpwssd)</td> </tr> <tr> <td>vpdpwssd</td> <td>16 bit vector multiplication of unsigned and signed 16 bit values followed by 32 bit summation using sequential operations (may be vectorized by the compiler)</td> </tr> </table> </dd> 
<dt><b>--vnni-ops N</b></dt> 
<dd>stop after N bogo VNNI computation operations. 1 bogo-op is equivalent to 1024 convolution loops operating on 256 bytes of data.</dd>
</dl> <dl> 
<dt><b>Pausing and resuming threads stressor</b></dt> 

</dl> <dl> 
<dt><b>--wait N</b></dt> 
<dd>start N workers that spawn off two children; one spins in a <a href="/docs/linux/man/2-pause/">pause</a>(2) loop, the other continually stops and continues the first. The controlling process waits on the first child to be resumed by the delivery of SIGCONT using <a href="/docs/linux/man/2-waitpid/">waitpid</a>(2) and <a href="/docs/linux/man/2-waitid/">waitid</a>(2).</dd> 
<dt><b>--wait-ops N</b></dt> 
<dd>stop after N bogo wait operations.</dd>
</dl> <dl> 
<dt><b>CPU wait instruction stressor</b></dt> 

</dl> <dl> 
<dt><b>--waitcpu N</b></dt> 
<dd>start N workers that exercise processor wait instructions. For x86 these are pause, tpause and umwait (when available) and nop. For ARM the yield instruction is used. For PPC64 the yield, mdoio and mdooom instructions are used. For RISC-V the pause instruction is used. For Loong64 the dbar instruction is used. For openRISC the psync instruction is used. For other architectures no-op instructions are used.</dd> 
<dt><b>--waitcpu-ops N</b></dt> 
<dd>stop after N bogo processor wait operations.</dd>
</dl> <dl> 
<dt><b>Watchdog stressor</b></dt> 

</dl> <dl> 
<dt><b>--watchdog N</b></dt> 
<dd>start N workers that exercise the /dev/watchdog watchdog interface by opening it, perform various watchdog specific <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands on the device and close it. Before closing the special watchdog magic close message is written to the device to try and force it to never trip a watchdog reboot after the stressor has been run. Note that this stressor needs to be run as root with the --pathological option and is only available on Linux.</dd> 
<dt><b>--watchdog-ops N</b></dt> 
<dd>stop after N bogo operations on the watchdog device.</dd>
</dl> <dl> 
<dt><b>Libc wide characterstring function stressor</b></dt> 

</dl> <dl> 
<dt><b>--wcs N</b></dt> 
<dd>start N workers that exercise various libc wide character string functions on random strings.</dd> 
<dt><b>--wcs-method wcsfunc</b></dt> 
<dd>select a specific libc wide character string function to stress. Available string functions to stress are: all, wcscasecmp, wcscat, wcschr, wcscoll, wcscmp, wcscpy, wcslen, wcsncasecmp, wcsncat, wcsncmp, wcsrchr and wcsxfrm. The `all' method is the default and will exercise all the string methods.</dd> 
<dt><b>--wcs-ops N</b></dt> 
<dd>stop after N bogo wide character string operations.</dd>
</dl> <dl> 
<dt><b>scheduler workload stressor</b></dt> 

</dl> <dl> 
<dt><b>--workload N</b></dt> 
<dd>start N workers that exercise the scheduler with items of work that are started at random times with random sleep delays between work items. By default a 100000 microsecond slice of time has 100 work items that start at random times during the slice. The work items by default run for a quanta of 1000 microseconds scaled by the percentage work load (default of 30%). For a slice of S microseconds and a work item quanta duration of Q microseconds, S / Q work items are executed per slice. For a work load of L percent, the run time per item is the quanta Q × L / 100 microseconds. The --workload-threads option allows work items to be taken from a queue and run concurrently if the scheduling run times overlap. <br/> If a work item is already running when a new work item is scheduled to run then the new work item is delayed and starts directly after the completion of the currently running work item when running with the default of zero worker threads. This emulates bursty scheduled compute, such as handling input packets where one may have lots of work items bunched together or with random unpredictable delays between work items.</dd> 
<dt><b>--workload-load L</b></dt> 
<dd>specify the percentage run time load of each work item with respect to the run quanta duration. Essentially the run duration of each work item is the quanta duration Q × L / 100.</dd> 
<dt><b>--workload-method method</b></dt> 
<dd>select the workload method. Each quanta of execution time is consumed using a tight spin-loop executing a workload method. The available methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>all</td> <td>randomly select any one of all the following methods:</td> </tr> <tr> <td>fma</td> <td>perform multiply-add operations, on modern processors these may be compiled into fused-multiply-add instructions.</td> </tr> <tr> <td>getpid</td> <td>get the stressor's PID via <a href="/docs/linux/man/2-getpid/">getpid</a>(2).</td> </tr> <tr> <td>inc64</td> <td>increment a 64 bit integer.</td> </tr> <tr> <td>memmove</td> <td>copy (move) a 1 MB buffer using <a href="/docs/linux/man/3-memmove/">memmove</a>(3).</td> </tr> <tr> <td>memread</td> <td>read from a 1 MB buffer using fast memory reads.</td> </tr> <tr> <td>memset</td> <td>write to a 1 MB buffer using <a href="/docs/linux/man/3-memset/">memset</a>(3).</td> </tr> <tr> <td>mcw64</td> <td>compute 64 bit random numbers using a mwc random generator.</td> </tr> <tr> <td>nop</td> <td>waste cycles using no-op instructions.</td> </tr> <tr> <td>pause</td> <td>stop execution using CPU pause/yield or memory barrier instructions where available.</td> </tr> <tr> <td>procname</td> <td>where possible, change the stressor process name.</td> </tr> <tr> <td>random</td> <td>a random mix of all the workload methods, changing the workload method on every spin-loop.</td> </tr> <tr> <td>strnum</td> <td>a mix of string to/from numeric conversions, can make x86 systems hot.</td> </tr> <tr> <td>sqrt</td> <td>perform double precision floating point <a href="/docs/linux/man/3-sqrt/">sqrt</a>(3) and <a href="/docs/linux/man/3-hypot/">hypot</a>(3) math operations.</td> </tr> <tr> <td>time</td> <td>get the current time via <a href="/docs/linux/man/2-time/">time</a>(2).</td> </tr> <tr> <td>vecfp</td> <td>perform multiplication and addition on a vector of 64 double precision floating point values.</td> </tr> <tr> <td>vecint</td> <td>perform multiplication and addition on a vector of 256 unsigned 8 bit integers.</td> </tr> </table> </dd> 
<dt><b>--workload-sched [ batch | deadline | ext | fifo | idle | other | rr ]</b></dt> 
<dd>select scheduling policy. Note that deadline, fifo and rr require root privilege.</dd> 
<dt><b>--workload-slice-us S</b></dt> 
<dd>specify the duration of each scheduling slice in microseconds. The default is 100000 microseconds (0.1 seconds).</dd> 
<dt><b>--workload-quanta-us Q</b></dt> 
<dd>specify the duration of each work item in microseconds. The default is 1000 microseconds (1 millisecond).</dd> 
<dt><b>--workload-threads N</b></dt> 
<dd>use N process threads to take scheduler work items of a workqueue and run the work item (default is 2). When N is 0, no threads are used and the work items are run back-to-back sequentially without using a work queue. Using more than 2 threads allows work items to be handled concurrently if enough idle processors are available.</dd> 
<dt><b>--workload-dist [ cluster | even | poisson | random1 | random2 | random3 ]</b></dt> 
<dd>specify the scheduling distribution of work items, the default is cluster. The distribution methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>cluster</td> <td>cluster 2/3 of the start times to try to start at the random time during the time slice, with the other 1/3 of start times evenly randomly distributed using a single random variable. The clustered start times cause a burst of items to be scheduled in a bunch with no delays between each clustered work item.</td> </tr> <tr> <td>even</td> <td>evenly distribute scheduling start times across the workload slice</td> </tr> <tr> <td>poisson</td> <td>generate scheduling events that occur individually at random moments, but which tend to occur at an average rate (known as a Poisson process).</td> </tr> <tr> <td>random1</td> <td>evenly randomly distribute scheduling start times using a single random variable.</td> </tr> <tr> <td>random2</td> <td>randomly distribute scheduling start times using a sum of two random variables, much like throwing 2 dice.</td> </tr> <tr> <td>random3</td> <td>randomly distribute scheduling start times using a sum of three random variables, much like throwing 3 dice.</td> </tr> </table> </dd> 
<dt><b>--workload-ops N</b></dt> 
<dd>stop the workload workers after N workload bogo-operations.</dd>
</dl> <dl> 
<dt><b>x86 cpuid stressor</b></dt> 

</dl> <dl> 
<dt><b>--x86cpuid N</b></dt> 
<dd>start N workers that exercise the x86 cpuid instruction with 18 different leaf types.</dd> 
<dt><b>--x86cpuid-ops N</b></dt> 
<dd>stop after N iterations that exercise the different cpuid leaf types.</dd>
</dl> <dl> 
<dt><b>x86-64 syscall stressor (Linux)</b></dt> 

</dl> <dl> 
<dt><b>--x86syscall N</b></dt> 
<dd>start N workers that repeatedly exercise the x86-64 syscall instruction to call the <a href="/docs/linux/man/2-getcpu/">getcpu</a>(2), <a href="/docs/linux/man/2-geteuid/">geteuid</a>(2), <a href="/docs/linux/man/2-getgid/">getgid</a>(2), <a href="/docs/linux/man/2-getpid/">getpid</a>(2), <a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a>(2) and <a href="/docs/linux/man/2-time/">time</a>(2) system calls using the Linux vsyscall handler. Only for Linux.</dd> 
<dt><b>--x86syscall-func F</b></dt> 
<dd>Instead of exercising the 6 syscall system calls, just call the syscall function F. The function F must be one of getcpu, geteuid, getgid, getpid, gettimeofday or time.</dd> 
<dt><b>--x86syscall-ops N</b></dt> 
<dd>stop after N x86syscall system calls.</dd>
</dl> <dl> 
<dt><b>Extended file attributes stressor</b></dt> 

</dl> <dl> 
<dt><b>--xattr N</b></dt> 
<dd>start N workers that create, update and delete batches of extended attributes on a file.</dd> 
<dt><b>--xattr-ops N</b></dt> 
<dd>stop after N bogo extended attribute operations.</dd>
</dl> <dl> 
<dt><b>Yield scheduling stressor</b></dt> 

</dl> <dl> 
<dt><b>-y N, --yield N</b></dt> 
<dd>start N workers that call <a href="/docs/linux/man/2-sched_yield/">sched_yield</a>(2). This stressor ensures that at least 2 child processes per CPU exercise shield_yield(2) no matter how many workers are specified, thus always ensuring rapid context switching.</dd> 
<dt><b>--yield-ops N</b></dt> 
<dd>stop yield stress workers after N <a href="/docs/linux/man/2-sched_yield/">sched_yield</a>(2) bogo operations.</dd> 
<dt><b>--yield-procs N</b></dt> 
<dd>specify the number of child processes to run per stressor instance. The default is 2, range 1 to 65536.</dd> 
<dt><b>--yield-sched [ batch | deadline | ext | fifo | idle | other | rr ]</b></dt> 
<dd>select scheduling policy. Note that deadline, fifo and rr require root privilege.</dd>
</dl> <dl> 
<dt><b>/dev/zero stressor</b></dt> 

</dl> <dl> 
<dt><b>--zero N</b></dt> 
<dd>start N workers that exercise /dev/zero with <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-lseek/">lseek</a>(2), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) and <a href="/docs/linux/man/2-mmap/">mmap</a>(2) calls. For just /dev/zero read benchmarking use the --zero-read option.</dd> 
<dt><b>--zero-ops N</b></dt> 
<dd>stop zero stress workers after N /dev/zero bogo read operations.</dd> 
<dt><b>--zero-read</b></dt> 
<dd>just read /dev/zero with 4 K reads with no additional exercising on /dev/zero.</dd>
</dl> <dl> 
<dt><b>Zlib stressor</b></dt> 

</dl> <dl> 
<dt><b>--zlib N</b></dt> 
<dd>start N workers compressing and decompressing random data using zlib. Each worker has two processes, one that compresses random data and pipes it to another process that decompresses the data. This stressor exercises CPU, cache and memory.</dd> 
<dt><b>--zlib-level L</b></dt> 
<dd>specify the compression level (0..9), where 0 = no compression, 1 = fastest compression and 9 = best compression.</dd> 
<dt><b>--zlib-mem-level L</b></dt> 
<dd>specify the reserved compression state memory for zlib. The default is 8.  <table> <tr> <td style="text-align: center;"><b>Value</b></td> </tr> <tr> <td style="text-align: center;">1</td> <td colspan="3">minimum memory usage.</td> </tr> <tr> <td style="text-align: center;">9</td> <td colspan="3">maximum memory usage.</td> </tr> </table> </dd> 
<dt><b>--zlib-method method</b></dt> 
<dd>specify the type of random data to send to the zlib library. By default, the data stream is created from a random selection of the different data generation processes. However one can specify just one method to be used if required. Available zlib data generation methods are described as follows:  <table> <tr> <td><b>Method</b></td> <td><b>Description</b></td> </tr> <tr> <td>00ff</td> <td>randomly distributed 0x00 and 0xFF values.</td> </tr> <tr> <td>ascii01</td> <td>randomly distributed ASCII 0 and 1 characters.</td> </tr> <tr> <td>asciidigits</td> <td>randomly distributed ASCII digits in the range of 0 and 9.</td> </tr> <tr> <td>bcd</td> <td>packed binary coded decimals, 0..99 packed into 2 4-bit nybbles.</td> </tr> <tr> <td>binary</td> <td>32 bit random numbers.</td> </tr> <tr> <td>brown</td> <td>8 bit brown noise (Brownian motion/Random Walk noise).</td> </tr> <tr> <td>double</td> <td>double precision floating point numbers from sin(θ).</td> </tr> <tr> <td>fixed</td> <td>data stream is repeated 0x04030201.</td> </tr> <tr> <td>gcr</td> <td>random values as 4 × 4 bit data turned into 4 × 5 bit group coded recording (GCR) patterns. Each 5 bit GCR value starts or ends with at most one zero bit so that concatenated GCR codes have no more than two zero bits in a row.</td> </tr> <tr> <td>gray</td> <td>16 bit gray codes generated from an incrementing counter.</td> </tr> <tr> <td>inc16</td> <td>16 bit incrementing values starting from a random 16 bit value.</td> </tr> <tr> <td>latin</td> <td>Random latin sentences from a sample of Lorem Ipsum text.</td> </tr> <tr> <td>lehmer</td> <td>Fast random values generated using Lehmer's generator using a 128 bit multiply.</td> </tr> <tr> <td>lfsr32</td> <td>Values generated from a 32 bit Galois linear feedback shift register using the polynomial x↑32 + x↑31 + x↑29 + x + 1. This generates a ring of 2↑32 − 1 unique values (all 32 bit values except for 0).</td> </tr> <tr> <td>logmap</td> <td>Values generated from a logistical map of the equation Χn+1 = r × Χn × (1 − Χn) where r &gt; ∼ 3.56994567 to produce chaotic data. The values are scaled by a large arbitrary value and the lower 8 bits of this value are compressed.</td> </tr> <tr> <td>lrand48</td> <td>Uniformly distributed pseudo-random 32 bit values generated from <a href="/docs/linux/man/3-lrand48/">lrand48</a>(3).</td> </tr> <tr> <td>morse</td> <td>Morse code generated from random latin sentences from a sample of Lorem Ipsum text.</td> </tr> <tr> <td>nybble</td> <td>randomly distributed bytes in the range of 0x00 to 0x0f.</td> </tr> <tr> <td>objcode</td> <td>object code selected from a random start point in the stress-ng text segment.</td> </tr> <tr> <td>parity</td> <td>7 bit binary data with 1 parity bit.</td> </tr> <tr> <td>pink</td> <td>pink noise in the range 0..255 generated using the Gardner method with the McCartney selection tree optimization. Pink noise is where the power spectral density is inversely proportional to the frequency of the signal and hence is slightly compressible.</td> </tr> <tr> <td>random</td> <td>segments of the data stream are created by randomly calling the different data generation methods.</td> </tr> <tr> <td>rarely1</td> <td>data that has a single 1 in every 32 bits, randomly located.</td> </tr> <tr> <td>rarely0</td> <td>data that has a single 0 in every 32 bits, randomly located.</td> </tr> <tr> <td>rdrand</td> <td>generate random data using rdrand instruction (x86) or use 64 bit mwc psuedo-random number generator for non-x86 systems.</td> </tr> <tr> <td>ror32</td> <td>generate a 32 bit random value, rotate it right 0 to 7 places and store the rotated value for each of the rotations.</td> </tr> <tr> <td>text</td> <td>random ASCII text.</td> </tr> <tr> <td>utf8</td> <td>random 8 bit data encoded to UTF-8.</td> </tr> <tr> <td>zero</td> <td>all zeros, compresses very easily.</td> </tr> </table> </dd> 
<dt><b>--zlib-ops N</b></dt> 
<dd>stop after N bogo compression operations, each bogo compression operation is a compression of 64 K of random data at the highest compression level.</dd> 
<dt><b>--zlib-strategy S</b></dt> 
<dd>specifies the strategy to use when deflating data. This is used to tune the compression algorithm. The default is 0.  <table> <tr> <td style="text-align: center;"><b>Value</b></td> </tr> <tr> <td style="text-align: center;">0</td> <td colspan="3">used for normal data (Z_DEFAULT_STRATEGY).</td> </tr> <tr> <td style="text-align: center;">1</td> <td colspan="3">for data generated by a filter or predictor (Z_FILTERED)</td> </tr> <tr> <td style="text-align: center;">2</td> <td colspan="3">forces huffman encoding (Z_HUFFMAN_ONLY).</td> </tr> <tr> <td style="text-align: center;">3</td> <td colspan="3">Limit match distances to one run-length-encoding (Z_RLE).</td> </tr> <tr> <td style="text-align: center;">4</td> <td colspan="3">prevents dynamic huffman codes (Z_FIXED).</td> </tr> </table> </dd> 
<dt><b>--zlib-stream-bytes S</b></dt> 
<dd>specify the amount of bytes to deflate until deflate should finish the block and return with Z_STREAM_END. One can specify the size in units of Bytes, KBytes, MBytes and GBytes using the suffix b, k, m or g. The default is 0 which creates an endless stream until the stressor ends.  <table> <tr> <td style="text-align: center;"><b>Value</b></td> </tr> <tr> <td style="text-align: center;">0</td> <td colspan="3">creates an endless deflate stream until the stressor stops.</td> </tr> <tr> <td style="text-align: center;">n</td> <td colspan="3">creates a stream of n bytes over and over again. Each block will be closed with Z_STREAM_END.</td> </tr> </table> </dd> 
<dt><b>--zlib-window-bits W</b></dt> 
<dd>specify the window bits used to specify the history buffer size. The value is specified as the base two logarithm of the buffer size (e.g. value 9 is 2↑9 = 512 bytes). The default is 15.  <table> <tr> <td style="text-align: center;"><b>Value</b></td> </tr> <tr> <td style="text-align: center;">-8-(-15)</td> <td colspan="3">raw deflate format.</td> </tr> <tr> <td style="text-align: center;">8-15</td> <td colspan="3">zlib format.</td> </tr> <tr> <td style="text-align: center;">24-31</td> <td colspan="3">gzip format.</td> </tr> <tr> <td style="text-align: center;">40-47</td> <td colspan="3">inflate auto format detection using zlib deflate format.</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>Zombie processes stressor</b></dt> 

</dl> <dl> 
<dt><b>--zombie N</b></dt> 
<dd>start N workers that create zombie processes. This will rapidly try to create a default of 8192 child processes that immediately die and wait in a zombie state until they are reaped. When the maximum number of processes is reached (or fork fails because one has reached the maximum allowed number of children) the oldest child is reaped and a new process is then created in a first-in first-out manner, and then repeated.</dd> 
<dt><b>--zombie-clone</b></dt> 
<dd>Use <a href="/docs/linux/man/2-clone/">clone</a>(2) instead of <a href="/docs/linux/man/2-fork/">fork</a>(2) to create zombie processes (Linux only). If run with CAP_SYS_ADMIN then the processes are created with new cgroup, ipc, net, mount and PID namespaces and namespace leakage is exercised with the creation of a new mount and socket.</dd> 
<dt><b>--zombie-max N</b></dt> 
<dd>try to create as many as N zombie processes. This may not be reached if the system limit is less than N.</dd> 
<dt><b>--zombie-ops N</b></dt> 
<dd>stop zombie stress workers after N bogo zombie operations.</dd>
</dl> <h2>EXAMPLES</h2>
<p>stress-ng --vm 8 --vm-bytes 80% -t 1h</p>
<dl> 
 
<dd>run 8 virtual memory stressors that combined use 80% of the available memory for 1 hour. Thus each stressor uses 10% of the available memory.</dd>
</dl>
<p>stress-ng --vm 50% -t 1h</p>
<dl> 
 
<dd>run virtual memory stressors on 50% of the number of online CPUs for 1 hour.</dd>
</dl>
<p>stress-ng --vm 200% -t 1h</p>
<dl> 
 
<dd>run virtual memory stressors on 2 times the number of online CPUs for 1 hour.</dd>
</dl>
<p>stress-ng --cpu 4 --io 2 --vm 1 --vm-bytes 1G --timeout 60s</p>
<dl> 
 
<dd>runs for 60 seconds with 4 CPU stressors, 2 io stressors and 1 vm stressor using 1 GB of virtual memory.</dd>
</dl>
<p>stress-ng --iomix 2 --iomix-bytes 10% -t 10m</p>
<dl> 
 
<dd>runs 2 instances of the mixed I/O stressors using a total of 10% of the available file system space for 10 minutes. Each stressor will use 5% of the available file system space.</dd>
</dl>
<p>stress-ng --with cpu,matrix,vecmath,fp --seq 8 -t 1m</p>
<dl> 
 
<dd>run 8 instances of cpu, matrix, vecmath and fp stressors sequentially one after another, for 1 minute per stressor.</dd>
</dl>
<p>stress-ng --trig 25% --fp 50% --fma 25% -t 5m --verify</p>
<dl> 
 
<dd>run trigonometric function stressor on 25% of the online CPUs, floating point stressor on 50% of the online CPUs and fused-multiple-add stressor on 25% of the online CPUs for 5 minutes and enable verification of results.</dd>
</dl>
<p>stress-ng --with cpu,matrix,vecmath,fp --permute 5 -t 10s</p>
<dl> 
 
<dd>run permutations of 5 instances of cpu, matrix, vecmath and fp stressors sequentially one after another, for 10 seconds per permutation mix.</dd>
</dl>
<p>stress-ng --cyclic 1 --cyclic-dist 2500 --cyclic-method clock_ns --cyclic-prio 100 --cyclic-sleep 10000 --hdd 0 -t 1m</p>
<dl> 
 
<dd>measures real time scheduling latencies created by the hdd stressor. This uses the high resolution nanosecond clock to measure latencies during sleeps of 10000 nanoseconds. At the end of 1 minute of stressing, the latency distribution with 2500 ns intervals will be displayed. NOTE: this must be run with the CAP_SYS_NICE capability to enable the real time scheduling to get accurate measurements.</dd>
</dl>
<p>stress-ng --cpu 8 --cpu-ops 800000</p>
<dl> 
 
<dd>runs 8 cpu stressors and stops after 800000 bogo operations.</dd>
</dl>
<p>stress-ng --sequential 2 --timeout 2m --metrics</p>
<dl> 
 
<dd>run 2 simultaneous instances of all the stressors sequentially one by one, each for 2 minutes and summarise with performance metrics at the end.</dd>
</dl>
<p>stress-ng --cpu 4 --cpu-method fft --cpu-ops 10000 --metrics-brief</p>
<dl> 
 
<dd>run 4 FFT cpu stressors, stop after 10000 bogo operations and produce a summary just for the FFT results.</dd>
</dl>
<p>stress-ng --cpu -1 --cpu-method all -t 1h --cpu-load 90</p>
<dl> 
 
<dd>run cpu stressors on all online CPUs working through all the available CPU stressors for 1 hour, loading the CPUs at 90% load capacity.</dd>
</dl>
<p>stress-ng --cpu 0 --cpu-method all -t 20m</p>
<dl> 
 
<dd>run cpu stressors on all configured CPUs working through all the available CPU stressors for 20 minutes</dd>
</dl>
<p>stress-ng --all 4 --timeout 5m</p>
<dl> 
 
<dd>run 4 instances of all the stressors for 5 minutes.</dd>
</dl>
<p>stress-ng --random 64</p>
<dl> 
 
<dd>run 64 stressors that are randomly chosen from all the available stressors.</dd>
</dl>
<p>stress-ng --cpu 64 --cpu-method all --verify -t 10m --metrics-brief</p>
<dl> 
 
<dd>run 64 instances of all the different cpu stressors and verify that the computations are correct for 10 minutes with a bogo operations summary at the end.</dd>
</dl>
<p>stress-ng --sequential -1 -t 10m</p>
<dl> 
 
<dd>run all the stressors one by one for 10 minutes, with the number of instances of each stressor matching the number of online CPUs.</dd>
</dl>
<p>stress-ng --sequential 8 --class io -t 5m --times</p>
<dl> 
 
<dd>run all the stressors in the io class one by one for 5 minutes each, with 8 instances of each stressor running concurrently and show overall time utilisation statistics at the end of the run.</dd>
</dl>
<p>stress-ng --class io\?</p>
<dl> 
 
<dd>show all the stressors in the io class</dd>
</dl>
<p>sudo stress-ng --class scheduler --seq 0 -t 1m --taskset-random --progress --klog-check</p>
<dl> 
 
<dd>run all the scheduler exercising stressors sequentially on all online CPUs for 1 minute per stressor type, frequently changing the CPUs that the processes are running on, show progress and report any detected kernel issues.</dd>
</dl>
<p>stress-ng --all -1 --maximize --aggressive</p>
<dl> 
 
<dd>run all the stressors (1 instance of each per online CPU) simultaneously, maximize the settings (memory sizes, file allocations, etc.) and select the most demanding/aggressive options.</dd>
</dl>
<p>stress-ng --all 8 --with cpu,hash,nop,vm --timeout 1m</p>
<dl> 
 
<dd>run 8 instances of cpu, hash, nop and vm stressors altogether for 1 minute.</dd>
</dl>
<p>stress-ng --seq 8 --with cpu,hash,nop,vm --timeout 1m --progress</p>
<dl> 
 
<dd>run 8 instances of cpu, hash, nop and vm stressors one after another for 1 minute each and show the run progress.</dd>
</dl>
<p>stress-ng --random 32 -x numa,hdd,key</p>
<dl> 
 
<dd>run 32 randomly selected stressors and exclude the numa, hdd and key stressors</dd>
</dl>
<p>stress-ng --sequential 4 --class vm --exclude bigheap,brk,stack</p>
<dl> 
 
<dd>run 4 instances of the VM stressors one after another, excluding the bigheap, brk and stack stressors</dd>
</dl>
<p>stress-ng --taskset 0,2-3 --cpu 3</p>
<dl> 
 
<dd>run 3 instances of the CPU stressor and pin them to CPUs 0, 2 and 3.</dd>
</dl>
<p>stress-ng --taskset odd --cpu 32</p>
<dl> 
 
<dd>run 32 instances of the CPU stressor and pin them to odd numbered CPUs.</dd>
</dl>
<p>stress-ng --exercise-feature memory-copy,memory-cmp --seq 1 -t 10</p>
<dl> 
 
<dd>run 1 instance of all stessors (for 10 seconds each) that are known exercise memory copies and memory comparisons.</dd>
</dl>
<p>stress-ng --exercise-syscall select,poll --all 4 -t 60</p>
<dl> 
 
<dd>run 4 instances of all stressors that exercise select and poll system calls.</dd>
</dl>
<p>stress-ng --exercise-syscall \?</p>
<dl> 
 
<dd>report the system calls used by all stressors.</dd>
</dl> <h2>EXIT STATUS</h2>
<table> <tr> <td style="text-align: center;"><b>Status</b></td> <td><b>Description</b></td> </tr> <tr> <td style="text-align: center;">0</td> <td>Success.</td> </tr> <tr> <td style="text-align: center;">1</td> <td>Error; incorrect user options or a fatal resource issue in the stress-ng stressor harness (for example, out of memory).</td> </tr> <tr> <td style="text-align: center;">2</td> <td>One or more stressors failed.</td> </tr> <tr> <td style="text-align: center;">3</td> <td>One or more stressors failed to initialise because of lack of resources, for example ENOMEM (no memory), ENOSPC (no space on file system) or a missing or unimplemented system call.</td> </tr> <tr> <td style="text-align: center;">4</td> <td>One or more stressors were not implemented on a specific architecture or operating system.</td> </tr> <tr> <td style="text-align: center;">5</td> <td>A stressor has been killed by an unexpected signal.</td> </tr> <tr> <td style="text-align: center;">6</td> <td>A stressor exited by <a href="/docs/linux/man/2-exit/">exit</a>(2) which was not expected and timing metrics could not be gathered.</td> </tr> <tr> <td style="text-align: center;">7</td> <td>The bogo ops metrics may be untrustworthy. This is most likely to occur when a stress test is terminated during the update of a bogo-ops counter such as when it has been OOM killed. A less likely reason is that the counter ready indicator has been corrupted.</td> </tr>
</table> <h2>BUGS</h2>
<p>File bug reports at: https://github.com/ColinIanKing/stress-ng/issues - please note that no support will be provided if stress-ng is packaged without this manual.</p> <h2>SEE ALSO</h2>
<p><b>cpuburn</b>(1), <b><a href="/docs/linux/man/1-perf/">perf</a></b>(1), <b>stress</b>(1), <b><a href="/docs/linux/man/1-taskset/">taskset</a></b>(1) <br/> <b>https://github.com/ColinIanKing/stress-ng/blob/master/README.md</b></p> <h2>AUTHOR</h2>
<p>stress-ng was written by Colin Ian King &lt;colin.i.king@gmail.com&gt; and is a clean room re-implementation and extension of the original stress tool by Amos Waterland. Thanks also to the many contributors to stress-ng. The README.md file in the source contains a full list of the contributors.</p> <h2>SPONSOR</h2>
<p>stress-ng is free and will always be free. Sponsoring the project is a great way to help pay for the running costs (hardware, power, etc) to support the development process.</p>
<p>Sponsorship link: <b>https://github.com/sponsors/ColinIanKing</b></p> <h2>NOTES</h2>
<p>Sending a SIGALRM, SIGINT or SIGHUP to stress-ng causes it to terminate all the stressor processes and ensures temporary files and shared memory segments are removed cleanly.</p>
<p>Sending a SIGUSR2 to stress-ng will dump out the current load average and memory statistics.</p>
<p>Note that the stress-ng cpu, io, vm and hdd tests are different implementations of the original stress tests and hence may produce different stress characteristics.</p>
<p>The bogo operations metrics may change with each release because of bug fixes to the code, new features, compiler optimisations, changes in support libraries or system call performance.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2021 Canonical Ltd, Copyright © 2021-2026 Colin Ian King. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
