---
title: "nvme-virtium-save-smart-to-vtview-log(1)"
name: "nvme-virtium-save-smart-to-vtview-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-virtium-save-smart-to-vtview-log/"
description: "nvme-virtium-save-smart-to-vtview-log – Periodically save smart attributes into a log file (csv format)."
---

<p>nvme-virtium-save-smart-to-vtview-log – Periodically save smart attributes into a log file (csv format).</p> <h2>SYNOPSIS</h2>
<pre><code>nvme virtium save-smart-to-vtview-log &lt;device&gt; [--run-time=&lt;NUM&gt; | -r &lt;NUM&gt;]
                        [--freq=&lt;NUM&gt; | -f &lt;NUM&gt;]
                        [--output-file=&lt;FILE&gt; | -o &lt;FILE&gt;]
                        [--test-name=&lt;NAME&gt; | -n &lt;NAME&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command automates the process of collecting SMART data periodically and saving the data in a ready-to-analyze format. Each entry is saved with timestamp and in csv format. Users can use excel to analyze the data. Some examples of use cases are collecting SMART data for temperature characterization, data to calculate endurance, or collecting SMART data during a test or during normal operation.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the command generates a log file, which contains an entry for identify device (current features &amp; settings) and periodic entries of SMART data.</p>
<p>This command runs for the time specified by the option &lt;run-time&gt;, and collects SMART data at the frequency specified by the option &lt;freq&gt;. If the output file name is not specified, this command will generate a file name that include model string and serial number of the device.</p>
<p>If the test-name option is specified, it will be recorded in the log file and be used as part of the log file name.</p> <h2>OPTIONS</h2>
<p>-r &lt;NUM&gt;, --run-time=&lt;NUM&gt;</p>
<p>(optional) Number of hours to log data (default = 20 hours)</p>
<p>-f &lt;NUM&gt;, --freq=&lt;NUM&gt;</p>
<p>(optional) How often you want to log SMART data (0.25 = 15', 0.5 = 30', 1 = 1 hour, 2 = 2 hours, etc.). Default = 10 hours.</p>
<p>-o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>(optional) Name of the log file (give it a name that easy for you to remember what the test is). You can leave it blank too, the file name will be generated as &lt;model string&gt;-&lt;serial number&gt;-&lt;test name&gt;.txt.</p>
<p>-n &lt;NAME&gt;, --test-name=&lt;NAME&gt;</p>
<p>(optional) Name of the test you are doing. We use this string as part of the name of the log file.</p> <h2>EXAMPLES</h2>
<p>•Temperature characterization:</p> <pre># nvme virtium save-smart-to-vtview-log /dev/yourDevice --run-time=100 --record-frequency=0.25 --test-name=burn-in-at-(-40)</pre> 
<p>•Endurance testing:</p> <pre># nvme virtium save-smart-to-vtview-log /dev/yourDevice --run-time=100 --record-frequency=1 --test-name=Endurance-test-JEDEG-219-workload</pre> 
<p>•Just logging: Default logging is run for 20 hours and log every 10 hours.</p> <pre># nvme virtium save-smart-to-vtview-log /dev/yourDevice</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
