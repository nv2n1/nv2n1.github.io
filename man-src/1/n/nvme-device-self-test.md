---
title: "nvme-device-self-test(1)"
name: "nvme-device-self-test"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-device-self-test/"
description: "nvme-device-self-test – Perform the necessary tests to observe the performance and the parameters"
---

<p>nvme-device-self-test – Perform the necessary tests to observe the performance and the parameters</p> <h2>SYNOPSIS</h2>
<pre><code>nvme device-self-test &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                        [--self-test-code=&lt;NUM&gt; | -s &lt;NUM&gt;] [--wait | -w]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Initiates the required test based on the user input.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the corresponding test is initiated.</p>
<p>The results of this test can be queried via <i>nvme self-test-log &lt;device&gt;</i>.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Indicate the namespace in which the device self-test has to be carried out</p>
<p>-s &lt;NUM&gt;, --self-test-code=&lt;NUM&gt;</p>
<p>This field specifies the action taken by the device self-test command : 0h: Show current state of device self-test operation 1h: Start a short device self-test operation 2h: Start a extended device self-test operation eh: Start a vendor specific device self-test operation fh: Abort the device self-test operation Default is 0h.</p>
<p>-w, --wait</p>
<p>Wait for the device self test to complete before exiting The device self-test is aborted by SIGINT signal interrupt for the wait The option is ignored if the abort self-test code option specified.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•Start a short device self-test in the namespace-id 1:</p> <pre># nvme device-self-test /dev/nvme0 -n 1 -s 1</pre> 
<p>•Abort the device self-test operation in the namespace-id 1:</p> <pre># nvme device-self-test /dev/nvme0 -n 1 -s 0xf</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
