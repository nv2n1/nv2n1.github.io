---
title: "Test::Metrics::Any(3)"
name: "test-metrics-any"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-metrics-any/"
description: "\"Test::Metrics::Any\" – assert that code produces metrics via Metrics::Any"
---

<p>&quot;Test::Metrics::Any&quot; – assert that code produces metrics via Metrics::Any</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test::More;
   use Test::Metrics::Any;
   use Module::Under::Test;
   is_metrics_from(
      sub { Module::Under::Test::do_a_thing for 1 .. 5 },
      {
         things_done =&gt; 5,
         time_taken =&gt; Test::Metrics::Any::positive,
      },
      'do_a_thing reported some metrics'
   );
   done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>This test module helps write unit tests which assert that the code under test reports metrics via Metrics::Any.</p>
<p>Loading this module automatically sets the Metrics::Any::Adapter type to &quot;Test&quot;.</p> <h2>FUNCTIONS</h2> <h3>is_metrics</h3>
<pre>   is_metrics( \%metrics, $name )
</pre>
<p>Asserts that the current value of every metric named in the given hash reference is set to the value provided. Values can either be given as exact numbers, or by one of the match functions mentioned in &quot;PREDICATES&quot;.</p>
<p>Key names in the given hash should match the name format used by Metrics::Any::Adapter::Test. Name components are joined by underscores, and any label tags are appended with spaces, as &quot;name:value&quot;.</p>

<pre>   {
      &quot;a_basic_metric&quot;               =&gt; 123,
      &quot;a_labelled_metric label:here&quot; =&gt; 456,
   }
</pre>
<p>This function only checks the values of metrics actually mentioned in the hash given as its argument. It is not a failure for more metrics to have been reported by the code under test than are mentioned in the hash. This helps to ensure that new metrics added in code do not break existing tests that weren't set up to expect them.</p> <h3>is_metrics_from</h3>
<pre>   is_metrics_from( $code, \%metrics, $name )
</pre>
<p>Asserts the value of metrics reported by running the given piece of code.</p>
<p>The metrics in the test adapter are cleared, then the code is invoked, then any metrics are checked in the same manner as &quot;is_metrics&quot;.</p> <h2>PREDICATES</h2>
<p>As an alternative to expecting exact values for metrics, the following test functions can be provided instead to assert that the metric is behaving sensibly without needing to be an exact value. This could be useful for example when the exact number of bytes or timing measures can vary between test runs or platforms.</p>
<p>These predicates are not exported but must be invoked fully-qualified.</p> <h3>positive</h3>
<pre>   metric =&gt; Test::Metrics::Any::positive
</pre>
<p>Asserts that the number is greater than zero. It must not be zero.</p> <h3>at_least</h3>
<pre>   metric =&gt; Test::Metrics::Any::at_least( $n )
</pre>
<p>Asserts that the number at least that given - it can be equal or greater.</p> <h3>greater_than</h3>
<pre>   metric =&gt; Test::Metrics::Any::greater_than( $n )
</pre>
<p>Asserts that the number is greater than that given - it must not be equal.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
