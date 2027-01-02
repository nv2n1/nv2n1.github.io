---
title: "Metrics::Any::Adapter::Test(3)"
name: "metrics-any-adapter-test"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metrics-any-adapter-test/"
description: "\"Metrics::Any::Adapter::Test\" – a metrics reporting adapter for unit testing"
---

<p>&quot;Metrics::Any::Adapter::Test&quot; – a metrics reporting adapter for unit testing</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test2::V0;
   use Metrics::Any::Adapter 'Test';
   {
      Metrics::Any::Adapter::Test-&gt;clear;
      # perform some work in the code under test
      is( Metrics::Any::Adapter::Test-&gt;metrics,
         "an_expected_metric = 1\n",
         'Metrics were reported while doing something'
      );
   }</code></pre><h2>DESCRIPTION</h2>
<p>This Metrics::Any adapter type stores reported metrics locally, allowing access to them by the &quot;metrics&quot; method. This is useful to use in a unit test to check that the code under test reports the correct metrics.</p>
<p>This adapter supports timer metrics by storing as distributions. By default, distributions store only a summary, giving the count and total duration. If required, the full values can be stored by setting &quot;use_full_distributions&quot;.</p>
<p>For predictable output of timer metrics in unit tests, a unit test may wish to use the &quot;override_timer_duration&quot; method.</p>
<p>This adapter type supports batch mode reporting. Callbacks are invoked at the beginning of the &quot;metrics&quot; method.</p> <h2>METHODS</h2> <h3>metrics</h3>
<pre>   $result = Metrics::Any::Adapter::Test-&gt;metrics
</pre>
<p>This class method returns a string describing all of the stored metric values. Each is reported on a line formatted as</p>

<pre>   name = value
</pre>
<p>Each line, including the final one, is terminated by a linefeed. The metrics are sorted alphabetically. Any multi-part metric names will be joined with underscores (&quot;_&quot;).</p>
<p>Metrics that have additional labels are formatted with additional label names and label values in declared order after the name and before the &quot;=&quot; symbol:</p>

<pre>   name l1:v1 l2:v2 = value
</pre> <h3>use_full_distributions</h3>
<pre>   Metrics::Any::Adapter::Test-&gt;use_full_distributions;  # enables the option
   Metrics::Any::Adapter::Test-&gt;use_full_distributions( $enable );
</pre>
<p><i>Since version 0.08.</i></p>
<p>If enabled, this option stores the full value of every reported observation into distributions, rathr than just the count-and-total summary.</p>
<p>Full value distributions will be formatted as a sequence of lines containing the count of observations at that particular value, in square brackets, followed by the summary count.</p>

<pre>   name[v1] = c1
   name[v2] = c2
   ...
   name_count = c
</pre>
<p>In order not to be too sensitive to numerical rounding errors, values are stored to only 3 decimal places.</p> <h3>clear</h3>
<pre>   Metrics::Any::Adapter::Test-&gt;clear
</pre>
<p>This class method removes all of the stored values of reported metrics.</p> <h3>override_timer_duration</h3>
<pre>   Metrics::Any::Adapter::Test-&gt;override_timer_duration( $duration )
</pre>
<p>This class method sets a duration value, that any subsequent call to &quot;inc_timer&quot; will use instead of the value the caller actually passed in. This will ensure reliably predictable output in unit tests.</p>
<p>Any value set here will be cleared by &quot;clear&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
