---
title: "scaphandre-json(1)"
name: "scaphandre-json"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scaphandre-json/"
description: "scaphandre json – Write the metrics in the JSON format to a file or to stdout"
---

<p>scaphandre json – Write the metrics in the JSON format to a file or to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>scaphandre json [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Write the metrics in the JSON format to a file or to stdout</p> <h2>OPTIONS</h2>
<p><b>-t</b>, <b>--timeout</b> &lt;TIMEOUT&gt;</p>
<dl> 
 
<dd>Maximum time spent measuring, in seconds. If unspecified, runs forever</dd>
</dl>
<p><b>-s</b>, <b>--step</b> &lt;SECONDS&gt;</p>
<dl> 
 
<dd>Interval between two measurements, in seconds [default: 2]</dd>
</dl>
<p><b>--step-nano</b> &lt;NANOSECS&gt;</p>
<dl> 
 
<dd>Additional step duration in _nano_ seconds. This is added to `step` to get the final duration [default: 0]</dd>
</dl>
<p><b>--max-top-consumers</b> &lt;MAX_TOP_CONSUMERS&gt;</p>
<dl> 
 
<dd>Maximum number of processes to watch [default: 10]</dd>
</dl>
<p><b>-f</b>, <b>--file</b> &lt;FILE&gt;</p>
<dl> 
 
<dd>Destination file for the report (if absent, print the report to stdout)</dd>
</dl>
<p><b>--containers</b></p>
<dl> 
 
<dd>Monitor and apply labels for processes running as containers</dd>
</dl>
<p><b>--process-regex</b> &lt;PROCESS_REGEX&gt;</p>
<dl> 
 
<dd>Filter processes based on regular expressions (example: 'scaph\\w\\w.e')</dd>
</dl>
<p><b>--container-regex</b> &lt;CONTAINER_REGEX&gt;</p>
<dl> 
 
<dd>Filter containers based on regular expressions</dd>
</dl>
<p><b>--resources</b></p>
<dl> 
 
<dd>Monitor and incude CPU, RAM and Disk usage per process</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help</dd>
</dl>
