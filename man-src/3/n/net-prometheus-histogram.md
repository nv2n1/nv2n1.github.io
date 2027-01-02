---
title: "Net::Prometheus::Histogram(3)"
name: "net-prometheus-histogram"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus-histogram/"
description: "\"Net::Prometheus::Histogram\" – count the distribution of numeric observations"
---

<p>&quot;Net::Prometheus::Histogram&quot; – count the distribution of numeric observations</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Prometheus;
   use Time::HiRes qw( time );
   my $client = Net::Prometheus-&gt;new;
   my $histogram = $client-&gt;new_histogram(
      name =&gt; "request_seconds",
      help =&gt; "Summary request processing time",
   );
   sub handle_request
   {
      my $start = time();
      ...
      $summary-&gt;observe( time() - $start );
   }</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a histogram metric - a count of the distribution of individual numerical observations into distinct buckets. These are usually reports of times. It is a subclass of Net::Prometheus::Metric.</p> <h2>CONSTRUCTOR</h2>
<p>Instances of this class are not usually constructed directly, but instead via the Net::Prometheus object that will serve it:</p>

<pre>   $histogram = $prometheus-&gt;new_histogram( %args );
</pre>
<p>This takes the same constructor arguments as documented in Net::Prometheus::Metric, and additionally the following:</p>
<dl> 
<dt>buckets =&gt; ARRAY</dt> 
<dd>A reference to an ARRAY containing numerical upper bounds for the buckets.</dd> 
<dt>bucket_min =&gt; NUM</dt> 
 
<dt>bucket_max =&gt; NUM</dt> 
 
<dt>buckets_per_decade =&gt; ARRAY[ NUM ]</dt> 
<dd><i>Since version 0.10.</i> <p>A more flexible alternative to specifying literal bucket sizes. The values given in &quot;buckets_per_decade&quot; are repeated, multiplied by various powers of 10 to generate values between &quot;bucket_min&quot; (or a default of 0.001 if not supplied) and &quot;bucket_max&quot; (or a default of 1000 if not supplied).</p> </dd>
</dl> <h3>bucket_bounds</h3>
<pre>   @bounds = $histogram-&gt;bucket_bounds;
</pre>
<p>Returns the bounding values for each of the buckets, excluding the final &quot;+Inf&quot; bucket.</p> <h3>observe</h3>
<pre>   $histogram-&gt;observe( @label_values, $value );
   $histogram-&gt;observe( \%labels, $value );
   $child-&gt;observe( $value );
</pre>
<p>Increment the histogram sum by the given value, and each bucket count by 1 where the value is less than or equal to the bucket upper bound.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
