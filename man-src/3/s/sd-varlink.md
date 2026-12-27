---
title: "sd-varlink(3)"
name: "sd-varlink"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd-varlink/"
description: "sd-varlink – APIs for Varlink IPC"
---

<p>sd-varlink – APIs for Varlink IPC</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-varlink.h&gt;</code></pre><p>pkg-config --cflags --libs libsystemd</p><h2>DESCRIPTION</h2>
<p>sd-varlink.h is part of <b>libsystemd</b>(3) and provides APIs for implementing Varlink IPC clients and services. See <b>https://varlink.org/</b> for more information about Varlink IPC.</p>
<p>Varlink IPC uses <b>JSON</b>[1] as marshalling format. The sd-varlink API relies on the <b>sd-json</b>(3) API for JSON serialization, deserialization and manipulation.</p>
<p>Canonical encoding rules: sd-varlink omits the &quot;&quot;parameters&quot;&quot; member on the wire in replies, errors, and notifications when there are no parameters to transmit. This reduces message size and avoids ambiguity. Receivers must be tolerant and accept any of the following encodings for the absence of parameters: an omitted &quot;&quot;parameters&quot;&quot; key (preferred), a JSON &quot;null&quot; value, or an empty object &quot;{}&quot;. When decoding, sd-varlink treats JSON &quot;null&quot; as if the member was omitted.</p>
<p>The <b><a href="/docs/linux/man/1-varlinkctl/">varlinkctl</a></b>(1) tool makes the functionality implemented by sd-varlink available from the command line.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>DIRECTORIES</h2>
<p>/usr/lib/systemd/varlink-bridges/</p>
<p>When <b>sd_varlink_connect_url()</b> encounters a URL with a scheme that is not natively supported, it looks for a bridge helper binary named after the URL scheme in this directory. The binary is invoked the same way as &quot;exec:&quot; binaries but with the full URL passed as the first command line argument.</p><p>For example, if <b>varlinkctl introspect https://example.com/ws/sockets/io.systemd.Hostname</b> is called, <b>varlinkctl</b> will look for an executable /usr/lib/systemd/varlink-bridges/https and invoke it with &quot;https://example.com/ws/sockets/io.systemd.Hostname&quot; as its only argument.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd-json</b>(3), <b><a href="/docs/linux/man/1-varlinkctl/">varlinkctl</a></b>(1), <b>sd-bus</b>(3), <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>JSON</dd>
</dl>
<p>https://json.org/</p>
