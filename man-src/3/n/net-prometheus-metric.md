---
title: "Net::Prometheus::Metric(3)"
name: "net-prometheus-metric"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus-metric/"
description: "\"Net::Prometheus::Metric\" – the base class for observed metrics"
---

<p>&quot;Net::Prometheus::Metric&quot; – the base class for observed metrics</p> <h2>DESCRIPTION</h2>
<p>This class provides the basic methods shared by the concrete subclasses,</p>
<ul> <li>Net::Prometheus::Gauge - a snapshot value-reporting metric</li> <li>Net::Prometheus::Counter - a monotonically-increasing counter metric</li> <li>Net::Prometheus::Summary - summarise individual numeric observations</li> <li>Net::Prometheus::Histogram - count the distribution of numeric observations</li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $metric = Net::Prometheus::Metric-&gt;new(
      name =&gt; $name,
      help =&gt; $help,
   );
</pre>
<p>The constructor is not normally used directly by instrumented code. Instead it is more common to use one of the &quot;new_*&quot; methods on the containing Net::Prometheus client instance so that the new metric is automatically registered as a collector, and gets exported by the render method.</p>

<pre>   $metric = $prometheus-&gt;new_counter(
      name =&gt; $name,
      help =&gt; $help,
   );
</pre>
<p>In either case, it returns a newly-constructed metric.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>namespace =&gt; STR</dt> 
 
<dt>subsystem =&gt; STR</dt> 
<dd>Optional strings giving the namespace and subsystem name parts of the variable name.</dd> 
<dt>name =&gt; STR</dt> 
<dd>The basename of the exported variable.</dd> 
<dt>help =&gt; STR</dt> 
<dd>Descriptive help text for the variable.</dd> 
<dt>labels =&gt; ARRAY of STR</dt> 
<dd>Optional ARRAY reference giving the names of labels for the metric.</dd>
</dl> <h2>METHODS</h2> <h3>fullname</h3>
<pre>   $fullname = $metric-&gt;fullname;
</pre>
<p>Returns the full name for the metric. This is formed by joining any of the defined values for &quot;namespace&quot;, &quot;subsystem&quot; and &quot;name&quot; with '_'.</p> <h3>labelcount</h3>
<pre>   $labels = $metric-&gt;labelcount;
</pre>
<p>Returns the number of labels defined for this metric.</p> <h3>labels</h3>
<pre>   $child = $metric-&gt;labels( @values );
   $child = $metric-&gt;labels( { name =&gt; $value, name =&gt; $value, ... } );
</pre>
<p>Returns a child metric to represent the general one with the given set of labels. The label values may be provided either in a list corresponding to the list of label names given at construction time, or by name in a single HASH reference.</p>
<p>The child instance supports the same methods to control the value of the reported metric as the parent metric object, except that any label values are already provided.</p>
<p>This object may be cached for efficiency.</p> <h3>make_sample</h3>
<pre>   $sample = $metric-&gt;make_sample( $suffix, $labelkey, $value, $extralabels );
</pre>
<p>Returns a new &quot;Sample&quot; in Net::Prometheus::Types structure to represent the given value, by expanding the opaque $labelkey value into its actual label names and values and appending the given suffix (which may be an empty string) to the metric's fullname. If provided, the suffix will be separated by an underscore '_'. If provided, $extralabels provides more label names and values to be added to the sample.</p> <h3>samples</h3>
<pre>   @samples = $metric-&gt;samples;
</pre>
<p>An abstract method in this class, this method is intended to be overridden by subclasses.</p>
<p>Called during the value collection process, this method should return a list of &quot;Sample&quot; in Net::Prometheus::Types instances containing the values to report from this metric.</p> <h3>remove</h3>
<pre>   $metric-&gt;remove( @values );
   $metric-&gt;remove( { name =&gt; $value, name =&gt; $value, ... } );
</pre>
<p><i>Since version 0.14.</i></p>
<p>Removes a single labelset from the metric. This stops it being reported by future calls to &quot;samples&quot;.</p> <h3>clear</h3>
<pre>   $metric-&gt;clear;
</pre>
<p><i>Since version 0.14.</i></p>
<p>Removes all the labelsets from the metric, resetting it back to an initial empty state.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
