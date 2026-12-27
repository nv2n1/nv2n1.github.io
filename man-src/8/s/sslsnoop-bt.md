---
title: "sslsnoop.bt(8)"
name: "sslsnoop-bt"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sslsnoop-bt/"
description: "sslsnoop.bt – Show SSL/TLS handshake events. Uses bpftrace/eBPF."
---

<p>sslsnoop.bt – Show SSL/TLS handshake events. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>sslsnoop.bt</code></pre><h2>DESCRIPTION</h2>
<p>sslsnoop traces OpenSSL handshake functions, and shows latency and return value. This can be used to analyze SSL/TLS performance.</p>
<p>This tool works by dynamic tracing the uprobes in OpenSSL and related crypto libs, and may need updating to match future changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace SSL/TLS handshake events, printing per-line summaries:</dt> 
<dd># <b>sslsnoop.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(us)</dt> 
<dd>Time of the call completion, in microseconds since program start.</dd> 
<dt>TID</dt> 
<dd>Thread ID.</dd> 
<dt>COMM</dt> 
<dd>Process name.</dd> 
<dt>LAT(us)</dt> 
<dd>Latency of the call, in microseconds.</dd> 
<dt>RET</dt> 
<dd>Return value of the call.</dd> 
<dt>FUNC</dt> 
<dd>Function name.</dd>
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
<p>biosnoop.bt(8)</p>
