---
title: "Net::Prometheus(3)"
name: "net-prometheus"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus/"
description: "\"Net::Prometheus\" – export monitoring metrics for prometheus"
---

<p>&quot;Net::Prometheus&quot; – export monitoring metrics for prometheus</p> <h2>SYNOPSIS</h2>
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
   }
   use Plack::Builder;
   builder {
      mount "/metrics" =&gt; $client-&gt;psgi_app;
      ...
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the ability for a program to collect monitoring metrics and export them to the <i>prometheus.io</i> monitoring server.</p>
<p>As &quot;prometheus&quot; will expect to collect the metrics by making an HTTP request, facilities are provided to yield a PSGI application that the containing program can embed in its own structure to provide the results, or the application can generate a plain-text result directly and serve them by its own means.</p> <h3>Metrics::Any</h3>
<p>For more flexibility of metrics reporting, other modules may wish to use Metrics::Any as an abstraction interface instead of directly using this API.</p>
<p>By using &quot;Metrics::Any&quot; instead, the module does not directly depend on &quot;Net::Prometheus&quot;, and in addition program ultimately using the module gets the flexibility to use Prometheus (via Metrics::Any::Adapter::Prometheus) or use another reporting system via a different adapter.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $prometheus = Net::Prometheus-&gt;new;
</pre>
<p>Returns a new &quot;Net::Prometheus&quot; instance.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>disable_process_collector =&gt; BOOL</dt> 
<dd>If present and true, this instance will not load the default process collector from Net::Prometheus::ProcessCollector. If absent or false, such a collector will be loaded by default.</dd> 
<dt>disable_perl_collector =&gt; BOOL</dt> 
<dd>If present and true, this instance will not load perl-specific collector from Net::Prometheus::PerlCollector. If absent or false this collector is loaded by default. <p>These two options are provided for testing purposes, or for specific use-cases where such features are not required. Usually it's best just to leave these enabled.</p> </dd>
</dl> <h2>METHODS</h2> <h3>register</h3>
<pre>   $collector = $prometheus-&gt;register( $collector );
</pre>
<p>Registers a new collector to be collected from by the &quot;render&quot; method. The collector instance itself is returned, for convenience.</p> <h3>unregister</h3>
<pre>   $prometheus-&gt;unregister( $collector );
</pre>
<p>Removes a previously-registered collector.</p> <h3>new_gauge</h3>
<pre>   $gauge = $prometheus-&gt;new_gauge( %args );
</pre>
<p>Constructs a new Net::Prometheus::Gauge using the arguments given and registers it with the exporter. The newly-constructed gauge is returned.</p> <h3>new_counter</h3>
<pre>   $counter = $prometheus-&gt;new_counter( %args );
</pre>
<p>Constructs a new Net::Prometheus::Counter using the arguments given and registers it with the exporter. The newly-constructed counter is returned.</p> <h3>new_summary</h3>
<pre>   $summary = $prometheus-&gt;new_summary( %args );
</pre>
<p>Constructs a new Net::Prometheus::Summary using the arguments given and registers it with the exporter. The newly-constructed summary is returned.</p> <h3>new_histogram</h3>
<pre>   $histogram = $prometheus-&gt;new_histogram( %args );
</pre>
<p>Constructs a new Net::Prometheus::Histogram using the arguments given and registers it with the exporter. The newly-constructed histogram is returned.</p> <h3>new_metricgroup</h3>
<pre>   $group = $prometheus-&gt;new_metricgroup( %args );
</pre>
<p>Returns a new Metric Group instance as a convenience for registering multiple metrics using the same &quot;namespace&quot; and &quot;subsystem&quot; arguments. Takes the following named arguments:</p>
<dl> 
<dt>namespace =&gt; STR</dt> 
 
<dt>subsystem =&gt; STR</dt> 
<dd>String values to pass by default into new metrics the group will construct.</dd>
</dl>
<p>Once constructed, the group acts as a proxy to the other &quot;new_*&quot; methods, passing in these values as overrides.</p>

<pre>   $gauge = $group-&gt;new_gauge( ... );
   $counter = $group-&gt;new_counter( ... );
   $summary = $group-&gt;new_summary( ... );
   $histogram = $group-&gt;new_histogram( ... );
</pre> <h3>collect</h3>
<pre>   @metricsamples = $prometheus-&gt;collect( $opts );
</pre>
<p>Returns a list of &quot;MetricSamples&quot; in Net::Prometheus::Types obtained from all of the currently-registered collectors.</p> <h3>render</h3>
<pre>   $str = $prometheus-&gt;render;
</pre>
<p>Returns a string in the Prometheus text exposition format containing the current values of all the registered metrics.</p>

<pre>   $str = $prometheus-&gt;render( { options =&gt; &quot;for collectors&quot; } );
</pre>
<p>An optional HASH reference may be provided; if so it will be passed into the &quot;collect&quot; method of every registered collector.</p>
<p>Values that are set to &quot;undef&quot; will be absent from the output (this usually applies to gauges). Values set to NaN will be rendered as &quot;NaN&quot;.</p> <h3>handle</h3>
<pre>   $response = $prometheus-&gt;handle( $request );
</pre>
<p>Given an HTTP request in an HTTP::Request instance, renders the metrics in response to it and returns an HTTP::Response instance.</p>
<p>This application will respond to any &quot;GET&quot; request, and reject requests for any other method. If a query string is present on the URI it will be parsed for collector options to pass into the &quot;render&quot; method.</p>
<p>This method is useful for integrating metrics into an existing HTTP server application which uses these objects. For example:</p>

<pre>   my $prometheus = Net::Prometheus-&gt;new;
   sub serve_request
   {
      my ( $request ) = @_;
      if( $request-&gt;uri-&gt;path eq &quot;/metrics&quot; ) {
         return $prometheus-&gt;handle( $request );
      }
      ...
   }
</pre> <h3>psgi_app</h3>
<pre>   $app = $prometheus-&gt;psgi_app;
</pre>
<p>Returns a new PSGI application as a &quot;CODE&quot; reference. This application will render the metrics in the Prometheus text exposition format, suitable for scraping by the Prometheus collector.</p>
<p>This application will respond to any &quot;GET&quot; request, and reject requests for any other method. If a &quot;QUERY_STRING&quot; is present in the environment it will be parsed for collector options to pass into the &quot;render&quot; method.</p>
<p>This method is useful for integrating metrics into an existing HTTP server application which is uses or is based on PSGI. For example:</p>

<pre>   use Plack::Builder;
   my $prometheus = Net::Prometheus::-&gt;new;
   builder {
      mount &quot;/metrics&quot; =&gt; $prometheus-&gt;psgi_app;
      ...
   }
</pre> <h3>export_to_Future_IO</h3>
<pre>   $f = $prometheus-&gt;export_to_Future_IO( %args );
</pre>
<p>Performs the necessary steps to create a minimal HTTP server for exporting metrics over HTTP, by using Future::IO directly. This requires &quot;Future::IO&quot; version 0.11 or above, and a containing process that has already loaded a non-default loop implementation that supports multiple filehandles.</p>
<p>This new server will listen on its own port number for any incoming request, and will serve metrics regardless of path.</p>
<p>This server is a very small, minimal implementation just sufficient to support &quot;prometheus&quot; itself, or simple tools like &quot;wget&quot;, &quot;curl&quot; or perhaps a web-browser for manual inspection. It is not intended to be a fully-featured HTTP server and certainly does not support many HTTP features at all.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>port =&gt; INT</dt> 
<dd>Port number on which to listen for incoming HTTP requests.</dd>
</dl>
<p>The returned Future instance will remain pending for the entire lifetime of the process. If the containing program has nothing else to do it can call the &quot;await&quot; method on it, or else combine it with other toplevel event futures it is using for its own purposes.</p> <h3>export_to_IO_Async</h3>
<pre>   $prometheus-&gt;export_to_IO_Async( $loop, %args );
</pre>
<p>Performs the necessary steps to create an HTTP server for exporting metrics over HTTP via IO::Async. This will involve creating a new Net::Async::HTTP::Server instance added to the loop.</p>
<p>This new server will listen on its own port number for any incoming request, and will serve metrics regardless of path.</p>
<p>Note this should only be used in applications that don't otherwise have an HTTP server, such as self-contained monitoring exporters or exporting metrics as a side-effect of other activity. For existing HTTP server applications it is better to integrate with the existing request/response processing of the application, such as by using the &quot;handle&quot; or &quot;psgi_app&quot; methods.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>port =&gt; INT</dt> 
<dd>Port number on which to listen for incoming HTTP requests.</dd>
</dl> <h2>COLLECTORS</h2>
<p>The toplevel &quot;Net::Prometheus&quot; object stores a list of &quot;collector&quot; instances, which are used to generate the values that will be made visible via the &quot;render&quot; method. A collector can be any object instance that has a method called &quot;collect&quot;, which when invoked is passed no arguments and expected to return a list of &quot;MetricSamples&quot; in Net::Prometheus::Types structures.</p>

<pre>   @metricsamples = $collector-&gt;collect( $opts )
</pre>
<p>The Net::Prometheus::Metric class is already a valid collector (and hence, so too are the individual metric type subclasses). This interface allows the creation of new custom collector objects, that more directly collect information to be exported.</p>
<p>Collectors might choose to behave differently in the presence of some specifically-named option; typically to provide extra detail not normally provided (maybe at the expense of extra processing time to calculate it). Collectors must not complain about the presence of unrecognised options; the hash is shared among all potential collectors.</p> <h2>TODO</h2>
<ul> <li>Histogram/Summary 'start_timer' support</li> <li>Add other &quot;export_to_*&quot; methods for other event systems and HTTP-serving frameworks, e.g. Mojo.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
