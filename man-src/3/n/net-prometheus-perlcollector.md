---
title: "Net::Prometheus::PerlCollector(3)"
name: "net-prometheus-perlcollector"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus-perlcollector/"
description: "\"Net::Prometheus::PerlCollector\" – obtain statistics about the perl interpreter"
---

<p>&quot;Net::Prometheus::PerlCollector&quot; – obtain statistics about the perl interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Prometheus;
   use Net::Prometheus::PerlCollector;
   my $client = Net::Prometheus-&gt;new;
   $client-&gt;register( Net::Prometheus::PerlCollector-&gt;new );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a class that collects metrics about the perl interpreter itself.</p> <h3>Metrics</h3>
<p>The following metrics are collected:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;perl_info&quot; <p>An info gauge (i.e. whose value is always 1) with a &quot;version&quot; label giving the perl interpreter version</p>  <pre>   # HELP perl_info Information about the Perl interpreter
   # TYPE perl_info gauge
   perl_info{version=&quot;5.30.0&quot;} 1
    </pre> </dd>
</dl>
<p>If the optional XS module was compiled at build time, the following extra are also reported:</p>
<ul> <li>&quot;perl_heap_arenas&quot; <p>A gauge giving the number of arenas the heap is split into.</p> </li> <li>&quot;perl_heap_svs&quot; <p>A gauge giving the total number of SVs allocated on the heap.</p> </li>
</ul>

<pre>   # HELP perl_heap_arenas Number of arenas in the Perl heap
   # TYPE perl_heap_arenas gauge
   perl_heap_arenas 159
   # HELP perl_heap_svs Number of SVs in the Perl heap
   # TYPE perl_heap_svs gauge
   perl_heap_svs 26732
</pre>
<p>Note that the way these metrics are collected requires counting them all every time. While this code is relatively efficient, it is still a linear scan, and may itself cause some slowdown of the process at the time it is collected, if the heap has grown very large, containing a great number of SVs.</p>
<p>Extra detail can be obtained about the types of heap objects by setting</p>

<pre>   $Net::Prometheus::PerlCollector::DETAIL = 1;
</pre>
<p>This will be slightly more expensive to count, but will yield in addition a detailed breakdown by object type.</p>

<pre>   # HELP perl_heap_svs_by_type Number of SVs classified by type
   # TYPE perl_heap_svs_by_type gauge
   perl_heap_svs_by_type{type=&quot;ARRAY&quot;} 2919
   perl_heap_svs_by_type{type=&quot;CODE&quot;} 1735
   perl_heap_svs_by_type{type=&quot;GLOB&quot;} 2647
   perl_heap_svs_by_type{type=&quot;HASH&quot;} 470
   perl_heap_svs_by_type{type=&quot;INVLIST&quot;} 68
   perl_heap_svs_by_type{type=&quot;IO&quot;} 12
   perl_heap_svs_by_type{type=&quot;NULL&quot;} 8752
   perl_heap_svs_by_type{type=&quot;REGEXP&quot;} 171
   perl_heap_svs_by_type{type=&quot;SCALAR&quot;} 9958
</pre>
<p>This level of detail is unlikely to be useful for most generic production purposes but may be helpful to set in specific processes when investigating specific memory-related issues for a limited time.</p>
<p>For an even greater level of detail, set the value to 2 to additionally obtain another breakdown of blessed objects by class:</p>

<pre>   # HELP perl_heap_svs_by_class Number of SVs classified by class
   # TYPE perl_heap_svs_by_class gauge
   ...
   perl_heap_svs_by_class{class=&quot;Net::Prometheus&quot;} 1
   perl_heap_svs_by_class{class=&quot;Net::Prometheus::PerlCollector&quot;} 1
   perl_heap_svs_by_class{class=&quot;Net::Prometheus::ProcessCollector::linux&quot;} 1
</pre>
<p>Note that this will yield a large amount of output for any non-trivially sized program, so should only be enabled under carefully-controlled conditions.</p>
<p>The value of this variable can be overridden on a per-collection basis by passing the option</p>

<pre>   Net::Prometheus-&gt;render( { perl_collector_detail =&gt; 1 } );  # or 2
</pre>
<p>This may be more convenient for short-term traces from exporters that parse HTTP query parameters into collector options.</p>

<pre>   GET .../metrics?perl_collector_detail=1
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
