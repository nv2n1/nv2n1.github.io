---
title: "nvme-resv-notif-log(1)"
name: "nvme-resv-notif-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-resv-notif-log/"
description: "nvme-resv-notif-log – Send NVMe Reservation Notification log page request, return result and log"
---

<p>nvme-resv-notif-log – Send NVMe Reservation Notification log page request, return result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme resv-notif-log &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves NVMe Reservation Notification log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned Reservation Notification log structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Get the Reservation Notification log and print it in a human readable format:</p> <pre># nvme resv-notif-log /dev/nvme0</pre> 
<p>•Print the output in json format:</p> <pre># nvme resv-notif-log /dev/nvme0 -o json</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
