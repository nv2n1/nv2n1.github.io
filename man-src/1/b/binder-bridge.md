---
title: "binder-bridge(1)"
name: "binder-bridge"
section: "1"
letter: "b"
url: "/docs/linux/man/1-binder-bridge/"
description: "binder-bridge – forward binder transactions between two devices"
---

<p>binder-bridge – forward binder transactions between two devices</p> <h2>SYNOPSIS</h2>
<pre><code>binder-bridge [OPTION...] SRC DST NAME [IFACES...]</code></pre><h2>DESCRIPTION</h2>
<p><b>binder-bridge</b> connects two binder devices, forwarding service calls from the source device <i>SRC</i> to the destination device <i>DST</i> for the service registered as <i>NAME</i>.</p>
<p>Optional <i>IFACES</i> arguments specify interface names; they are required for direct-name services (e.g., AIDL).</p>
<p>The <b>--source</b> option allows advertising a different name on the source side.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--source</b>=<i>NAME</i></dt> 
<dd>Register <i>NAME</i> on the source device instead of the supplied <i>NAME</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress non‑error messages.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Forward the sensors service between two binder devices:</p>
<p> <br/> binder-bridge /dev/binder /dev/hwbinder android.hardware.sensors@1.0::ISensors/default</p> <h2>SEE ALSO</h2>
<p><b>binder-call</b>(1), <b>binder-list</b>(1), <b>binder-ping</b>(1)</p>
<p>Project repository: <i>https://github.com/mer-hybris/libgbinder</i></p>
