---
title: "Analizo::Command::metrics_batch(3)"
name: "analizo-command-metrics_batch"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-command-metrics_batch/"
description: "analizo-metrics-batch – processes several source code directories in batch"
---

<p>analizo-metrics-batch – processes several source code directories in batch</p> <h2>USAGE</h2>
<pre>  analizo metrics-batch [OPTIONS] [&lt;input&gt; [&lt;input&gt; ...]]
</pre> <h2>DESCRIPTION</h2>
<p>Processes several source code directories in batch running <b>analizo metrics</b> for each and optionally consolidating the results in a single data file.</p>
<p><b>analizo metrics-batch</b> is useful when you want to analyze several projects at once, or several different versions of the same project. You pass a list of directories in the command line and each one will be analyzed as a separate project. If no directories are passed in the command line, all of the subdirectories of the current directory will be analized.</p>
<p>For example, suppose you want to process 5 consecutive releases of <i>myproject</i>, from version 0.1.0 to 0.5.0.</p>
<ul> <li>First you unpack the release tarballs for those versions in a directory, say /tmp/analysis:  <pre>  $ ls -1 /tmp/analysis
  myproject-0.1.0
  myproject-0.2.0
  myproject-0.3.0
  myproject-0.4.0
  myproject-0.5.0
    </pre> </li> <li>Then you change to that directory, and then run <b>analizo metrics-batch</b>:  <pre>  $ cd /tmp/analysis
  $ analizo metrics-batch
    </pre> </li> <li><b>analizo metrics-batch</b> will collect the metrics data in a single .csv file, that you can import in spreadsheet software or statistical packages.</li>
</ul>
<p>analizo metrics-batch is part of the analizo suite.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--parallel N, -p N</dt> 
<dd>Activates support for parallel processing, using <i>N</i> concurrent worker processes. Usually you will want N to be less than or equal to the number of CPUs in your machine. <p>Note that analizo metrics extraction is a CPU-intensive process, so setting N as the exactly number of CPUs you have may bring your machine to an unusable state.</p> </dd> 
<dt>--output &lt;file&gt;, -o &lt;file&gt;</dt> 
<dd>Write output to &lt;file&gt;. Default is to write to <i>metrics.csv</i>. That file can then be opened in data analysis programs.</dd> 
<dt>--quiet, -q</dt> 
<dd>Suppresses messages to standard output.</dd>
</dl> <h2>COPYRIGHT AND AUTHORS</h2>
<p>See <b>analizo(1)</b>.</p>
