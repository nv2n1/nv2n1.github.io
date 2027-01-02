---
title: "Tangence::Meta::Event(3)"
name: "tangence-meta-event"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-meta-event/"
description: "\"Tangence::Meta::Event\" – structure representing one \"Tangence\" event"
---

<p>&quot;Tangence::Meta::Event&quot; – structure representing one &quot;Tangence&quot; event</p> <h2>DESCRIPTION</h2>
<p>This data structure object stores information about one Tangence class event. Once constructed, such objects are immutable.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $event = Tangence::Meta::Event-&gt;new( %args )
</pre>
<p>Returns a new instance initialised by the given arguments.</p>
<dl> 
<dt>class =&gt; Tangence::Meta::Class</dt> 
<dd>Reference to the containing class</dd> 
<dt>name =&gt; STRING</dt> 
<dd>Name of the event</dd> 
<dt>arguments =&gt; ARRAY</dt> 
<dd>Optional ARRAY reference containing arguments as Tangence::Meta::Argument references.</dd>
</dl> <h2>ACCESSORS</h2> <h3>class</h3>
<pre>   $class = $event-&gt;class
</pre>
<p>Returns the class the event is a member of</p> <h3>name</h3>
<pre>   $name = $event-&gt;name
</pre>
<p>Returns the name of the class</p> <h3>arguments</h3>
<pre>   @arguments = $event-&gt;arguments
</pre>
<p>Return the arguments in a list of Tangence::Meta::Argument references.</p> <h3>argtypes</h3>
<pre>   @argtypes = $event-&gt;argtypes
</pre>
<p>Return the argument types in a list of strings.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
