---
title: "Net::Prometheus::Gauge(3)"
name: "net-prometheus-gauge"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus-gauge/"
description: "\"Net::Prometheus::Gauge\" – a snapshot value-reporting metric"
---

<p>&quot;Net::Prometheus::Gauge&quot; – a snapshot value-reporting metric</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Prometheus;
   my $client = Net::Prometheus-&gt;new;
   my $gauge = $client-&gt;new_gauge(
      name =&gt; "users",
      help =&gt; "Number of current users",
   );
   my %users;
   ...
   $gauge-&gt;set( scalar keys %users );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a gauge metric - an arbitrary value that observes some snapshot of state at some instant in time. This is often used to report on the current usage of resources by the instrumented program, in a way that can decrease as well as increase. It is a subclass of Net::Prometheus::Metric.</p> <h3>Value-Reporting Functions</h3>
<p>As an alternative to using the &quot;set&quot; method to update the value of the gauge, a callback function can be used instead which should return the current value to report for that gauge. This function is invoked at collection time, meaning the reported value is up-to-date.</p>
<p>These functions are invoked inline as part of the collection process, so they should be as small and lightweight as possible. Typical applications involve reporting the size of an array or hash within the implementation's code.</p>

<pre>   $gauge-&gt;set_function( sub { scalar @items } );
   $gauge-&gt;set_function( sub { scalar keys %things } );
</pre> <h2>CONSTRUCTOR</h2>
<p>Instances of this class are not usually constructed directly, but instead via the Net::Prometheus object that will serve it:</p>

<pre>   $gauge = $prometheus-&gt;new_gauge( %args );
</pre>
<p>This takes the same constructor arguments as documented in Net::Prometheus::Metric.</p> <h2>METHODS</h2> <h3>set</h3>
<pre>   $gauge-&gt;set( @label_values, $value );
   $gauge-&gt;set( \%labels, $value );
   $child-&gt;set( $value );
</pre>
<p>Sets the current value for the gauge.</p>
<p>If the gauge has any labels defined, the values for them must be given first.</p> <h3>set_function</h3>
<pre>   $gauge-&gt;set_function( @label_values, $func );
   $gauge-&gt;set_function( \%labels, $func );
   $child-&gt;set_function( $func );
</pre>
<p>Sets a value-returning callback function for the gauge. If the gauge is labeled, each label combination requires its own function.</p>
<p>When invoked, the function will be passed no arguments and is expected to return a single value</p>

<pre>   $value = $func-&gt;();
</pre> <h3>inc</h3>
<pre>   $gauge-&gt;inc( @label_values, $delta );
   $gauge-&gt;inc( \%labels, $delta );
   $child-&gt;inc( $delta );
</pre>
<p>Increment the current value for the gauge. $delta will default to 1 if not supplied.</p> <h3>dec</h3>
<pre>   $gauge-&gt;dec( @label_values, $delta );
   $gauge-&gt;dec( \%labels, $delta );
   $child-&gt;dec( $delta );
</pre>
<p>Decrement the current value for the gauge. $delta will default to 1 if not supplied.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
