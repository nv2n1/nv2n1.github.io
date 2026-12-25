---
title: "nvme-self-test-log(1)"
name: "nvme-self-test-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-self-test-log/"
description: "nvme-self-test-log – Retrieve the log information initiated by device-self-test and display it"
---

<p>nvme-self-test-log – Retrieve the log information initiated by device-self-test and display it</p> <h2>SYNOPSIS</h2>
<pre><code>nvme self-test-log &lt;device&gt; [--log-entries=&lt;entries&gt; | -e &lt;entries&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the log pages from an NVMe device corresponding to the requested self-test by the user and provides 20-most recent result returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned log structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer or the json format.</p>
<p>By default the log is printed out in the normal readable format.</p> <h2>OPTION</h2>
<p>-e &lt;entries&gt;, --log-entries=&lt;entries&gt;</p>
<p>Specifies how many DST log entries the program should request from the device. This must be at least one, and shouldn’t exceed the 20 entries. Defaults to 20 DST log entries.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Get the self-test-log and print it in a human readable format:</p> <pre># nvme self-test-log /dev/nvme0</pre> 
<p>•Print the raw output to a file:</p> <pre># nvme self-test-log /dev/nvme0 -o &quot;binary&quot;</pre> 
<p>•Get the self-test-log and print it in a json format:</p> <pre># nvme self-test-log /dev/nvme0 -o &quot;json&quot;</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
