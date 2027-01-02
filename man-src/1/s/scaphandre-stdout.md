---
title: "scaphandre-stdout(1)"
name: "scaphandre-stdout"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scaphandre-stdout/"
description: "scaphandre stdout – Write the metrics to the terminal"
---

<p>scaphandre stdout – Write the metrics to the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>scaphandre stdout [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Write the metrics to the terminal</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--timeout</b> &lt;TIMEOUT&gt;</dt> 
<dd>Maximum time spent measuring, in seconds. If negative, runs forever [default: 10]</dd> 
<dt><b>-s</b>, <b>--step</b> &lt;SECONDS&gt;</dt> 
<dd>Interval between two measurements, in seconds [default: 2]</dd> 
<dt><b>-p</b>, <b>--processes</b> &lt;PROCESSES&gt;</dt> 
<dd>Maximum number of processes to display [default: 5]</dd> 
<dt><b>-r</b>, <b>--regex-filter</b> &lt;REGEX_FILTER&gt;</dt> 
<dd>Filter processes based on regular expressions (example: 'scaph\\w\\w.e')</dd> 
<dt><b>--containers</b></dt> 
<dd>Monitor and apply labels for processes running as containers</dd> 
<dt><b>-q</b>, <b>--qemu</b></dt> 
<dd>Apply labels to metrics of processes looking like a Qemu/KVM virtual machine</dd> 
<dt><b>--raw-metrics</b></dt> 
<dd>Display metrics with their names</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd>
</dl>
