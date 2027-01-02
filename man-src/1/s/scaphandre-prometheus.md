---
title: "scaphandre-prometheus(1)"
name: "scaphandre-prometheus"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scaphandre-prometheus/"
description: "scaphandre prometheus – Expose the metrics to a Prometheus HTTP endpoint"
---

<p>scaphandre prometheus – Expose the metrics to a Prometheus HTTP endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>scaphandre prometheus [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Expose the metrics to a Prometheus HTTP endpoint</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--address</b> &lt;ADDRESS&gt;</dt> 
<dd>IP address (v4 or v6) of the metrics endpoint for Prometheus [default: 0.0.0.0]</dd> 
<dt><b>-p</b>, <b>--port</b> &lt;PORT&gt;</dt> 
<dd>TCP port of the metrics endpoint for Prometheus [default: 8080]</dd> 
<dt><b>-s</b>, <b>--suffix</b> &lt;SUFFIX&gt;</dt> 
<dd>[default: metrics]</dd> 
<dt><b>--qemu</b></dt> 
<dd>Apply labels to metrics of processes that look like a Qemu/KVM virtual machine</dd> 
<dt><b>--containers</b></dt> 
<dd>Apply labels to metrics of processes running as containers</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd>
</dl>
