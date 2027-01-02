---
title: "Net::Prometheus::Registry(3)"
name: "net-prometheus-registry"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus-registry/"
description: "\"Net::Prometheus::Registry\" – a collection of metrics collectors"
---

<p>&quot;Net::Prometheus::Registry&quot; – a collection of metrics collectors</p> <h2>DESCRIPTION</h2>
<p>This class, or instances of it, acts as a simple storage array for instances derived from Net::Prometheus::Metric, known as &quot;collectors&quot;.</p>
<p>A single global collection is stored by the module, accessible via the class methods. Additional collections may be made with the constructor and then accessed by instance methods.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $registry = Net::Prometheus::Registry-&gt;new;
</pre>
<p>Returns a new registry instance.</p> <h2>METHODS</h2> <h3>register</h3>
<pre>   $collector = Net::Prometheus::Registry-&gt;register( $collector );
   $collector = $registry-&gt;register( $collector );
</pre>
<p>Adds a new collector to the registry. The collector instance itself is returned, for convenience of chaining method calls on it.</p> <h3>unregister</h3>
<pre>   Net::Prometheus::Registry-&gt;unregister( $collector );
   $registry-&gt;unregister( $collector );
</pre>
<p>Removes a previously-registered collector.</p> <h3>collectors</h3>
<pre>   @collectors = Net::Prometheus::Registry-&gt;collectors;
   @collectors = $registry-&gt;collectors;
</pre>
<p>Returns a list of the currently-registered collectors.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
