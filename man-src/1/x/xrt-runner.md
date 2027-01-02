---
title: "xrt-runner(1)"
name: "xrt-runner"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xrt-runner/"
description: "xrt-runner – execute XRT runner recipe/profile workloads"
---

<p>xrt-runner – execute XRT runner recipe/profile workloads</p> <h2>SYNOPSIS</h2>
<pre><code>xrt-runner [--recipe recipe.json] [--profile profile.json] [--script runner.json] [--iterations N] [--threads N] [--queue-limit N] [--dir PATH] [--mode latency|throughput|validate] [--verbose N] [--progress] [--report [FILE]]</code></pre><h2>DESCRIPTION</h2>
<p><b>xrt-runner</b> executes XRT workloads defined by recipe and profile JSON files, or by a runner script for multi-threaded execution.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--recipe</b></dt> 
<dd>Recipe file to run.</dd> 
<dt><b>--profile</b></dt> 
<dd>Execution profile file.</dd> 
<dt><b>--script</b></dt> 
<dd>Runner script for multi-threaded execution.</dd> 
<dt><b>--iterations</b></dt> 
<dd>Override profile iterations.</dd> 
<dt><b>--threads</b></dt> 
<dd>Number of worker threads for script mode.</dd> 
<dt><b>--queue-limit</b></dt> 
<dd>Maximum pending jobs in script mode.</dd> 
<dt><b>--dir</b></dt> 
<dd>Directory containing referenced artifacts.</dd> 
<dt><b>--mode</b></dt> 
<dd>Execute only selected mode: latency, throughput, or validate.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set XRT verbosity level.</dd> 
<dt><b>--progress</b></dt> 
<dd>Show execution progress.</dd> 
<dt><b>--report</b></dt> 
<dd>Write metrics report to file, or stdout when no file is provided.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xrt-smi</b>(1)</p>
