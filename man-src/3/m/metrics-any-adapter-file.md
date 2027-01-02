---
title: "Metrics::Any::Adapter::File(3)"
name: "metrics-any-adapter-file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metrics-any-adapter-file/"
description: "\"Metrics::Any::Adapter::File\" – write metrics to a file"
---

<p>&quot;Metrics::Any::Adapter::File&quot; – write metrics to a file</p> <h2>SYNOPSIS</h2>
<pre><code>   use Metrics::Any::Adapter 'File', path =&gt; "metrics.log";</code></pre><h2>DESCRIPTION</h2>
<p>This Metrics::Any adapter type writes observations of metric values into a file. This may be helpful while debugging or otherwise testing code that reports metrics.</p>
<p>For example, by setting the &quot;METRICS_ANY_ADAPTER&quot; environment variable to configure the adapter, a metric log will be written as a side-effect of running a unit test:</p>

<pre>   $ METRICS_ANY_ADAPTER=File:path=metrics.log perl -Mblib t/01test.t
</pre>
<p>The generated file can then be inspected to see what metric values were reported while the program was running.</p>
<p>In particular, specifying the file <i>/dev/null</i> allows the full metrics generation path to be tested with the code under test seeing a &quot;real&quot; adapter even though the output goes nowhere.</p>

<pre>   $ METRICS_ANY_ADAPTER=File:path=/dev/null ./Build test
</pre>
<p>Distribution and timing metrics are tracked with a running total and count of observations.</p>
<p>This adapter type does not support batch mode reporting.</p> <h2>ARGUMENTS</h2>
<p>The following additional arguments are recognised</p> <h3>path</h3>
<p>The path to the file to write to.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
