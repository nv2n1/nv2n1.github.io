---
title: "deadlock-bpfcc(8)"
name: "deadlock-bpfcc"
section: "8"
letter: "d"
url: "/docs/linux/man/8-deadlock-bpfcc/"
description: "deadlock – Find potential deadlocks (lock order inversions) in a running program."
---

<p>deadlock – Find potential deadlocks (lock order inversions) in a running program.</p> <h2>SYNOPSIS</h2>
<pre><code>deadlock [-h] [--binary BINARY] [--dump-graph DUMP_GRAPH] [--verbose] [--lock-symbols LOCK_SYMBOLS] [--unlock-symbols UNLOCK_SYMBOLS] pid</code></pre><h2>DESCRIPTION</h2>
<p>deadlock finds potential deadlocks in a running process. The program attaches uprobes on `pthread_mutex_lock` and `pthread_mutex_unlock` by default to build a mutex wait directed graph, and then looks for a cycle in this graph. This graph has the following properties:</p>
<p>- Nodes in the graph represent mutexes.</p>
<p>- Edge (A, B) exists if there exists some thread T where lock(A) was called and lock(B) was called before unlock(A) was called.</p>
<p>If there is a cycle in this graph, this indicates that there is a lock order inversion (potential deadlock). If the program finds a lock order inversion, the program will dump the cycle of mutexes, dump the stack traces where each mutex was acquired, and then exit.</p>
<p>This program can only find potential deadlocks that occur while the program is tracing the process. It cannot find deadlocks that may have occurred before the program was attached to the process.</p>
<p>This tool does not work for shared mutexes or recursive mutexes.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>show this help message and exit</dd> 
<dt>--binary BINARY</dt> 
<dd>If set, trace the mutexes from the binary at this path. For statically-linked binaries, this argument is not required. For dynamically-linked binaries, this argument is required and should be the path of the pthread library the binary is using. Example: /lib/x86_64-linux-gnu/libpthread.so.0</dd> 
<dt>--dump-graph DUMP_GRAPH</dt> 
<dd>If set, this will dump the mutex graph to the specified file.</dd> 
<dt>--verbose</dt> 
<dd>Print statistics about the mutex wait graph.</dd> 
<dt>--lock-symbols LOCK_SYMBOLS</dt> 
<dd>Comma-separated list of lock symbols to trace. Default is pthread_mutex_lock. These symbols cannot be inlined in the binary.</dd> 
<dt>--unlock-symbols UNLOCK_SYMBOLS</dt> 
<dd>Comma-separated list of unlock symbols to trace. Default is pthread_mutex_unlock. These symbols cannot be inlined in the binary.</dd> 
<dt>-t THREADS, --threads THREADS</dt> 
<dd>Specifies the maximum number of threads to trace. default 65536. Note. 40 bytes per thread.</dd> 
<dt>-e EDGES, --edges EDGES</dt> 
<dd>Specifies the maximum number of edge cases that can be recorded. default 65536. Note. 88 bytes per edge case.</dd> 
<dt>pid</dt> 
<dd>Pid to trace</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Find potential deadlocks in PID 181. The --binary argument is not needed for statically-linked binaries.</dt> 
<dd># <b>deadlock 181</b></dd> 
<dt>Find potential deadlocks in PID 181. If the process was created from a dynamically-linked executable, the --binary argument is required and must be the path of the pthread library:</dt> 
<dd># <b>deadlock 181 --binary /lib/x86_64-linux-gnu/libpthread.so.0</b></dd> 
<dt>Find potential deadlocks in PID 181. If the process was created from a statically-linked executable, optionally pass the location of the binary. On older kernels without https://lkml.org/lkml/2017/1/13/585, binaries that contain `:` in the path cannot be attached with uprobes. As a workaround, we can create a symlink to the binary, and provide the symlink name instead with the `--binary` option:</dt> 
<dd># <b>deadlock 181 --binary /usr/local/bin/lockinversion</b></dd> 
<dt>Find potential deadlocks in PID 181 and dump the mutex wait graph to a file:</dt> 
<dd># <b>deadlock 181 --dump-graph graph.json</b></dd> 
<dt>Find potential deadlocks in PID 181 and print mutex wait graph statistics:</dt> 
<dd># <b>deadlock 181 --verbose</b></dd> 
<dt>Find potential deadlocks in PID 181 with custom mutexes:</dt> 
<dd># <b>deadlock 181</b> <b>--lock-symbols custom_mutex1_lock,custom_mutex2_lock</b> <b>--unlock_symbols custom_mutex1_unlock,custom_mutex2_unlock</b></dd>
</dl> <h2>OUTPUT</h2>
<p>This program does not output any fields. Rather, it will keep running until it finds a potential deadlock, or the user hits Ctrl-C. If the program finds a potential deadlock, it will output the stack traces and lock order inversion in the following format and exit:</p>
<dl> 
<dt>Potential Deadlock Detected!</dt> 
 
<dt>Cycle in lock order graph: Mutex M0 =&gt; Mutex M1 =&gt; Mutex M0</dt> 
 
<dt>Mutex M1 acquired here while holding Mutex M0 in Thread T:</dt> 
<dd><b>[stack trace]</b></dd> 
<dt>Mutex M0 previously acquired by the same Thread T here:</dt> 
<dd><b>[stack trace]</b></dd> 
<dt>Mutex M0 acquired here while holding Mutex M1 in Thread S:</dt> 
<dd><b>[stack trace]</b></dd> 
<dt>Mutex M1 previously acquired by the same Thread S here:</dt> 
<dd><b>[stack trace]</b></dd> 
<dt>Thread T created by Thread R here:</dt> 
<dd><b>[stack trace]</b></dd> 
<dt>Thread S created by Thread Q here:</dt> 
<dd><b>[stack trace]</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces all mutex lock and unlock events and all thread creation events on the traced process. The overhead of this can be high if the process has many threads and mutexes. You should only run this on a process where the slowdown is acceptable.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Kenny Yu</p>
