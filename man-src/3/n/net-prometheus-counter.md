---
title: "Net::Prometheus::Counter(3)"
name: "net-prometheus-counter"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus-counter/"
description: "\"Net::Prometheus::Counter\" – a monotonically-increasing counter metric"
---

<p>&quot;Net::Prometheus::Counter&quot; – a monotonically-increasing counter metric</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Prometheus;
   my $client = Net::Prometheus-&gt;new;
   my $counter = $client-&gt;new_counter(
      name =&gt; "requests",
      help =&gt; "Number of received requests",
   );
   sub handle_request
   {
      $counter-&gt;inc;
      ...
   }</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a counter metric - a value that monotonically increases, usually used to represent occurrences of some event that happens within the instrumented program. It is a subclass of Net::Prometheus::Metric.</p> <h2>CONSTRUCTOR</h2>
<p>Instances of this class are not usually constructed directly, but instead via the Net::Prometheus object that will serve it:</p>

<pre>   $counter = $prometheus-&gt;new_counter( %args );
</pre>
<p>This takes the same constructor arguments as documented in Net::Prometheus::Metric.</p> <h2>METHODS</h2> <h3>inc</h3>
<pre>   $counter-&gt;inc( @label_values, $delta );
   $counter-&gt;inc( \%labels, $delta );
   $child-&gt;inc( $delta );
</pre>
<p>Increment the current value for the gauge. $delta will default to 1 if not supplied and must be non-negative.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
