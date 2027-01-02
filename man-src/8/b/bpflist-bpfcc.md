---
title: "bpflist-bpfcc(8)"
name: "bpflist-bpfcc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bpflist-bpfcc/"
description: "bpflist – Display processes currently using BPF programs and maps."
---

<p>bpflist – Display processes currently using BPF programs and maps.</p> <h2>SYNOPSIS</h2>
<pre><code>bpflist [-v]</code></pre><h2>DESCRIPTION</h2>
<p>This tool displays processes currently using BPF programs and maps, and optionally also kprobes and uprobes on the system. This is useful to understand which BPF programs are loaded on the system.</p>
<p>Currently, for lack of a better alternative, this tool pipes into 'ls' and parses its output to snoop for BPF file descriptors in all running processes. In the future, when BPF accounting is provided by the kernel, this tool should use these accounting features.</p>
<p>Only the root user can use this tool, because it accesses debugfs.</p> <h2>REQUIREMENTS</h2>
<p>bcc, debugfs</p> <h2>OPTIONS</h2>
<p>-h Print usage message.</p>
<dl> 
<dt>-v</dt> 
<dd>Count kprobes and uprobes as well as BPF programs. Repeating verbose mode twice also prints the kprobe and uprobe definitions in addition to counting them.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Display processes currently using BPF programs:</dt> 
<dd># <b>bpflist</b></dd> 
<dt>Also count kprobes and uprobes:</dt> 
<dd># <b>bpflist -v</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>COMM</dt> 
<dd>Process comm.</dd> 
<dt>TYPE</dt> 
<dd>The type of the data displayed: BPF program, BPF map, kprobe, or uprobe.</dd> 
<dt>COUNT</dt> 
<dd>The number of items of this type that belong to the specified process.</dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p>
