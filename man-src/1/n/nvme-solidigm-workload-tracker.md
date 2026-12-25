---
title: "nvme-solidigm-workload-tracker(1)"
name: "nvme-solidigm-workload-tracker"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-workload-tracker/"
description: "nvme-solidigm-workload-tracker – Real-time capture of Workload Tracker samples"
---

<p>nvme-solidigm-workload-tracker – Real-time capture of Workload Tracker samples</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm workload-tracker &lt;device&gt; [--uuid-index=&lt;id&gt; | -U &lt;id&gt;]
                                      [--enable | -e] [--disable | -d]
                                      [--sample-time=&lt;time&gt; | -s &lt;time&gt;]
                                      [--type=&lt;type&gt; | -t &lt;type&gt;]
                                      [--run-time=&lt;seconds&gt; | -r &lt;seconds&gt;]
                                      [--flush-freq=&lt;count&gt; | -f &lt;count&gt;]
                                      [--wall-clock | -w]
                                      [--trigger-field=&lt;field&gt; | -T &lt;field&gt;]
                                      [--trigger-threshold=&lt;value&gt; | -V &lt;value&gt;]
                                      [--trigger-on-delta | -D]
                                      [--trigger-on-latency | -L]
                                      [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Captures and displays real-time workload tracker samples for the given Solidigm NVMe device. This command allows for monitoring and analysis of the device’s workload characteristics.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-U &lt;id&gt;, --uuid-index=&lt;id&gt;</p>
<p>Specify the UUID index (0-127) for the command.</p>
<p>-e, --enable</p>
<p>Enable the workload tracker before capturing samples.</p>
<p>-d, --disable</p>
<p>Disable the workload tracker after capturing samples.</p>
<p>-s &lt;time&gt;, --sample-time=&lt;time&gt;</p>
<p>Set the sample interval. Valid values are: default, 1ms, 5ms, 10ms, 50ms, 100ms, 500ms, 1s, 5s, 10s, 30s, 1m, 5m, 10m, 30m, 1h.</p>
<p>-t &lt;type&gt;, --type=&lt;type&gt;</p>
<p>Set the tracker type. Valid types are: Base, CmdQ, Pattern, RandSeq, Throttle, Power, Defrag.</p>
<p>-r &lt;seconds&gt;, --run-time=&lt;seconds&gt;</p>
<p>Limit runtime capture time in seconds.</p>
<p>-f &lt;count&gt;, --flush-freq=&lt;count&gt;</p>
<p>Number of samples (1 to 126) to wait before extracting data. Default is 100 samples.</p>
<p>-w, --wall-clock</p>
<p>Log current wall timestamp when entry was retrieved.</p>
<p>-T &lt;field&gt;, --trigger-field=&lt;field&gt;</p>
<p>Field name to stop trigger on.</p>
<p>-V &lt;value&gt;, --trigger-threshold=&lt;value&gt;</p>
<p>Field value to trigger stop sampling.</p>
<p>-D, --trigger-on-delta</p>
<p>Trigger on delta to stop sampling.</p>
<p>-L, --trigger-on-latency</p>
<p>Use latency tracker to trigger stop sampling.</p>
<p>-v, --verbose</p>
<p>Increase logging verbosity. Can be used multiple times.</p> <h2>EXAMPLES</h2>
<p>•Enable the workload tracker and capture samples:</p> <pre># nvme solidigm workload-tracker /dev/nvme0 --enable</pre> 
<p>•Capture workload tracker samples with a 1ms interval for 60 seconds:</p> <pre># nvme solidigm workload-tracker /dev/nvme0 --enable --sample-time=1ms --run-time=60</pre> 
<p>•Disable the workload tracker:</p> <pre># nvme solidigm workload-tracker /dev/nvme0 --disable</pre> 
<p>•Enable the workload tracker and capture samples with a specific sample time and type:</p> <pre># nvme solidigm workload-tracker /dev/nvme0 --enable --sample-time=1ms --type=Base</pre> 
<p>•Capture Power tracker samples with a 10-second interval for 5 minutes:</p> <pre># nvme solidigm workload-tracker /dev/nvme0 --enable --type=Power --sample-time=10s --run-time=300</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
