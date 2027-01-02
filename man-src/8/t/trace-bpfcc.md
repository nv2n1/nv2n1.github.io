---
title: "trace-bpfcc(8)"
name: "trace-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-trace-bpfcc/"
description: "trace – Trace a function and print its arguments or return value, optionally evaluating a filter. Uses Linux eBPF/bcc."
---

<p>trace – Trace a function and print its arguments or return value, optionally evaluating a filter. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>trace [-h] [-b BUFFER_PAGES] [-p PID] [-L TID] [--uid UID] [-v] [-Z STRING_SIZE] [-S] [-M MAX_EVENTS] [-t]
[-u] [-T] [-C] [-c CGROUP_PATH] [-n NAME] [-f MSG_FILTER] [-B] [-s SYM_FILE_LIST] [-K] [-U] [-a]
[-I header] [-A]
probe [probe ...]</code></pre><h2>DESCRIPTION</h2>
<p>trace probes functions you specify and displays trace messages if a particular condition is met. You can control the message format to display function arguments and return values.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace only functions in the process PID.</dd> 
<dt>-L TID</dt> 
<dd>Trace only functions in the thread TID.</dd> 
<dt>--uid UID</dt> 
<dd>Trace only functions from user UID.</dd> 
<dt>-v</dt> 
<dd>Display the generated BPF program, for debugging purposes.</dd> 
<dt>-z STRING_SIZE</dt> 
<dd>When collecting string arguments (of type char*), collect up to STRING_SIZE characters. Longer strings will be truncated.</dd> 
<dt>-s SYM_FILE_LIST</dt> 
<dd>When collecting stack trace in build id format, use the comma separated list for symbol resolution.</dd> 
<dt>-S</dt> 
<dd>If set, trace messages from trace's own process. By default, this is off to avoid tracing storms -- for example, if you trace the write system call, and consider that trace is writing to the standard output.</dd> 
<dt>-M MAX_EVENTS</dt> 
<dd>Print up to MAX_EVENTS trace messages and then exit.</dd> 
<dt>-t</dt> 
<dd>Print times relative to the beginning of the trace (offsets), in seconds.</dd> 
<dt>-u</dt> 
<dd>Print UNIX timestamps instead of offsets from trace beginning, requires -t.</dd> 
<dt>-T</dt> 
<dd>Print the time column.</dd> 
<dt>-C</dt> 
<dd>Print CPU id.</dd> 
<dt>-c CGROUP_PATH</dt> 
<dd>Trace only functions in processes under CGROUP_PATH hierarchy.</dd> 
<dt>-n NAME</dt> 
<dd>Only print process names containing this name.</dd> 
<dt>-f MSG_FILTER</dt> 
<dd>Only print message of event containing this string.</dd> 
<dt>-B</dt> 
<dd>Treat argument of STRCMP helper as a binary value</dd> 
<dt>-K</dt> 
<dd>Print the kernel stack for each event.</dd> 
<dt>-U</dt> 
<dd>Print the user stack for each event.</dd> 
<dt>-a</dt> 
<dd>Print virtual address in kernel and user stacks.</dd> 
<dt>-I header</dt> 
<dd>Additional header files to include in the BPF program. This is needed if your filter or print expressions use types or data structures that are not available in the standard headers. For example: 'linux/mm.h'</dd> 
<dt>-A</dt> 
<dd>Print aggregated amount of each trace. This should be used with -M/--max-events together.</dd> 
<dt>probe [probe ...]</dt> 
<dd>One or more probes that attach to functions, filter conditions, and print information. See PROBE SYNTAX below.</dd>
</dl> <h2>PROBE SYNTAX</h2>
<p>The general probe syntax is as follows:</p>
<p><b>[{p,r}]:[library]:function[+offset][(signature)] [(predicate)] [&quot;format string&quot;[, arguments]]</b></p>
<p><b>{t:category:event,u:library:probe} [(predicate)] [&quot;format string&quot;[, arguments]]</b></p>
<dl> 
<dt><b>{[{p,r}],t,u}</b></dt> 
<dd>Probe type - &quot;p&quot; for function entry, &quot;r&quot; for function return, &quot;t&quot; for kernel tracepoint, &quot;u&quot; for USDT probe. The default probe type is &quot;p&quot;.</dd> 
<dt><b>[library]</b></dt> 
<dd>Library containing the probe. Specify the full path to the .so or executable file where the function to probe resides. Alternatively, you can specify just the lib name: for example, &quot;c&quot; refers to libc. If no library name is specified, the kernel is assumed. Also, you can specify an executable name (without a full path) if it is in the PATH. For example, &quot;bash&quot;.</dd> 
<dt><b>category</b></dt> 
<dd>The tracepoint category. For example, &quot;sched&quot; or &quot;irq&quot;.</dd> 
<dt><b>function</b></dt> 
<dd>The function to probe. <b>offset</b> The offset after the address of the function where the probe should injected. For example &quot;kfree_skb+56&quot; in decimal or hexadecimal &quot;kfree_skb+0x38&quot; format. Only works with kprobes and uprobes. Zero if omitted.</dd> 
<dt><b>signature</b></dt> 
<dd>The optional signature of the function to probe. This can make it easier to access the function's arguments, instead of using the &quot;arg1&quot;, &quot;arg2&quot; etc. argument specifiers. For example, &quot;(struct timespec *ts)&quot; in the signature position lets you use &quot;ts&quot; in the filter or print expressions.</dd> 
<dt><b>event</b></dt> 
<dd>The tracepoint event. For example, &quot;block_rq_complete&quot;.</dd> 
<dt><b>probe</b></dt> 
<dd>The USDT probe name. For example, &quot;pthread_create&quot;.</dd> 
<dt><b>[(predicate)]</b></dt> 
<dd>The filter applied to the captured data. Only if the filter evaluates as true, the trace message will be printed. The filter can use any valid C expression that refers to the argument values: arg1, arg2, etc., or to the return value retval in a return probe. If necessary, use C cast operators to coerce the arguments to the desired type. For example, if arg1 is of type int, use the expression ((int)arg1 &lt; 0) to trace only invocations where arg1 is negative. Note that only arg1-arg6 are supported, and only if the function is using the standard x86_64 convention where the first six arguments are in the RDI, RSI, RDX, RCX, R8, R9 registers. If no predicate is specified, all function invocations are traced. <p>The predicate expression may also use the STRCMP pseudo-function to compare a predefined string to a string argument. For example: STRCMP(&quot;test&quot;, arg1). The order of arguments is important: the first argument MUST be a quoted literal string, and the second argument can be a runtime string, most typically an argument.</p> </dd> 
<dt><b>[&quot;format string&quot;[, arguments]]</b></dt> 
<dd>A printf-style format string that will be used for the trace message. You can use the following format specifiers: %s, %d, %u, %lld, %llu, %hd, %hu, %c, %x, %llx -- with the same semantics as printf's. Make sure to pass the exact number of arguments as there are placeholders in the format string. The format specifier replacements may be any C expressions, and may refer to the same special keywords as in the predicate (arg1, arg2, etc.). <p>In addition to the above format specifiers, you can also use %K and %U when the expression is an address that potentially points to executable code (i.e., a symbol). trace will resolve %K specifiers to a kernel symbol, such as vfs__read, and will resolve %U specifiers to a user-space symbol in that process, such as sprintf.</p> <p>In tracepoints, both the predicate and the arguments may refer to the tracepoint format structure, which is stored in the special &quot;args&quot; variable. For example, the block:block_rq_complete tracepoint can print or filter by args-&gt;nr_sector. To discover the format of your tracepoint, use the tplist tool.</p> <p>In USDT probes, the arg1, ..., argN variables refer to the probe's arguments. To determine which arguments your probe has, use the tplist tool.</p> <p>The predicate expression and the format specifier replacements for printing may also use the following special keywords: $pid, $tgid to refer to the current process' pid and tgid; $uid, $gid to refer to the current user's uid and gid; $cpu to refer to the current processor number.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all invocations of the open system call with the name of the file (from userspace) being opened:</dt> 
<dd># <b>trace '::do_sys_open &quot;%s&quot;, arg2@user'</b></dd> 
<dt>Trace all invocations of the read system call where the number of bytes requested is greater than 20,000:</dt> 
<dd># <b>trace '::sys_read (arg3 &gt; 20000) &quot;read %d bytes&quot;, arg3'</b></dd> 
<dt>Trace all malloc calls and print the size of the requested allocation:</dt> 
<dd># <b>trace ':c:malloc &quot;size = %d&quot;, arg1'</b></dd> 
<dt>Trace returns from the readline function in bash and print the return value as a string:</dt> 
<dd># <b>trace 'r:bash:readline &quot;%s&quot;, retval'</b></dd> 
<dt>Trace the block:block_rq_complete tracepoint and print the number of sectors completed:</dt> 
<dd># <b>trace 't:block:block_rq_complete &quot;%d sectors&quot;, args-&gt;nr_sector'</b></dd> 
<dt>Trace the pthread_create USDT probe from the pthread library and print the address of the thread's start function:</dt> 
<dd># <b>trace 'u:pthread:pthread_create &quot;start addr = %llx&quot;, arg3'</b></dd> 
<dt>Trace the nanosleep system call and print the sleep duration in nanoseconds:</dt> 
<dd># <b>trace 'p::SyS_nanosleep(struct timespec *ts) sleep for %lld ns , ts-&gt;tv_nsec'</b></dd> 
<dt>Trace the inet_pton system call using build id mechanism and print the stack</dt> 
<dd># <b>trace -s /lib/x86_64-linux-gnu/libc.so.6,/bin/ping 'p:c:inet_pton' -U</b></dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p>
