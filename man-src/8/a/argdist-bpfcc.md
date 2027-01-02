---
title: "argdist-bpfcc(8)"
name: "argdist-bpfcc"
section: "8"
letter: "a"
url: "/docs/linux/man/8-argdist-bpfcc/"
description: "argdist – Trace a function and display a histogram or frequency count of its parameter values. Uses Linux eBPF/bcc."
---

<p>argdist – Trace a function and display a histogram or frequency count of its parameter values. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>argdist [-h] [-p PID] [-z STRING_SIZE] [-i INTERVAL] [-d DURATION] [-n COUNT] [-v] [-T TOP] [-H specifier] [-C specifier] [-I header] [-t TID]</code></pre><h2>DESCRIPTION</h2>
<p>argdist attaches to function entry and exit points, collects specified parameter values, and stores them in a histogram or a frequency collection that counts the number of times a parameter value occurred. It can also filter parameter values and instrument multiple entry points at once.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace only functions in the process PID.</dd> 
<dt>-t TID</dt> 
<dd>Trace only functions in the thread TID.</dd> 
<dt>-z STRING_SIZE</dt> 
<dd>When collecting string arguments (of type char*), collect up to STRING_SIZE characters. Longer strings will be truncated.</dd> 
<dt>-i INTERVAL</dt> 
<dd>Print the collected data every INTERVAL seconds. The default is 1 second.</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace in seconds.</dd> 
<dt>-n NUMBER</dt> 
<dd>Print the collected data COUNT times and then exit.</dd> 
<dt>-v</dt> 
<dd>Display the generated BPF program, for debugging purposes.</dd> 
<dt>-T TOP</dt> 
<dd>When collecting frequency counts, display only the top TOP entries.</dd> 
<dt>-H specifiers, -C specifiers</dt> 
<dd>One or more probe specifications that instruct argdist which functions to probe, which parameters to collect, how to aggregate them, and whether to perform any filtering. See SPECIFIER SYNTAX below.</dd> 
<dt>-I header</dt> 
<dd>One or more header files that should be included in the BPF program. This enables the use of structure definitions, enumerations, and constants that are available in these headers. You should provide the same path you would include in the BPF program, e.g. 'linux/blkdev.h' or 'linux/time.h'. Note: in many cases, argdist will deduce the necessary header files automatically.</dd>
</dl> <h2>SPECIFIER SYNTAX</h2>
<p>The general specifier syntax is as follows:</p>
<p><b>{p,r,t,u}:{[library],category}:function(signature):type[,type...]:expr[,expr...][:filter]][#label]</b></p>
<dl> 
<dt><b>{p,r,t,u}</b></dt> 
<dd>Probe type - &quot;p&quot; for function entry, &quot;r&quot; for function return, &quot;t&quot; for kernel tracepoint, &quot;u&quot; for USDT probe; -H for histogram collection, -C for frequency count. Indicates where to place the probe and whether the probe should collect frequency count information, or aggregate the collected values into a histogram. Counting probes will collect the number of times every parameter value was observed, whereas histogram probes will collect the parameter values into a histogram. Only integral types can be used with histogram probes; there is no such limitation for counting probes.</dd> 
<dt><b>[library]</b></dt> 
<dd>Library containing the probe. Specify the full path to the .so or executable file where the function to probe resides. Alternatively, you can specify just the lib name: for example, &quot;c&quot; refers to libc. If no library name is specified, the kernel is assumed.</dd> 
<dt><b>category</b></dt> 
<dd>The category of the kernel tracepoint. For example: net, sched, block.</dd> 
<dt><b>function(signature)</b></dt> 
<dd>The function to probe, and its signature. The function name must match exactly for the probe to be placed. The signature, on the other hand, is only required if you plan to collect parameter values based on that signature. For example, if you only want to collect the first parameter, you don't have to specify the rest of the parameters in the signature. When capturing kernel tracepoints, this should be the name of the event, e.g. net_dev_start_xmit. The signature for kernel tracepoints should be empty. When capturing USDT probes, this should be the name of the probe, e.g. reloc_complete. The signature for USDT probes should be empty.</dd> 
<dt><b>[type[,type...]]</b></dt> 
<dd>The type(s) of the expression(s) to capture. This is the type of the keys in the histogram or raw event collection that are collected by the probes.</dd> 
<dt><b>[expr[,expr...]]</b></dt> 
<dd>The expression(s) to capture. These are the values that are assigned to the histogram or raw event collection. You may use the parameters directly, or valid C expressions that involve the parameters, such as &quot;size % 10&quot;. Tracepoints may access a special structure called &quot;args&quot; that is formatted according to the tracepoint format (which you can obtain using tplist). For example, the block:block_rq_complete tracepoint can access args-&gt;nr_sector. USDT probes may access the arguments defined by the tracing program in the special arg1, arg2, ... variables. To obtain their types, use the tplist tool. Return probes can use the argument values received by the function when it was entered, through the $entry(paramname) special variable. Return probes can also access the function's return value in $retval, and the function's execution time in nanoseconds in $latency. Note that adding the $latency or $entry(paramname) variables to the expression will introduce an additional probe at the function's entry to collect this data, and therefore introduce additional overhead.</dd> 
<dt><b>[filter]</b></dt> 
<dd>The filter applied to the captured data. Only parameter values that pass the filter will be collected. This is any valid C expression that refers to the parameter values, such as &quot;fd == 1 &amp;&amp; length &gt; 16&quot;. The $entry, $retval, and $latency variables can be used here as well, in return probes. The filter expression may also use the STRCMP pseudo-function to compare a predefined string to a string argument. For example: STRCMP(&quot;test.txt&quot;, file). The order of arguments is important: the first argument MUST be a quoted literal string, and the second argument can be a runtime string.</dd> 
<dt><b>[label]</b></dt> 
<dd>The label that will be displayed when printing the probed values. By default, this is the probe specifier.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Print a histogram of allocation sizes passed to kmalloc:</dt> 
<dd># <b>argdist -H 'p::__kmalloc(u64 size):u64:size'</b></dd> 
<dt>Print a count of how many times process 1005 called malloc with an allocation size of 16 bytes:</dt> 
<dd># <b>argdist -p 1005 -C 'p:c:malloc(size_t size):size_t:size:size==16'</b></dd> 
<dt>Snoop on all strings returned by gets():</dt> 
<dd># <b>argdist -C 'r:c:gets():char*:$retval'</b></dd> 
<dt>Print a histogram of read sizes that were longer than 1ms:</dt> 
<dd># <b>argdist -H 'r::__vfs_read(void *file, void *buf, size_t count):size_t:$entry(count):$latency &gt; 1000000'</b></dd> 
<dt>Print frequency counts of how many times writes were issued to a particular file descriptor number, in process 1005:</dt> 
<dd># <b>argdist -p 1005 -C 'p:c:write(int fd):int:fd'</b></dd> 
<dt>Print a histogram of error codes returned by read() in process 1005:</dt> 
<dd># <b>argdist -p 1005 -H 'r:c:read()'</b></dd> 
<dt>Print a histogram of buffer sizes passed to write() across all processes, where the file descriptor was 1 (STDOUT):</dt> 
<dd># <b>argdist -H 'p:c:write(int fd, const void *buf, size_t count):size_t:count:fd==1'</b></dd> 
<dt>Count fork() calls in libc across all processes, grouped by pid:</dt> 
<dd># <b>argdist -C 'p:c:fork():int:$PID;fork per process'</b></dd> 
<dt>Print histogram of number of sectors in completing block I/O requests:</dt> 
<dd># <b>argdist -H 't:block:block_rq_complete():u32:nr_sector'</b></dd> 
<dt>Aggregate interrupts by interrupt request (IRQ):</dt> 
<dd># <b>argdist -C 't:irq:irq_handler_entry():int:irq'</b></dd> 
<dt>Print the functions used as thread entry points and how common they are:</dt> 
<dd># <b>argdist -C 'u:pthread:pthread_start():u64:arg2' -p 1337</b></dd> 
<dt>Print histograms of sleep() and nanosleep() parameter values:</dt> 
<dd># <b>argdist -H 'p:c:sleep(u32 seconds):u32:seconds' -H 'p:c:nanosleep(struct timespec *req):long:req-&gt;tv_nsec'</b></dd> 
<dt>Spy on writes to STDOUT performed by process 2780, up to a string size of 120 characters:</dt> 
<dd># <b>argdist -p 2780 -z 120 -C 'p:c:write(int fd, char* buf, size_t len):char*:buf:fd==1'</b></dd> 
<dt>Group files being read from and the read sizes from __vfs_read:</dt> 
<dd># <b>argdist -C 'p::__vfs_read(struct file *file, void *buf, size_t count):char*,size_t:file-&gt;f_path.dentry-&gt;d_iname,count:file-&gt;f_path.dentry-&gt;d_iname[0]!=0'</b></dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p>
