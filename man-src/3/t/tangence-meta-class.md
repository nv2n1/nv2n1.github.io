---
title: "Tangence::Meta::Class(3)"
name: "tangence-meta-class"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-meta-class/"
description: "\"Tangence::Meta::Class\" – structure representing one \"Tangence\" class"
---

<p>&quot;Tangence::Meta::Class&quot; – structure representing one &quot;Tangence&quot; class</p> <h2>DESCRIPTION</h2>
<p>This data structure object stores information about one Tangence class. Once constructed and defined, such objects are immutable.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $class = Tangence::Meta::Class-&gt;new( name =&gt; $name )
</pre>
<p>Returns a new instance representing the given name.</p> <h3>define</h3>
<pre>   $class-&gt;define( %args )
</pre>
<p>Provides a definition for the class.</p>
<dl> 
<dt>methods =&gt; HASH</dt> 
 
<dt>events =&gt; HASH</dt> 
 
<dt>properties =&gt; HASH</dt> 
<dd>Optional HASH references containing metadata about methods, events and properties, as instances of Tangence::Meta::Method, Tangence::Meta::Event or Tangence::Meta::Property.</dd> 
<dt>superclasses =&gt; ARRAY</dt> 
<dd>Optional ARRAY reference containing superclasses as &quot;Tangence::Meta::Class&quot; references.</dd>
</dl> <h2>ACCESSORS</h2> <h3>defined</h3>
<pre>   $defined = $class-&gt;defined
</pre>
<p>Returns true if a definintion for the class has been provided using &quot;define&quot;.</p> <h3>name</h3>
<pre>   $name = $class-&gt;name
</pre>
<p>Returns the name of the class</p> <h3>perlname</h3>
<pre>   $perlname = $class-&gt;perlname
</pre>
<p>Returns the perl name of the class. This will be the Tangence name, with dots replaced by double colons (&quot;::&quot;).</p> <h3>direct_superclasses</h3>
<pre>   @superclasses = $class-&gt;direct_superclasses
</pre>
<p>Return the direct superclasses in a list of &quot;Tangence::Meta::Class&quot; references.</p> <h3>direct_methods</h3>
<pre>   $methods = $class-&gt;direct_methods
</pre>
<p>Return the methods that this class directly defines (rather than inheriting from superclasses) as a HASH reference mapping names to Tangence::Meta::Method instances.</p> <h3>direct_events</h3>
<pre>   $events = $class-&gt;direct_events
</pre>
<p>Return the events that this class directly defines (rather than inheriting from superclasses) as a HASH reference mapping names to Tangence::Meta::Event instances.</p> <h3>direct_properties</h3>
<pre>   $properties = $class-&gt;direct_properties
</pre>
<p>Return the properties that this class directly defines (rather than inheriting from superclasses) as a HASH reference mapping names to Tangence::Meta::Property instances.</p> <h2>AGGREGATE ACCESSORS</h2>
<p>The following accessors inspect the full inheritance tree of this class and all its superclasses</p> <h3>superclasses</h3>
<pre>   @superclasses = $class-&gt;superclasses
</pre>
<p>Return all the superclasses in a list of unique &quot;Tangence::Meta::Class&quot; references.</p> <h3>methods</h3>
<pre>   $methods = $class-&gt;methods
</pre>
<p>Return all the methods available to this class as a HASH reference mapping names to Tangence::Meta::Method instances.</p> <h3>method</h3>
<pre>   $method = $class-&gt;method( $name )
</pre>
<p>Return the named method as a Tangence::Meta::Method instance, or &quot;undef&quot; if no such method exists.</p> <h3>events</h3>
<pre>   $events = $class-&gt;events
</pre>
<p>Return all the events available to this class as a HASH reference mapping names to Tangence::Meta::Event instances.</p> <h3>event</h3>
<pre>   $event = $class-&gt;event( $name )
</pre>
<p>Return the named event as a Tangence::Meta::Event instance, or &quot;undef&quot; if no such event exists.</p> <h3>properties</h3>
<pre>   $properties = $class-&gt;properties
</pre>
<p>Return all the properties available to this class as a HASH reference mapping names to Tangence::Meta::Property instances.</p> <h3>property</h3>
<pre>   $property = $class-&gt;property( $name )
</pre>
<p>Return the named property as a Tangence::Meta::Property instance, or &quot;undef&quot; if no such property exists.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
