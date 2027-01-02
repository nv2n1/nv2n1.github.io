---
title: "Metrics::Any(3)"
name: "metrics-any"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metrics-any/"
description: "\"Metrics::Any\" – abstract collection of monitoring metrics"
---

<p>&quot;Metrics::Any&quot; – abstract collection of monitoring metrics</p> <h2>SYNOPSIS</h2>
<p>In a module:</p><pre><code>   use Metrics::Any '$metrics',
      strict =&gt; 0,
      name_prefix =&gt; [ 'my_module_name' ];
   sub do_thing {
      $metrics-&gt;inc_counter( 'things_done' );
   }</code></pre><p>In a program or top-level program-like module:</p><pre><code>   use Metrics::Any::Adapter 'Prometheus';</code></pre><h2>DESCRIPTION</h2>
<p>Provides a central location for modules to report monitoring metrics, such as counters of the number of times interesting events have happened, and programs to collect up and send those metrics to monitoring services.</p>
<p>Inspired by Log::Any, this module splits the overall problem into two sides. Modules wishing to provide metrics for monitoring purposes can use the &quot;use Metrics::Any&quot; statement to obtain a <i>collector</i> into which they can report metric events. By default this collector doesn't actually do anything, so modules can easily use it without adding extra specific dependencies for specific reporting.</p>
<p>A program using one or more such modules can apply a different policy and request a particular <i>adapter</i> implementation in order to actually report these metrics to some external system, by using the &quot;use Metrics::Any::Adapter&quot; statement.</p>
<p>This separation of concerns allows module authors to write code which will report metrics without needing to care about the exact mechanism of that reporting (as well as to write code which does not itself depend on the code required to perform that reporting).</p> <h3>Future Direction</h3>
<p>At present this interface is in an early state of experimentation. The API is fairly specifically-shaped for Net::Prometheus at present, but it is hoped with more adapter implementations (such as for statsd or OpenTelemetry) the API shapes can be expanded and made more generic to support a wider variety of reporting mechanisms.</p>
<p>As a result, any API details for now should be considered experimental and subject to change in later versions.</p> <h2>USE STATEMENT</h2>
<p>For a module to use this facility, the &quot;use&quot; statement importing it should give the name of a variable (as a plain string) to store the collector for that package.</p>

<pre>   use Metrics::Any '$metrics';
</pre>
<p>This variable will be created in the calling package and populated with an instance of Metrics::Any::Collector. The module can then use the collector API to declare new metrics, and eventually report values into them.</p>
<p>Note that the variable is created at the package level; any other packages within the same file will not see it and will have to declare their own.</p> <h2>SEE ALSO</h2>
<ul> <li>The name and overall concept of this module is heavily influenced by a similar module for logging, Log::Any.</li> <li>For reporting metrics to one specific target collector, there are specific modules for systems like <i>statsd</i> (Net::Statsd, Net::Async::Statsd) or <i>prometheus</i> (Prometheus::Tiny, Net::Prometheus).</li> <li>There is also a similar concept in Measure::Everything.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
