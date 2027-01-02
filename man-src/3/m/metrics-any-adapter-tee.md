---
title: "Metrics::Any::Adapter::Tee(3)"
name: "metrics-any-adapter-tee"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metrics-any-adapter-tee/"
description: "\"Metrics::Any::Adapter::Tee\" – send metrics to multiple adapters"
---

<p>&quot;Metrics::Any::Adapter::Tee&quot; – send metrics to multiple adapters</p> <h2>SYNOPSIS</h2>
<pre><code>   use Metrics::Any::Adapter 'Tee',
      "Prometheus",
      [ "File", path =&gt; "metrics.log" ],
      "Statsd";</code></pre><h2>DESCRIPTION</h2>
<p>This Metrics::Any adapter type acts as a container for multiple other adapters, allowing an application to report its metrics via multiple different mechanisms at the same time.</p> <h2>ARGUMENTS</h2>
<p>Each value passed in the import list should either be an adapter type string or an array reference containing the name and additional arguments.</p>
<p>Adapters specified by string are split in the same way as Metrics::Any::Adapter splits the &quot;METRICS_ANY_ADAPTER&quot; environment variable; namely by parsing optional arguments after a colon, separated by commas or equals signs. E.g.</p>

<pre>   &quot;File:path=metrics.log&quot;
</pre>
<p>would be equivalent to the version given in the synopsis above.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
