---
title: "ssllatency.bt(8)"
name: "ssllatency-bt"
section: "8"
letter: "s"
url: "/docs/linux/man/8-ssllatency-bt/"
description: "ssllatency.bt – Show SSL/TLS handshake latency histogram. Uses bpftrace/eBPF."
---

<p>ssllatency.bt – Show SSL/TLS handshake latency histogram. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>ssllatency.bt</code></pre><h2>DESCRIPTION</h2>
<p>ssllatency shows latency distribution for OpenSSL handshake functions. This is useful for performance analysis with different crypto cipher suite, async SSL acceleration by CPU or offload device, etc.</p>
<p>This tool works by dynamic tracing the uprobes in OpenSSL and related crypto libs, and may need updating to match future changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace SSL/TLS handshake latency, and print a histogram on Ctrl-C:</dt> 
<dd># <b>ssllatency.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>0th</dt> 
<dd>A function name is shown in &quot;@hist[...]&quot; followed by latency histogram and &quot;@stat[...]&quot; followed by total call count, average, total latency in microseconds. Non-zero failed calls are traced separately (in &quot;@histF[]&quot; and &quot;@statF[]&quot;) for some functions.</dd> 
<dt>1st, 2nd</dt> 
<dd>This is a range of latency, in microseconds (shown in &quot;[...)&quot; set notation).</dd> 
<dt>3rd</dt> 
<dd>A column showing the count of operations in this range.</dd> 
<dt>4th</dt> 
<dd>This is an ASCII histogram representing the count column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>SSL/TLS handshake usually contains network latency and the traced crypto functions are CPU intensive tasks, so call frequency should be low and the overhead of this tool is expected to be negligible.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>There is a bcc tool sslsniff that can show SSL/TLS handshake event latency before sniffing the plaintext in SSL_read/write. This tool provides more detailed crypto latency distribution during the handshake event.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Tao Xu</p> <h2>SEE ALSO</h2>
<p>sslsnoop.bt(8)</p>
