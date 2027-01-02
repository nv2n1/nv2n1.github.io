---
title: "binder-ping(1)"
name: "binder-ping"
section: "1"
letter: "b"
url: "/docs/linux/man/1-binder-ping/"
description: "binder-ping – check if a specific binder service is alive"
---

<p>binder-ping – check if a specific binder service is alive</p> <h2>SYNOPSIS</h2>
<pre><code>binder-ping [OPTION...] FQNAME</code></pre><h2>DESCRIPTION</h2>
<p><b>binder-ping</b> sends a ping transaction to the fully‑qualified binder service name <i>FQNAME</i> and reports whether the service is alive (responding). The argument <i>FQNAME</i> is mandatory; running the command without it shows the help message and exits.</p>
<p>This is a simple availability check and does not require any specific transaction data.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--device</b>=<i>DEVICE</i></dt> 
<dd>Binder device (default: <i>/dev/hwbinder</i>).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress non‑error messages.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Ping a single service:</p>
<p> <br/> binder-ping android.hardware.sensors@1.0::ISensors/default</p>
<p>Use a different binder device:</p>
<p> <br/> binder-ping -d /dev/binder some.service::Iface/default</p> <h2>SEE ALSO</h2>
<p><b>binder-call</b>(1), <b>binder-list</b>(1), <b>binder-bridge</b>(1)</p>
<p>Project repository: <i>https://github.com/mer-hybris/libgbinder</i></p>
