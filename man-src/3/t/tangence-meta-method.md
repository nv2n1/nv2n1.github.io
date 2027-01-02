---
title: "Tangence::Meta::Method(3)"
name: "tangence-meta-method"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-meta-method/"
description: "\"Tangence::Meta::Method\" – structure representing one \"Tangence\" method"
---

<p>&quot;Tangence::Meta::Method&quot; – structure representing one &quot;Tangence&quot; method</p> <h2>DESCRIPTION</h2>
<p>This data structure object stores information about one Tangence class method. Once constructed, such objects are immutable.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $method = Tangence::Meta::Method-&gt;new( %args )
</pre>
<p>Returns a new instance initialised by the given arguments.</p>
<dl> 
<dt>class =&gt; Tangence::Meta::Class</dt> 
<dd>Reference to the containing class</dd> 
<dt>name =&gt; STRING</dt> 
<dd>Name of the method</dd> 
<dt>arguments =&gt; ARRAY</dt> 
<dd>Optional ARRAY reference containing arguments as Tangence::Meta::Argument references.</dd> 
<dt>ret =&gt; STRING</dt> 
<dd>Optional string giving the return value type as a Tangence::Meta::Type reference</dd>
</dl> <h2>ACCESSORS</h2> <h3>class</h3>
<pre>   $class = $method-&gt;class
</pre>
<p>Returns the class the method is a member of</p> <h3>name</h3>
<pre>   $name = $method-&gt;name
</pre>
<p>Returns the name of the class</p> <h3>arguments</h3>
<pre>   @arguments = $method-&gt;arguments
</pre>
<p>Return the arguments in a list of Tangence::Meta::Argument references.</p> <h3>argtype</h3>
<pre>   @argtypes = $method-&gt;argtypes
</pre>
<p>Return the argument types in a list of Tangence::Meta::Type references.</p> <h3>ret</h3>
<pre>   $ret = $method-&gt;ret
</pre>
<p>Returns the return type as a Tangence::Meta::Type reference or &quot;undef&quot; if the method does not return a value.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
