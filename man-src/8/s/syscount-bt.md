---
title: "syscount.bt(8)"
name: "syscount-bt"
section: "8"
letter: "s"
url: "/docs/linux/man/8-syscount-bt/"
description: "syscount.bt – Count system calls. Uses bpftrace/eBPF."
---

<p>syscount.bt – Count system calls. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>syscount.bt -- [--sysname]</code></pre><h2>DESCRIPTION</h2>
<p>This counts system calls (syscalls), printing a summary of the top ten syscall IDs, and the top ten process names making syscalls. This can be helpful for characterizing the kernel and resource workload, and finding applications who are using syscalls inefficiently.</p>
<p>This works by using the tracepoint:raw_syscalls:sys_enter tracepoint.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>OPTIONS</h2>
<p>--sysname Show the syscall name instead of syscall number.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Count system calls until Ctrl-C is hit:</dt> 
<dd># <b>syscount.bt</b></dd>
</dl> <h2>OUTPUT</h2>
<dl> 
<dt>Top 10 syscalls IDs:</dt> 
<dd>This shows the syscall ID number (in @syscall[]) followed by a count for this syscall during tracing. syscount.bt defaults to outputting the syscall number.</dd> 
<dt>Top 10 syscalls NAMEs:</dt> 
<dd>This shows the syscall ID name (in @syscallname[]) followed by a count for this syscall during tracing. Use the --sysname parameter to output the system call name.</dd> 
<dt>Top 10 processes:</dt> 
<dd>This shows the process name (in @process[]) followed by a count of syscalls during tracing.</dd>
</dl> <h2>OVERHEAD</h2>
<p>For most applications, the overhead should be manageable if they perform 1000's or even 10,000's of syscalls per second. For higher rates, the overhead may become considerable. For example, tracing a microbenchmark loop of 4 million calls to geteuid(), slows it down by 2.4x. However, this represents tracing a workload that has a syscall rate of over 4 million syscalls per second per CPU, which should not be typical (in one large cloud production environment, rates of between 10k and 50k are typical, where the application overhead is expected to be closer to 1%).</p>
<p>For comparison, <a href="/docs/linux/man/1-strace/">strace</a>(1) in its current ptrace-based implementation (which it has had for decades) runs the same geteuid() workload 102x slower (that's one hundred and two times slower).</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name. The bcc version provides different command line options, and translates the syscall IDs to their syscall names.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-strace/">strace</a>(1)</p>
