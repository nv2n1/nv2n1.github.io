---
title: "sslsniff-bpfcc(8)"
name: "sslsniff-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sslsniff-bpfcc/"
description: "sslsniff – Print data passed to OpenSSL, GnuTLS or NSS. Uses Linux eBPF/bcc."
---

<p>sslsniff – Print data passed to OpenSSL, GnuTLS or NSS. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>sslsniff [-h] [-p PID] [-u UID] [-x] [-c COMM] [-o] [-g] [-n] [-d] [--hexdump] [--max-buffer-size SIZE] [-l] [--handshake] [--extra-lib EXTRA_LIB]</code></pre><h2>DESCRIPTION</h2>
<p>sslsniff prints data sent to write/send and read/recv functions of OpenSSL, GnuTLS and NSS, allowing us to read plain text content before encryption (when writing) and after decryption (when reading).</p>
<p>This works reading the second parameter of both functions (*buf).</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace only functions in this process PID.</dd> 
<dt>-u UID</dt> 
<dd>Trace only calls made by this UID.</dd> 
<dt>-x</dt> 
<dd>Show extra fields: UID and TID.</dd> 
<dt>-c COMM</dt> 
<dd>Show only processes that match this COMM exactly.</dd> 
<dt>-o, --no-openssl</dt> 
<dd>Do not trace OpenSSL functions.</dd> 
<dt>-g, --no-gnutls</dt> 
<dd>Do not trace GnuTLS functions.</dd> 
<dt>-n, --no-nss</dt> 
<dd>Do not trace GnuTLS functions.</dd> 
<dt>--hexdump</dt> 
<dd>Show data as hexdump instead of trying to decode it as UTF-8</dd> 
<dt>--max-buffer-size SIZE</dt> 
<dd>Sets maximum buffer size of intercepted data. Longer values would be truncated. Default value is 8 Kib, maximum possible value is a bit less than 32 Kib.</dd> 
<dt>-l, --latency</dt> 
<dd>Show function latency in ms.</dd> 
<dt>--handshake</dt> 
<dd>Show handshake latency, enabled only if latency option is on.</dd> 
<dt>--extra-lib EXTRA_LIB</dt> 
<dd>Consist type of the library and library path separated by colon. Supported library types are: openssl, gnutls, nss. Can be specified multiple times.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Print all calls to SSL write/send and read/recv system-wide:</dt> 
<dd># <b>sslsniff</b></dd> 
<dt>Print only OpenSSL calls issued by user with UID 1000</dt> 
<dd># <b>sslsniff -u 1000 --no-nss --no-gnutls</b></dd> 
<dt>Print SSL handshake event and latency for all traced functions:</dt> 
<dd># <b>sslsniff -l --handshake</b></dd> 
<dt>Print only calls to OpenSSL from /some/path/libssl.so</dt> 
<dd><b>sslsniff --no-openssl --no-gnutls --no-nss --extra-lib</b> <b>openssl:/some/path/libssl.so</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>FUNC</dt> 
<dd>Which function is being called (write/send or read/recv)</dd> 
<dt>TIME</dt> 
<dd>Time of the command, in seconds.</dd> 
<dt>COMM</dt> 
<dd>Entered command.</dd> 
<dt>PID</dt> 
<dd>Process ID calling SSL.</dd> 
<dt>LEN</dt> 
<dd>Bytes written or read by SSL functions.</dd> 
<dt>UID</dt> 
<dd>UID of the process, displayed only if launched with -x.</dd> 
<dt>TID</dt> 
<dd>Thread ID, displayed only if launched with -x.</dd> 
<dt>LAT(ms)</dt> 
<dd>Function latency in ms.</dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHORS</h2>
<p>Adrian Lopez and Mark Drayton</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-trace/">trace</a>(8)</p>
