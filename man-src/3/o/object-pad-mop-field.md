---
title: "Object::Pad::MOP::Field(3)"
name: "object-pad-mop-field"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-pad-mop-field/"
description: "\"Object::Pad::MOP::Field\" – meta-object representation of data field of a \"Object::Pad\" class"
---

<p>&quot;Object::Pad::MOP::Field&quot; – meta-object representation of data field of a &quot;Object::Pad&quot; class</p> <h2>DESCRIPTION</h2>
<p>Instances of this class represent a data field of a class implemented by Object::Pad. Accessors provide information about the field. The special &quot;value&quot; method allows access to the value of the given field on instances of its class, letting the meta-object be used as a proxy to it.</p>
<p>This API should be considered <b>experimental</b>, and will emit warnings to that effect. They can be silenced with</p>

<pre>   use Object::Pad qw( :experimental(mop) );
</pre> <h2>METHODS</h2> <h3>name</h3>
<pre>   $name = $metafield-&gt;name;
</pre>
<p>Returns the name of the field, as a plain string including the leading sigil character.</p> <h3>sigil</h3>
<pre>   $sigil = $metafield-&gt;sigil;
</pre>
<p><i>Since version 0.56.</i></p>
<p>Returns the first character of the field name, giving just its leading sigil.</p> <h3>class</h3>
<pre>   $metaclass = $metafield-&gt;class;
</pre>
<p>Returns the Object::Pad::MOP::Class instance representing the class of which this field is a member.</p> <h3>value</h3>
<pre>   $current = $metafield-&gt;value( $instance );
   @current = $metafield-&gt;value( $instance );
   %current = $metafield-&gt;value( $instance );
</pre>
<p>An accessor method which returns the current value of the field from an object instance.</p>

<pre>   $metafield-&gt;value( $instance ) = $new;
</pre>
<p>On scalar fields, this method can also act as an lvalue mutator allowing a new value to be set.</p> <h3>has_attribute</h3>
<pre>   $exists = $metafield-&gt;has_attribute( $name );
</pre>
<p><i>Since version 0.57.</i></p>
<p>Returns a boolean indicating whether the named attribute has been attached to the field. The attribute name should not include the leading colon (&quot;:&quot;) character.</p> <h3>get_attribute_value</h3>
<pre>   $value = $metafield-&gt;get_attribute_value( $name );
</pre>
<p><i>Since version 0.57.</i></p>
<p>Returns the stored value of an attached attribute, if one exists. If the attribute has not been attached then an exception is thrown.</p>
<p>Note that most core-defined attributes will either store no data at all, or a method name string. This accessor method is provided largely for the benefit of obtaining data defined by third-party attributes, which may more clearly define how that data is generated and used.</p> <h3>get_attribute_values</h3>
<pre>   @values = $metafield-&gt;get_attribute_values( $name );
</pre>
<p><i>Since version 0.66.</i></p>
<p>Returns all the stored values of an attached attribute, if one exists. If the attribute has not been attached then an exception is thrown.</p>
<p>This allows inspection of stored attribute values if it makes meaningful sense for the attribute to be applied multiple times to the same field. This is unlikely to be useful for core-defined attributes, but may be meaningful for third-party attributes.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
