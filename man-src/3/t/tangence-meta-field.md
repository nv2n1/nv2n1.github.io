---
title: "Tangence::Meta::Field(3)"
name: "tangence-meta-field"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-meta-field/"
description: "\"Tangence::Meta::Field\" – structure representing one \"Tangence\" structure field"
---

<p>&quot;Tangence::Meta::Field&quot; – structure representing one &quot;Tangence&quot; structure field</p> <h2>DESCRIPTION</h2>
<p>This data structure object stores information about one field of a Tangence structure. Once constructed, such objects are immutable.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $field = Tangence::Meta::Field-&gt;new( %args )
</pre>
<p>Returns a new instance initialised by the given fields.</p>
<dl> 
<dt>name =&gt; STRING</dt> 
<dd>Name of the field</dd> 
<dt>type =&gt; STRING</dt> 
<dd>Type of the field as a Tangence::Meta::Type reference</dd>
</dl> <h2>ACCESSORS</h2> <h3>name</h3>
<pre>   $name = $field-&gt;name
</pre>
<p>Returns the name of the field</p> <h3>type</h3>
<pre>   $type = $field-&gt;type
</pre>
<p>Return the type as a Tangence::Meta::Type reference.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
