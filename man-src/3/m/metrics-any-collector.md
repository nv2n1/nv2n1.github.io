---
title: "Metrics::Any::Collector(3)"
name: "metrics-any-collector"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metrics-any-collector/"
description: "\"Metrics::Any::Collector\" – module-side of the monitoring metrics reporting API"
---

<p>&quot;Metrics::Any::Collector&quot; – module-side of the monitoring metrics reporting API</p> <h2>SYNOPSIS</h2>
<pre><code>   use Metrics::Any '$metrics',
      strict =&gt; 0,
      name_prefix =&gt; [ 'my_module_name' ];
   sub do_thing {
      $metrics-&gt;inc_counter( 'things_done' );
   }</code></pre><h2>DESCRIPTION</h2>
<p>Instances of this class provide an API for individual modules to declare metadata about metrics they will report, and to report individual values or observations on those metrics. An instance should be obtained for a reporting module by the &quot;use Metrics::Any&quot; statement.</p>
<p>The collector acts primarily as a proxy for the application's configured Metrics::Any::Adapter instance. The proxy will lazily create an adapter when required to first actually report a metric value, but until then any metadata stored by any of the &quot;make_*&quot; methods will not create one. This lazy deferral allows a certain amount of flexibility with module load order and application startup. By carefully writing module code to not report any values of metrics until the main activity has actually begin, it should be possible to allow programs to configure the metric reporting in a flexible manner during program startup.</p> <h3>Batch-Mode Reporting</h3>
<p>Some adapters may support an optional API for implementing metrics in a more high-performance manner, suitable for use in low-level (perhaps even XS) code that might be invoked at high speed or many times over.</p>
<p>Such code often needs to keep simple counters of particular events that happen a lot. Rather than incurring the cost of a full stack of method calls into the collector and adapter implementation on every event, the instrumented code can register a callback function that the adapter will call on some schedule, that will report the actual metrics. In the meantime, the instrumented code can maintain its own counters of events, using plain Perl scalars (or native integers in XS code), to be reported in bulk when required. This reduces the overall CPU cost involved in collecting metrics.</p>
<p>This is most effective with pull-based adapters such as Test or Prometheus, where the callback might only need to be invoked at the end of a test run, or when the prometheus server polls the &quot;/metrics&quot; HTTP endpoint.</p>

<pre>   my $evcounter = 0;
   $metrics-&gt;add_batch_mode_callback( sub {
      $metrics-&gt;inc_counter_by( events =&gt; $evcounter );
      $evcounter = 0;
   } );
   sub do_thing {
      $evcounter++;
      ...
   }
</pre>
<p>Because not every adapter may implement this mode, instrumented code should be prepared to fall back on the regular API to report its counters.</p>

<pre>   my $evcounter = 0;
   my $use_batch = $metrics-&gt;add_batch_mode_callback( sub {
      $metrics-&gt;inc_counter_by( events =&gt; $evcounter );
      $evcounter = 0;
   } );
   sub do_thing {
      $use_batch ? $evcounter++ : $metrics-&gt;inc_counter( events =&gt; );
      ...
   }
</pre>
<p>Each adapter implementation should document if and how it handles batch mode.</p> <h2>ENVIRONMENT</h2> <h3>METRICS_ANY_DISABLE</h3>
<p><i>Since version 0.07.</i></p>
<p>Provides a list of packages and namespaces in which to disable Metrics::Any reporting entirely.</p>
<p>This variable gives a comma-separated list of name patterns. Patterns may end with &quot;::*&quot;, where they will match any package whose name starts with that prefix, or they may be literal package names. If any code in matching packages attempts to use Metrics::Any::Collector to report metrics, that code will be given a &quot;Null&quot; adapter, and no metrics will be reported from here.</p>
<p>For example, to disable the metrics that &quot;Net::Async::HTTP::Server&quot; itself creates when exporting Prometheus metrics:</p>

<pre>   $ METRICS_ANY_DISABLE=Net::Async::HTTP::Server ./program.pl
</pre> <h2>ARGUMENTS</h2> <h3>name_prefix</h3>
<p><i>Since version 0.05.</i></p>
<p>Optional prefix to prepend to any name provided to the &quot;make_*&quot; functions.</p>
<p>If set, this value and the registered names must be given as array references, not simple strings.</p>

<pre>   use Metrics::Any '$metrics', name_prefix =&gt; [qw( my_program_name )];
   $metrics-&gt;make_counter( events =&gt;
      name =&gt; [ &quot;events&quot; ],
   );
   # Will create a counter named [&quot;my_program_name&quot;, &quot;events&quot;] formed by the
   # adapter.
</pre> <h3>strict</h3>
<p><i>Since version 0.05.</i></p>
<p>Optional boolean which controls whether metrics must be registered by a &quot;make_&quot; method before they can be used (when true), or whether to attempt lazily registering them when first encountered by a reporting method (when false).</p>
<p>When strict mode is off and a reporting method (e.g. &quot;inc_counter&quot;) is invoked on an unrecognised handle, it will be lazily registered. If the metric is reported with values, an attempt is made to determine what the list of label names is; which will depend on the form the label values are given in. Labels passed by array reference, or by hash reference for a single label will work fine. If a hash reference is passed with multiple keys, a warning is printed that the order may not be reliable. Finally, for (discouraged) flat lists of values directly it is not possible to recover label name information so an exception is thrown.</p>
<p>For this reason, when operating with strict mode off, it is recommended always to use the array reference form of supplying labels, to ensure they are registered correctly.</p>
<p>In the current version this parameter defaults true, and thus all metrics must be registered in advance. This may be changed in a future version for convenience in smaller modules, so paranoid authors should set it explicitly:</p>

<pre>   use Metrics::Any::Adapter '$metrics', strict =&gt; 1;
</pre>
<p>If strict mode is switched off, it is recommended to set a name prefix to ensure that lazily-registered metrics will at least have a useful name.</p> <h2>BOOLEAN OVERRIDE</h2>
<p>Instances of this class override boolean truth testing. They are usually true, except in the case that an adapter has already been created and it is the Null type. This allows modules to efficiently test whether to report metrics at all by using code such as</p>

<pre>   if( $metrics ) {
      $metrics-&gt;inc_counter( name =&gt; some_expensive_function() );
   }
</pre>
<p>While the Null adapter will simply ignore any of the methods invoked on it, without this conditional test the caller would otherwise still have to calculate the value that won't be used. This structure allows the calculation to be avoided if metrics are not in use.</p> <h2>METHODS</h2> <h3>package</h3>
<pre>   $package = $metrics-&gt;package
</pre>
<p>Returns the package name that created the collector; the package in which the</p>

<pre>   use Metrics::Any '$metrics';
</pre>
<p>statement was invoked.</p> <h3>add_batch_mode_callback</h3>
<pre>   $ok = $metrics-&gt;add_batch_mode_callback( sub { ... } )
</pre>
<p><i>Since version 0.09.</i></p>
<p>If batch mode is supported on the underlying adapter, adds another callback to its list of callbacks, to be invoked when it wishes to collect more metrics; if this is supported then the method returns a true value.</p>
<p>If batch mode is not supported, returns false.</p> <h2>METRIC TYPES</h2>
<p>Each type of metric is created by one of the &quot;make_*&quot; methods. They all take the following common arguments:</p>
<dl> 
<dt>name =&gt; ARRAY[ STRING ] | STRING</dt> 
<dd>Optional. An array of string parts, or a plain string name to use for reporting this metric to its upstream service. <p>Modules should preferrably use an array of string parts to specify their metric names, as different adapter types may have different ways to represent this hierarchially. Base-level parts of the name should come first, followed by more specific parts. It is common for related metrics to be grouped by name having identical prefixes but differing only in the final part.</p> <p>The name is optional; if unspecified then the handle will be used to form the name, combined with a &quot;name_prefix&quot; argument if one was set for the package.</p> </dd> 
<dt>description =&gt; STRING</dt> 
<dd>Optional human-readable description. May be used for debugging or other purposes.</dd> 
<dt>labels =&gt; ARRAY[ STRING ]</dt> 
<dd>Optional reference to an array of string names to use as label names. <p>A labelled metric will expect to receive additional information in its reporting method to give values for these labels. This information should be in either an even-length array reference of name/value pairs, or a hash reference. E.g.</p>  <pre>   $metrics-&gt;inc_counter( handle =&gt; [ labelname =&gt; $labelvalue ] );
   $metrics-&gt;inc_counter( handle =&gt; { labelname =&gt; $labelvalue } );
    </pre> <p>A legacy form where a plain list of values is passed, each corresponding to a named label in the same order, is currently accepted but discouraged in favour of the above forms.</p>  <pre>   $metrics-&gt;inc_counter( handle =&gt; $labelvalue );
    </pre> <p>Note that not all metric reporting adapters may be able to represent all of the labels. Each should document what its behaviour will be.</p> </dd>
</dl> <h3>Counter</h3>
<p>The &quot;make_counter&quot; method creates a new metric which counts occurances of some event within the application. Its value begins at zero, and can be incremented by &quot;inc_counter&quot; whenever the event occurs.</p>
<p>Some counters may simple count occurances of events, while others may count in other units, for example counts of bytes. Adapters may make use of the &quot;units&quot; parameter of the distribution to perform some kind of adapter-specific behaviour. The following units are suggested:</p>
<p><i>bytes</i></p>
<p>Observations give sizes in bytes (perhaps memory buffer or network message sizes), and should be integers.</p> <h3>make_counter</h3>
<pre>   $collector-&gt;make_counter( $handle, %args )
</pre>
<p>Requests the creation of a new counter metric. The $handle name should be unique within the collector instance, though does not need to be unique across the entire program, as it will be namespaced by the collector instance.</p>
<p>The following extra arguments may be passed:</p>
<dl> 
<dt>units =&gt; STRING</dt> 
<dd>A hint to the adapter about what kind of measurements are being observed, so it might take specific behaviour.</dd>
</dl> <h3>inc_counter</h3>
<pre>   $collector-&gt;inc_counter( $handle, $labels )
</pre>
<p>Reports that the counter metric value be incremented by one. The $handle name must match one earlier created by &quot;make_counter&quot;.</p> <h3>inc_counter_by</h3>
<pre>   $collector-&gt;inc_counter_by( $handle, $amount, $labels )
</pre>
<p>Reports that a counter metric value be incremented by some specified value.</p> <h3>Distribution</h3>
<p>The &quot;make_distribution&quot; method creates a new metric which counts individual observations of some numerical quantity (which may or may not be integral). New observations can be added by the &quot;report_distribution&quot; method.</p>
<p>Some adapter types may only store an aggregated total; others may store some sort of statistical breakdown, either total + count, or a bucketed histogram. The specific adapter documentation should explain how it handles distributions.</p>
<p>Adapters may make use of the &quot;units&quot; parameter of the distribution to perform some kind of adapter-specific behaviour. The following units are suggested:</p>
<p><i>bytes</i></p>
<p>Observations give sizes in bytes (perhaps memory buffer or network message sizes), and should be integers.</p>
<p><i>seconds</i></p>
<p>Observations give durations in seconds.</p> <h3>make_distribution</h3>
<pre>   $collector-&gt;make_distribution( $handle, %args )
</pre>
<p>Requests the creation of a new distribution metric.</p>
<p>The following extra arguments may be passed:</p>
<dl> 
<dt>units =&gt; STRING</dt> 
<dd>A hint to the adapter about what kind of measurements are being observed, so it might take specific behaviour. If unspecified, a default of &quot;bytes&quot; will apply.</dd>
</dl> <h3>report_distribution</h3>
<pre>   $collector-&gt;report_distribution( $handle, $amount, $labels )
</pre>
<p><i>Since version 0.05.</i></p>
<p>Reports a new observation for the distribution metric. The $handle name must match one earlier created by &quot;make_distribution&quot;. The $amount may be interpreted by the adapter depending on the defined &quot;units&quot; type for the distribution.</p>
<p>This method used to be called &quot;inc_distribution_by&quot; and is currently still available as an alias.</p> <h3>Gauge</h3>
<p>The &quot;make_gauge&quot; method creates a new metric which reports on the instantaneous value of some measurable quantity. Unlike the other metric types this does not have to only increment forwards when certain events occur, but can measure a quantity that may both increase and decrease over time; such as the number some kind of object in memory, or the size of some data structure.</p>
<p>As an alternative to incrementing or decrementing the value when particular events occur, the absolute value of the gauge can also be set directly.</p> <h3>make_gauge</h3>
<pre>   $collector-&gt;make_gauge( $handle, %args )
</pre>
<p>Requests the creation of a new gauge metric.</p> <h3>inc_gauge</h3>
<pre>   $collector-&gt;inc_gauge( $handle, $labels )
</pre> <h3>dec_gauge</h3>
<pre>   $collector-&gt;dec_gauge( $handle, $labels )
</pre> <h3>inc_gauge_by</h3>
<pre>   $collector-&gt;inc_gauge_by( $handle, $amount, $labels )
</pre> <h3>dec_gauge_by</h3>
<pre>   $collector-&gt;dec_gauge_by( $handle, $amount, $labels )
</pre>
<p>Reports that the observed value of the gauge has increased or decreased by the given amount (or 1).</p> <h3>set_gauge_to</h3>
<pre>   $collector-&gt;set_gauge_to( $handle, $amount, $labels )
</pre>
<p>Reports that the observed value of the gauge is now the given amount.</p>
<p>The $handle name must match one earlier created by &quot;make_gauge&quot;.</p> <h3>Timer</h3>
<p>The &quot;make_timer&quot; method creates a new metric which measures durations of time consumed by the application. New observations of durations can be added by the &quot;report_timer&quot; method.</p>
<p>Timer metrics may be handled by the adapter similarly to distribution metrics. Moreover, adapters may choose to implement timers as distributions with units of &quot;seconds&quot;.</p> <h3>make_timer</h3>
<pre>   $collector-&gt;make_timer( $handle, %args )
</pre>
<p>Requests the creation of a new timer metric.</p> <h3>report_timer</h3>
<pre>   $collector-&gt;report_timer( $handle, $duration, $labels )
</pre>
<p><i>Since version 0.05.</i></p>
<p>Reports a new duration for the timer metric. The $handle name must match one earlier created by &quot;make_timer&quot;. The $duration gives a time measured in seconds, and may be fractional.</p>
<p>This method used to called &quot;inc_timer_by&quot; and is currently still available as an alias.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
