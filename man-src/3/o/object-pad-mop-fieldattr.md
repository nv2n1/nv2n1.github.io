---
title: "Object::Pad::MOP::FieldAttr(3)"
name: "object-pad-mop-fieldattr"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-pad-mop-fieldattr/"
description: "\"Object::Pad::MOP::FieldAttr\" – meta-object representation of a field attribute for \"Object::Pad\""
---

<p>&quot;Object::Pad::MOP::FieldAttr&quot; – meta-object representation of a field attribute for &quot;Object::Pad&quot;</p> <h2>DESCRIPTION</h2>
<p>This API provides a way for pure-perl implementations of field attributes to be provided. Pure-perl attributes cannot currently add new <i>behaviour</i> to the way that fields work, but they do provide a means for class authors to annotate extra metadata onto fields, that can be queried by other code.</p>
<p>Primilarily this is done by using the &quot;get_attribute_value&quot; in Object::Pad::MOP::Field accessor method on a field metadata instance.</p>
<p>This API should be considered <b>experimental</b>, and will emit warnings to that effect. They can be silenced with</p>

<pre>   use Object::Pad qw( :experimental(custom_field_attr) );
</pre> <h2>METHODS</h2> <h3>register</h3>
<pre>   Object::Pad::MOP::FieldAttr-&gt;register( $name, %args );
</pre>
<p><i>Since version 0.60.</i></p>
<p>Creates a new field attribute of the given name. The name must begin with a capital letter, in order to distinguish this from any of the built-in core attributes, whose names are lowercase.</p>
<p>The attribute is only available if the hints hash contains a key of the name given by the attribute's &quot;permit_hintkey&quot; argument. This would typically be set in the hints hash by the &quot;import&quot; method of the module implementing it, and would be named based on the name of the module providing the attribute:</p>

<pre>   sub import { $^H{&quot;Some::Package::Name/Attrname&quot;} }
</pre>
<p>Takes the following additional named arguments:</p>
<dl> 
<dt>permit_hintkey =&gt; STRING</dt> 
<dd>Required. A string giving a key that must be found in the hints hash (&quot;%^H&quot;) for this attribute name to be visible.</dd> 
<dt>no_value =&gt; BOOL</dt> 
<dd>An optional flag; if set to true then no value is permitted on the attribute's declaration. A compiletime error will be generated if a value is provided</dd> 
<dt>must_value =&gt; BOOL</dt> 
<dd>An optional flag; if set to true then a value is required on the attribute's declaration. A compiletime error will be generated if a value is not provided. <p>If neither of these flags are provided, then a value is optional. It is not permitted to set both flags at once.</p> </dd> 
<dt>apply =&gt; CODE</dt> 
<dd>An optional code reference for a callback function to invoke when the attribute is applied to a field. If present, it is passed the field metadata instance as a Object::Pad::MOP::Field reference, and a string containing the contents of the attribute's parenthesized value. The return value of the callback will be stored as the attribute's value and can be accessed by the &quot;get_attribute_value&quot; method on the field metadata.  <pre>   $result = $apply-&gt;( $fieldmeta, $value )
    </pre> <p>If the &quot;apply&quot; callback is absent then the string value itself is stored.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
