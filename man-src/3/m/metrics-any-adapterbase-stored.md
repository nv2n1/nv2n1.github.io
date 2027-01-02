---
title: "Metrics::Any::AdapterBase::Stored(3)"
name: "metrics-any-adapterbase-stored"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metrics-any-adapterbase-stored/"
description: "\"Metrics::Any::AdapterBase::Stored\" – a base class for metrics adapters which store values"
---

<p>&quot;Metrics::Any::AdapterBase::Stored&quot; – a base class for metrics adapters which store values</p> <h2>DESCRIPTION</h2>
<p>This base class assists in creating Metrics::Any::Adapter classes which store values of reported metrics directly. These can then be retrieved later by the containing application, or the subclass code, by using the &quot;walk&quot; method.</p>
<p>This base class internally stores counter and gauge metrics as single scalar values directly. In order to provide flexibility for a variety of use-cases, it requires assistance from the implementing class on how to store distribution and timer metrics. The implementing class should provide these methods, returning whatever values it wishes to implement them with. These values are stored by the base class, and handed back as part of the &quot;walk&quot; method.</p>
<p>The base class stores a value for each unique set of labels and values on every metric; the subclass does not need to handle this.</p> <h2>METHODS</h2> <h3>walk</h3>
<pre>   $stored-&gt;walk( $code )
      $code-&gt;( $type, $name, $labels, $value )
</pre>
<p>Given a CODE reference, this method invokes it once per labelset of every stored metric.</p>
<p>For each labelset, $type will give the metric type (as a string, either &quot;counter&quot;, &quot;distribution&quot;, &quot;gauge&quot; or &quot;timer&quot;), $name gives the name it was registered with, $labels will be a reference to an even-sized array containing label names and values.</p>
<p>For counter and gauge metrics, $value will be a numerical scalar giving the current value. For distribution and timer metrics, $value will be whatever the implementing class's corresponding &quot;store_distribution&quot; or &quot;store_timer&quot; method returns for them.</p> <h3>clear_values</h3>
<pre>   $stored-&gt;clear_values
</pre>
<p>Clears all of the metric storage. Every labelset of every metric is deleted. The metric definitions themselves remain.</p> <h2>REQUIRED METHODS</h2> <h3>store_distribution</h3> <h3>store_timer</h3>
<pre>   $storage = $stored-&gt;store_distribution( $storage, $amount )
   $storage = $stored-&gt;store_timer( $storage, $duration )
</pre>
<p>The implementing class must provide these two methods to assist in the management of storage for distribution and timer metrics.</p>
<p>When a new observation for the metric is required, the method will be invoked, passing in the currently-stored perl value for the given metric and label values, and the new observation. Whatever the method returns is stored by the base class, to be passed in next time or used by the &quot;walk&quot; method.</p>
<p>The base class stores this value directly and does not otherwise interact with it; letting the implementing class decide what is best. For example, a simple implementation may just store every observation individually by pushing them into an array; so the $storage would be an ARRAY reference:</p>

<pre>   sub store_distribution
   {
      my $self = shift;
      my ( $storage, $amount ) = @_;
      push @$storage, $amount;
      return $storage;
   }
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
