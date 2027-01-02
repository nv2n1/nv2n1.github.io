---
title: "scaphandre(1)"
name: "scaphandre"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scaphandre/"
description: "scaphandre – Extensible metrology agent for electricity consumption related metrics"
---

<p>scaphandre – Extensible metrology agent for electricity consumption related metrics</p> <h2>SYNOPSIS</h2>
<pre><code>scaphandre [OPTIONS] &lt;COMMAND&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Extensible metrology agent for electricity consumption related metrics</p> <h3>Commands:</h3>
<dl> 
<dt>stdout</dt> 
<dd>Write the metrics to the terminal</dd> 
<dt>json</dt> 
<dd>Write the metrics in the JSON format to a file or to stdout</dd> 
<dt>prometheus</dt> 
<dd>Expose the metrics to a Prometheus HTTP endpoint</dd> 
<dt>qemu</dt> 
<dd>Watch all Qemu-KVM virtual machines running on the host and expose the metrics of each of them in a dedicated folder</dd> 
<dt>prometheus-push</dt> 
<dd>Push metrics to Prometheus Push Gateway</dd> 
<dt>help</dt> 
<dd>Print this message or the help of the given subcommand(s)</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-v</b>...</p>
<dl> 
 
<dd>Increase the verbosity level</dd>
</dl>
<p><b>--no-header</b></p>
<dl> 
 
<dd>Don't print the header to the standard output</dd>
</dl>
<p><b>--vm</b></p>
<dl> 
 
<dd>Tell Scaphandre that it's running in a virtual machine. You should have another instance of Scaphandre running on the hypervisor (see docs)</dd>
</dl>
<p><b>-s</b>, <b>--sensor</b> &lt;SENSOR&gt;</p>
<dl> 
 
<dd>The sensor module to use to gather the energy consumption metrics</dd>
</dl>
<p><b>--sensor-buffer-per-domain-max-kb</b> &lt;SENSOR_BUFFER_PER_DOMAIN_MAX_KB&gt;</p>
<dl> 
 
<dd>Maximum memory size allowed, in KiloBytes, for storing energy consumption of each **domain**. Only available for the RAPL sensor (on Linux) [default: 1]</dd>
</dl>
<p><b>--sensor-buffer-per-socket-max-kb</b> &lt;SENSOR_BUFFER_PER_SOCKET_MAX_KB&gt;</p>
<dl> 
 
<dd>Maximum memory size allowed, in KiloBytes, for storing energy consumption of each **socket**. Only available for the RAPL sensor (on Linux) [default: 1]</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Print version</dd>
</dl>
