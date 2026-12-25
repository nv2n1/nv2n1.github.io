---
title: "nvme-solidigm-latency-tracking-log(1)"
name: "nvme-solidigm-latency-tracking-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-latency-tracking-log/"
description: "nvme-solidigm-latency-tracking-log – Enable/Retrieve Latency tracking Log"
---

<p>nvme-solidigm-latency-tracking-log – Enable/Retrieve Latency tracking Log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm latency-tracking-log &lt;device&gt; [--enable | -e] [--disable | -d]
                                              [--read | -r] [--write | -w]
                                              [--type &lt;value&gt; | -t &lt;value&gt;]
                                              [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Enables, disables, or retrieves the Solidigm latency tracking log for the given NVMe device. This log provides detailed information about I/O latencies.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-e, --enable</p>
<p>Enable latency tracking before retrieving the log.</p>
<p>-d, --disable</p>
<p>Disable latency tracking after retrieving the log.</p>
<p>-r, --read</p>
<p>Retrieve read latency statistics (default if neither --read nor --write is specified).</p>
<p>-w, --write</p>
<p>Retrieve write latency statistics.</p>
<p>-t &lt;value&gt;, --type &lt;value&gt;</p>
<p>Specify the log type to retrieve. Valid values depend on the device’s capabilities.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Enable latency tracking and retrieve the read latency log:</p> <pre># nvme solidigm latency-tracking-log /dev/nvme0 --enable --read</pre> 
<p>•Retrieve the write latency log in JSON format:</p> <pre># nvme solidigm latency-tracking-log /dev/nvme0 --write -o json</pre> 
<p>•Disable latency tracking after retrieving the log:</p> <pre># nvme solidigm latency-tracking-log /dev/nvme0 --disable</pre> 
<p>•Specify a log type when retrieving latency statistics:</p> <pre># nvme solidigm latency-tracking-log /dev/nvme0 --type 1 --read</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
