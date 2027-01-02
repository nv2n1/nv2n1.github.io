---
title: "binder-list(1)"
name: "binder-list"
section: "1"
letter: "b"
url: "/docs/linux/man/1-binder-list/"
description: "binder-list – list binder services"
---

<p>binder-list – list binder services</p> <h2>SYNOPSIS</h2>
<pre><code>binder-list [OPTION...] [SERVICE]</code></pre><h2>DESCRIPTION</h2>
<p><b>binder-list</b> queries the service manager on a binder device and prints the names of registered services. If <i>SERVICE</i> is given, only information for that service is shown.</p>
<p>By default, the query is performed synchronously; <b>--async</b> makes it asynchronous.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--device</b>=<i>DEVICE</i></dt> 
<dd>Binder device (default: <i>/dev/hwbinder</i>).</dd> 
<dt><b>-a</b>, <b>--async</b></dt> 
<dd>Perform the service lookup asynchronously.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress non‑error messages.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options.</dd>
</dl> <h2>EXAMPLE</h2>
<p>List all services on the default hardware binder device:</p>
<p> <br/> binder-list</p>
<p>Check for a specific service on the framework binder:</p>
<p> <br/> binder-list -d /dev/binder android.hardware.sensors@1.0::ISensors/default</p> <h2>SEE ALSO</h2>
<p><b>binder-call</b>(1), <b>binder-ping</b>(1), <b>binder-bridge</b>(1)</p>
<p>Project repository: <i>https://github.com/mer-hybris/libgbinder</i></p>
