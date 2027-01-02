---
title: "Metrics::Any::Adapter::Stderr(3)"
name: "metrics-any-adapter-stderr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metrics-any-adapter-stderr/"
description: "\"Metrics::Any::Adapter::Stderr\" – write metrics to \"STDERR\""
---

<p>&quot;Metrics::Any::Adapter::Stderr&quot; – write metrics to &quot;STDERR&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>   use Metrics::Any::Adapter 'Stderr';</code></pre><p>This Metrics::Any adapter type writes observations of metric values to the standard error stream. This may be helpful while debugging or otherwise testing code that reports metrics.</p><p>For example, by setting the "METRICS_ANY_ADAPTER" environment variable to configure the adapter, a metric log will be written to the terminal as a side-effect of running a unit test:</p><pre><code>   $ METRICS_ANY_ADAPTER=Stderr perl -Mblib t/01test.t</code></pre><p>This adapter type does not support batch mode reporting.</p><h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
