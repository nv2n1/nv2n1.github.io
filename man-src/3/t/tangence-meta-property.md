---
title: "Tangence::Meta::Property(3)"
name: "tangence-meta-property"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-meta-property/"
description: "\"Tangence::Meta::Property\" – structure representing one \"Tangence\" property"
---

<p>&quot;Tangence::Meta::Property&quot; – structure representing one &quot;Tangence&quot; property</p> <h2>DESCRIPTION</h2>
<p>This data structure object stores information about one Tangence class property. Once constructed, such objects are immutable.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $property = Tangence::Meta::Property-&gt;new( %args )
</pre>
<p>Returns a new instance initialised by the given arguments.</p>
<dl> 
<dt>class =&gt; Tangence::Meta::Class</dt> 
<dd>Reference to the containing class</dd> 
<dt>name =&gt; STRING</dt> 
<dd>Name of the property</dd> 
<dt>dimension =&gt; INT</dt> 
<dd>Dimension of the property, as one of the &quot;DIM_*&quot; constants from Tangence::Constants.</dd> 
<dt>type =&gt; STRING</dt> 
<dd>The element type as a Tangence::Meta::Type reference.</dd> 
<dt>smashed =&gt; BOOL</dt> 
<dd>Optional. If true, marks that the property is smashed.</dd>
</dl> <h2>ACCESSORS</h2> <h3>class</h3>
<pre>   $class = $property-&gt;class
</pre>
<p>Returns the class the property is a member of</p> <h3>name</h3>
<pre>   $name = $property-&gt;name
</pre>
<p>Returns the name of the class</p> <h3>dimension</h3>
<pre>   $dimension = $property-&gt;dimension
</pre>
<p>Returns the dimension as one of the &quot;DIM_*&quot; constants.</p> <h3>type</h3>
<pre>   $type = $property-&gt;type
</pre>
<p>Returns the element type as a Tangence::Meta::Type reference.</p> <h3>overall_type</h3>
<pre>   $type = $property-&gt;overall_type
</pre>
<p>Returns the type of the entire collection as a Tangence::Meta::Type reference. For scalar types this will be the element type. For dict types this will be a hash of the array type. For array, queue and objset types this will a list of the element type.</p> <h3>smashed</h3>
<pre>   $smashed = $property-&gt;smashed
</pre>
<p>Returns true if the property is smashed.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
