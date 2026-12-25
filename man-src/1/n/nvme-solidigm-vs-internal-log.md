---
title: "nvme-solidigm-vs-internal-log(1)"
name: "nvme-solidigm-vs-internal-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-vs-internal-log/"
description: "nvme-solidigm-vs-internal-log – Retrieve Debug log binaries"
---

<p>nvme-solidigm-vs-internal-log – Retrieve Debug log binaries</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm vs-internal-log &lt;device&gt; [--log-type=&lt;type&gt; | -t &lt;type&gt;]
                                          [--output-dir=&lt;dir&gt; | -d &lt;dir&gt;]
                                          [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, retrieves the Solidigm vendor-specific internal debug log binaries and saves them to the specified output directory.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-t &lt;type&gt;, --log-type=&lt;type&gt;</p>
<p>Specify the type of log to retrieve. Valid options are ALL, CIT, HIT, NLOG, ASSERT, EVENT, and EXTENDED. Defaults to ALL. The EXTENDED option generates logs that may take longer time or affect drive performance, but provides more comprehensive debugging information.</p>
<p>-d &lt;dir&gt;, --output-dir=&lt;dir&gt;</p>
<p>Specify the output directory for the log files. Defaults to the current working directory.</p>
<p>-v, --verbose</p>
<p>Enable verbose output for additional information during the log retrieval process.</p> <h2>EXAMPLES</h2>
<p>•Retrieve all internal logs and save them to the current directory:</p> <pre># nvme solidigm vs-internal-log /dev/nvme0</pre> 
<p>•Retrieve a specific log type and save it to a custom directory:</p> <pre># nvme solidigm vs-internal-log /dev/nvme0 -t NLOG -d /tmp/logs</pre> 
<p>•Retrieve logs with verbose output:</p> <pre># nvme solidigm vs-internal-log /dev/nvme0 -v</pre> 
<p>•Retrieve extended logs:</p> <pre># nvme solidigm vs-internal-log /dev/nvme0 -t EXTENDED</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
