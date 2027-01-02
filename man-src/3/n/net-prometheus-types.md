---
title: "Net::Prometheus::Types(3)"
name: "net-prometheus-types"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus-types/"
description: "\"Net::Prometheus::Types\" – a collection of support structure types"
---

<p>&quot;Net::Prometheus::Types&quot; – a collection of support structure types</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Prometheus::Types qw( Sample );
   my $ob = Sample( variable =&gt; [], 123 );
   print "The sample relates to a variable called ", $ob-&gt;varname;</code></pre><h2>DESCRIPTION</h2>
<p>This package contains some simple support structures that assist with other parts of the Net::Prometheus distribution.</p>
<p>Each type is exported as a constructor function.</p> <h2>TYPES</h2> <h3>Sample</h3>
<p>This structure represents an individual value sample; associating a numerical value with a named variable and set of label values.</p>

<pre>   $sample = Sample( $varname, $labels, $value )
</pre>
<p><i>varname</i></p>

<pre>   $varname = $sample-&gt;varname
</pre>
<p>The string variable name. This is the basic name, undecorated by label values.</p>
<p><i>labels</i></p>

<pre>   $labels = $sample-&gt;labels
</pre>
<p>A reference to an even-sized ARRAY containing name/value pairs for the labels. Label values should be raw unescaped strings.</p>
<p><i>value</i></p>

<pre>   $sample-&gt;value
</pre>
<p>The numerical value observed.</p> <h3>MetricSamples</h3>
<p>This structure represents all the samples made about a given metric, including metadata about the metric itself.</p>

<pre>   $samples = MetricSamples( $fullname, $type, $help, $samples )
</pre>
<p><i>fullname</i></p>
<p>A string giving the fullname of the metric.</p>
<p><i>type</i></p>
<p>A string, one of 'gauge', 'counter', 'summary' or 'histogram'.</p>
<p><i>help</i></p>
<p>A string containing the descriptive help message text.</p>
<p><i>samples</i></p>
<p>A reference to an ARRAY containing individual &quot;Sample&quot; instances.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
