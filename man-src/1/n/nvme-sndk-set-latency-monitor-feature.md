---
title: "nvme-sndk-set-latency-monitor-feature(1)"
name: "nvme-sndk-set-latency-monitor-feature"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-set-latency-monitor-feature/"
description: "nvme-sndk-set-latency-monitor-feature – Set NVMe sndk latency monitor feature options"
---

<p>nvme-sndk-set-latency-monitor-feature – Set NVMe sndk latency monitor feature options</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk set-latency-monitor-feature &lt;device&gt;
                        [--active_bucket_timer_threshold=&lt;NUM&gt; | -t &lt;NUM&gt;]
                        [--active_threshold_a=&lt;NUM&gt; | -a &lt;NUM&gt;]
                        [--active_threshold_b=&lt;NUM&gt; | -b &lt;NUM&gt;]
                        [--active_threshold_c=&lt;NUM&gt; | -c &lt;NUM&gt;]
                        [--active_threshold_d=&lt;NUM&gt; | -d &lt;NUM&gt;]
                        [--active_latency_config=&lt;NUM&gt; | -f &lt;NUM&gt;]
                        [--active_latency_minimum_window=&lt;NUM&gt; | -w &lt;NUM&gt;]
                        [--debug_log_trigger_enable=&lt;NUM&gt; | -r &lt;NUM&gt;]
                        [--discard_debug_log=&lt;NUM&gt; | -l &lt;NUM&gt;]
                        [--latency_monitor_feature_enable=&lt;NUM&gt; | -e &lt;NUM&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, this command set the latency monitor feature options (if supported by the device).</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>Setting results can be checked with <i>get-latency-monitor-log</i> command.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-t &lt;NUM&gt;, --active_bucket_timer_threshold=&lt;NUM&gt;</p>
<p>The value that loads the Active Bucket Timer Threshold; default value is 07E0h.</p>
<p>-a &lt;NUM&gt;, --active_threshold_a=&lt;NUM&gt;</p>
<p>The value that loads into the Active Threshold A; default value is 05h.</p>
<p>-b &lt;NUM&gt;, --active_threshold_b=&lt;NUM&gt;</p>
<p>The value that loads into the Active Threshold B; default value is 13h.</p>
<p>-c &lt;NUM&gt;, --active_threshold_c=&lt;NUM&gt;</p>
<p>The value that loads into the Active Threshold C; default value is 1Eh.</p>
<p>-d &lt;NUM&gt;, --active_threshold_d=&lt;NUM&gt;</p>
<p>The value that loads into the Active Threshold D; default value is 2Eh.</p>
<p>-f &lt;NUM&gt;, --active_latency_config=&lt;NUM&gt;</p>
<p>The value that loads into the Active Latency Configuration. This configures how both the Active Latency Stamp, and the Active Measured Latency Fields are updated on a per I/O command (Read, Write, Deallocate) counter basis; default value is 0FFFh.</p>
<p>-w &lt;NUM&gt;, --active_latency_minimum_window=&lt;NUM&gt;</p>
<p>The value that loads into the Active Latency Minimum Window; default value is 0Ah.</p>
<p>-r &lt;NUM&gt;, --debug_log_trigger_enable=&lt;NUM&gt;</p>
<p>The value that loads into the Debug Log Trigger Enable; When set to 1b the first time the bucket/counter combination is incremented a debug log is triggered. When cleared to 0b a debug log will not be triggered when the bucket/counter combination is incremented.</p>
<p>-l &lt;NUM&gt;, --discard_debug_log=&lt;NUM&gt;</p>
<p>Discard Debug Log. When cleared to 00h the debug log, if it exists, will not be cleared. When set to 01h the debug log will be discarded so another log can be triggered. All the fields in the Set Features Data structure are valid. When set to 02h the debug log will be discarded so another log can be triggered. None of the other fields of the Set Features Data structure are valid.</p>
<p>-e &lt;NUM&gt;, --latency_monitor_feature_enable=&lt;NUM&gt;</p>
<p>Latency Monitor Feature Enable; When set to 01h the Latency Monitor Feature is enabled. When cleared to 00h the Latency Monitor Feature is disabled.</p> <h2>EXAMPLES</h2>
<p>•Set NVMe sndk latency monitor feature options enabled with default value values:</p> <pre># nvme sndk set-latency-monitor-feature /dev/nvme0 -e 1</pre> 
<p>•Set NVMe sndk latency monitor feature options disabled with default value values:</p> <pre># nvme sndk set-latency-monitor-feature /dev/nvme0 -e 0</pre> 
<p>•Set NVMe sndk latency monitor feature options enabled with specific values:</p> <pre># nvme sndk set-latency-monitor-feature /dev/nvme0 --active_bucket_timer_threshold=1 \
            --active_threshold_a=0x0 \
            --active_threshold_b=0x1 \
            --active_threshold_c=0x2 \
            --active_threshold_d=0x3 \
            --active_latency_config=0xfff \
            --active_latency_minimum_window=0 \
            --debug_log_trigger_enable=0 \
            --discard_debug_log=0 \
            --latency_monitor_feature_enable=0x1</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
