---
title: "Tangence::Type(3)"
name: "tangence-type"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-type/"
description: "\"Tangence::Type\" – represent a \"Tangence\" value type"
---

<p>&quot;Tangence::Type&quot; – represent a &quot;Tangence&quot; value type</p> <h2>DESCRIPTION</h2>
<p>Objects in this class represent individual types that are sent over the wire in Tangence messages. This is a subclass of Tangence::Meta::Type which provides additional methods that may be useful in server or client implementations.</p> <h2>CONSTRUCTOR</h2> <h3>make</h3>
<pre>   $type = Tangence::Type-&gt;make( $primitive_sig );
</pre>
<p>Returns an instance to represent a primitive type of the given signature.</p>

<pre>   $type = Tangence::Type-&gt;make( list =&gt; $member_type );
   $type = Tangence::Type-&gt;make( dict =&gt; $member_type );
</pre>
<p>Returns an instance to represent a list or dict aggregation containing members of the given type.</p> <h2>METHODS</h2> <h3>default_value</h3>
<pre>   $value = $type-&gt;default_value;
</pre>
<p>Returns a value suitable to use as an initial value for object properties.</p> <h3>pack_value</h3>
<pre>   $type-&gt;pack_value( $message, $value );
</pre>
<p>Appends a value of this type to the end of a Tangence::Message.</p> <h3>unpack_value</h3>
<pre>   $value = $type-&gt;unpack_value( $message );
</pre>
<p>Removes a value of this type from the start of a Tangence::Message.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
