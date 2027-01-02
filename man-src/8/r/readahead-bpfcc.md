---
title: "readahead-bpfcc(8)"
name: "readahead-bpfcc"
section: "8"
letter: "r"
url: "/docs/linux/man/8-readahead-bpfcc/"
description: "readahead – Show performance of read-ahead cache"
---

<p>readahead – Show performance of read-ahead cache</p> <h2>SYNOPSIS</h2>
<pre><code>readahead [-d DURATION]</code></pre><h2>DESCRIPTION</h2>
<p>The tool shows the performance of read-ahead caching on the system under a given load to investigate any caching issues. It shows a count of unused pages in the cache and also prints a histogram showing how long they have remained there.</p>
<p>This tool traces the <b>__do_page_cache_readahead()</b> kernel function to track entry and exit in the readahead mechanism in the kernel and then uses <b>__page_cache_alloc()</b> and <b>mark_page_accessed()</b> functions to calculate the age of the page in the cache as well as see how many are left unaccessed.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h3>NOTE ON KPROBES USAGE</h3>
<p>Since the tool uses Kprobes, depending on your linux kernel's compilation, these functions may be inlined and hence not available for Kprobes. To see whether you have the functions available, check <b>vmlinux</b> source and binary to confirm whether inlining is happening or not. You can also check <b>/proc/kallsyms</b> on the host and verify if the target functions are present there before using this.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF, bcc</p> <h2>OPTIONS</h2>
<p>-h Print usage message</p>
<dl> 
<dt>-d DURATION</dt> 
<dd>Trace the read-ahead caching system for DURATION seconds</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace for 30 seconds and show histogram of page age (ms) in read-ahead cache along with unused page count:</dt> 
<dd># <b>readahead -d 30</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>The kernel functions instrumented by this program could be high-frequency depending on the profile of the application (for example sequential IO). We advise the users to measure and monitor the overhead before leaving this turned on in production environments.</p> <h2>SOURCE</h2>
<p>This originated as a bpftrace tool from the book &quot;BPF Performance Tools&quot;, published by Addison Wesley (2019):</p>
<dl> 
 
<dd>http://www.brendangregg.com/bpf-performance-tools-book.html</dd>
</dl>
<p>See the book for more documentation on this tool.</p>
<p>This version is in the BCC repository:</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Suchakra Sharma</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-readahead/">readahead</a>(2), <a href="/docs/linux/man/2-madvise/">madvise</a>(2)</p>
