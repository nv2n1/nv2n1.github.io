---
title: "Tangence::Meta::Type(3)"
name: "tangence-meta-type"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-meta-type/"
description: "\"Tangence::Meta::Type\" – structure representing one \"Tangence\" value type"
---

<p>&quot;Tangence::Meta::Type&quot; – structure representing one &quot;Tangence&quot; value type</p> <h2>DESCRIPTION</h2>
<p>This data structure object represents information about a type, such as a method or event argument, a method return value, or a property element type.</p>
<p>Due to their simple contents and immutable nature, these objects may be implemented as singletons. Repeated calls to the constructor method for the same type name will yield the same instance.</p> <h2>CONSTRUCTOR</h2> <h3>make</h3>
<pre>   $type = Tangence::Meta::Type-&gt;make( $primitive )
</pre>
<p>Returns an instance to represent the given primitive type signature.</p>

<pre>   $type = Tangence::Meta::Type-&gt;make( $aggregate =&gt; $member_type )
</pre>
<p>Returns an instance to represent the given aggregation of the given type instance.</p> <h3>make _from_sig</h3>
<pre>   $type = Tangence::Meta::Type-&gt;make_from_sig( $sig )
</pre>
<p>Parses the given full Tangence type signature and returns an instance to represent it.</p> <h2>ACCESSORS</h2> <h3>aggregate</h3>
<pre>   $agg = $type-&gt;aggregate
</pre>
<p>Returns &quot;prim&quot; for primitive types, or the aggregation name for list and dict aggregate types.</p> <h3>member_type</h3>
<pre>   $member_type = $type-&gt;member_type
</pre>
<p>Returns the member type for aggregation types. Throws an exception for primitive types.</p> <h3>sig</h3>
<pre>   $sig = $type-&gt;sig
</pre>
<p>Returns the Tangence type signature for the type.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
