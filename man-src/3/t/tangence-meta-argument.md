---
title: "Tangence::Meta::Argument(3)"
name: "tangence-meta-argument"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-meta-argument/"
description: "\"Tangence::Meta::Argument\" – structure representing one \"Tangence\" method or event argument"
---

<p>&quot;Tangence::Meta::Argument&quot; – structure representing one &quot;Tangence&quot; method or event argument</p> <h2>DESCRIPTION</h2>
<p>This data structure object stores information about one argument to a Tangence class method or event. Once constructed, such objects are immutable.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $argument = Tangence::Meta::Argument-&gt;new( %args )
</pre>
<p>Returns a new instance initialised by the given arguments.</p>
<dl> 
<dt>name =&gt; STRING</dt> 
<dd>Name of the argument</dd> 
<dt>type =&gt; STRING</dt> 
<dd>Type of the argument as a Tangence::Meta::Type reference</dd>
</dl> <h2>ACCESSORS</h2> <h3>name</h3>
<pre>   $name = $argument-&gt;name
</pre>
<p>Returns the name of the class</p> <h3>type</h3>
<pre>   $type = $argument-&gt;type
</pre>
<p>Return the type as a Tangence::Meta::Type reference.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
