---
title: "nvme-pred-lat-event-agg-log(1)"
name: "nvme-pred-lat-event-agg-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-pred-lat-event-agg-log/"
description: "nvme-pred-lat-event-agg-log – Send Predictable Latency Event Aggregate Log Page request, returns result and log"
---

<p>nvme-pred-lat-event-agg-log – Send Predictable Latency Event Aggregate Log Page request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme pred-lat-event-agg-log &lt;device&gt;
                        [--log-entries=&lt;log_entries&gt; | -e &lt;log_entries&gt;]
                        [--rae | -r] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Predictable Latency Event Aggregate Log Page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned Predictable Latency Event Aggregate Log Page structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-e &lt;log_entries&gt;, --log-entries=&lt;log_entries&gt;</p>
<p>Retrieve the Predictable Latency Event Aggregate Log pending entries. This argument is mandatory and its success may depend on the device’s statistics to provide this log For More details see NVM Express 1.4 Spec. Section 5.14.1.11. The maximum number of log entries supported is 2044 for the device.</p>
<p>-r, --rae</p>
<p>Retain an Asynchronous Event.</p>
<p>-b, --raw-binary</p>
<p>Print the raw Predictable Latency Event Aggregate log buffer to stdout.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Print the Predictable Latency Event Aggregate Log page in a human readable format:</p> <pre># nvme pred-lat-event-agg-log /dev/nvme0</pre> 
<p>•Print the raw Predictable Latency Event Aggregate log to a file:</p> <pre># nvme pred-lat-event-agg-log /dev/nvme0 --raw-binary &gt; pred_lat_agg_log.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
