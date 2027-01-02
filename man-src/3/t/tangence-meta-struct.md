---
title: "Tangence::Meta::Struct(3)"
name: "tangence-meta-struct"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-meta-struct/"
description: "\"Tangence::Meta::Struct\" – structure representing one \"Tangence\" structure type"
---

<p>&quot;Tangence::Meta::Struct&quot; – structure representing one &quot;Tangence&quot; structure type</p> <h2>DESCRIPTION</h2>
<p>This data structure stores information about one Tangence structure type. Once constructed and defined, such objects are immutable.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $struct = Tangence::Meta::Struct-&gt;new( name =&gt; $name )
</pre>
<p>Returns a new instance representing the given name.</p> <h3>define</h3>
<pre>   $struct-&gt;define( %args )
</pre>
<p>Provides a definition for the structure.</p>
<dl> 
<dt>fields =&gt; ARRAY</dt> 
<dd>ARRAY reference containing metadata about the structure's fields, as instances of Tangence::Meta::Field.</dd>
</dl> <h2>ACCESSORS</h2> <h3>defined</h3>
<pre>   $defined = $struct-&gt;defined
</pre>
<p>Returns true if a definition of the structure has been provided using &quot;define&quot;.</p> <h3>name</h3>
<pre>   $name = $struct-&gt;name
</pre>
<p>Returns the name of the structure</p> <h3>fields</h3>
<pre>   @fields = $struct-&gt;fields
</pre>
<p>Returns a list of the fields defined on the structure, in their order of definition.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
