---
title: "parsl-perf(1)"
name: "parsl-perf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parsl-perf/"
description: "parsl-perf – performance measurements of parsl configuration"
---

<p>parsl-perf – performance measurements of parsl configuration</p> <h2>DESCRIPTION</h2>
<p>usage: parsl-perf [-h] <b>--config</b> CONFIG [--resources EXPR] [--time SECONDS]</p>
<dl> 
 
<dd>[--argsize BYTES] [--version] [--iterate MODE]</dd>
</dl>
<p>Measure performance of Parsl configurations</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--config</b> CONFIG</dt> 
<dd>path to Python file that defines a configuration</dd> 
<dt><b>--resources</b> EXPR</dt> 
<dd>parsl_resource_specification dictionary</dd> 
<dt><b>--time</b> SECONDS</dt> 
<dd>target number of seconds for an iteration</dd> 
<dt><b>--argsize</b> BYTES</dt> 
<dd>extra bytes to add into app invocation arguments</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>--iterate</b> MODE</dt> 
<dd>Iteration mode: estimate, exponential, or sequence of explicit sizes</dd>
</dl>
<p>Example usage: python <b>-m</b> parsl.benchmark.perf <b>--config</b> parsl/tests/configs/workqueue_blocks.py <b>--resources</b> '{&quot;cores&quot;:1, &quot;memory&quot;:0, &quot;disk&quot;:0}'</p>
