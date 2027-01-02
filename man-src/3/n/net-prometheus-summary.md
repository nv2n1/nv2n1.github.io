---
title: "Net::Prometheus::Summary(3)"
name: "net-prometheus-summary"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus-summary/"
description: "\"Net::Prometheus::Summary\" – summarise individual numeric observations"
---

<p>&quot;Net::Prometheus::Summary&quot; – summarise individual numeric observations</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Prometheus;
   use Time::HiRes qw( time );
   my $client = Net::Prometheus-&gt;new;
   my $summary = $client-&gt;new_summary(
      name =&gt; "request_seconds",
      help =&gt; "Summary request processing time",
   );
   sub handle_request
   {
      my $start = time();
      ...
      $summary-&gt;observe( time() - $start );
   }</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a summary metric - a combination of a running total and a counter, that can be used to report on total and average values of observations, usually times. It is a subclass of Net::Prometheus::Metric.</p> <h2>CONSTRUCTOR</h2>
<p>Instances of this class are not usually constructed directly, but instead via the Net::Prometheus object that will serve it:</p>

<pre>   $summary = $prometheus-&gt;new_summary( %args )
</pre>
<p>This takes the same constructor arguments as documented in Net::Prometheus::Metric.</p> <h3>observe</h3>
<pre>   $summary-&gt;observe( @label_values, $value )
   $summary-&gt;observe( \%labels, $value )
   $child-&gt;observe( $value )
</pre>
<p>Increment the summary sum by the given value, and the count by 1.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
