---
title: "Tangram::Type(3)"
name: "tangram-type"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type/"
description: "Tangram::Type – mapping individual fields"
---

<p>Tangram::Type – mapping individual fields</p> <h2>DESCRIPTION</h2>
<p>Tangram's persistent type system is extensible, allowing you to mount your own types and make them persistent. All you have to do is to register your type and provide mapping code. See Tangram::Type::Extending.</p>
<p>Tangram comes with built-in support for the following types:</p>
<dl> 
<dt><b>Simple Scalar types</b></dt> 
<dd>Supported are strings, integers, real numbers and dates. More types of this ilk are easily added. <p>&quot;string&quot;, &quot;int&quot;, &quot;real&quot;: see Tangram::Type::Scalar</p> <p>&quot;date&quot;, &quot;time&quot;, &quot;datetime&quot;, &quot;dmdatetime&quot;: see &quot;Date/Type/Date/DateTime&quot; in Tangram::Type</p> </dd> 
<dt><b>Compound Structure types</b></dt> 
<dd>&quot;perl_dump&quot;: see Tangram::Type::Dump::Perl. A &quot;perl_dump&quot; structure may contain any structure which Data::Dumper can dump successfully. <p>&quot;storable&quot;: see Tangram::Type::Dump::Storable. Very much like &quot;perl_dump&quot;, but implemented via the `Storable' serialisation engine.</p> <p>&quot;yaml&quot;: see Tangram::Type::Dump::YAML. Very much like &quot;perl_dump&quot;, but implemented via the `YAML' serialisation engine. Doesn't currently work, due to inadequacies in the current Perl YAML implementation.</p> <p><b>NEW in Tangram 2.08</b>:</p> <p>&quot;idbif&quot;: see Tangram::Type::Dump::Any. Like the above, but can combine multiple object properties into a single database column.</p> </dd> 
<dt><b>`Flat' Array &amp; Hash types</b></dt> 
<dd>Note: these are only actually required if you need to be able to query on individual fields inside the array/hash - otherwise, the &quot;perl_dump&quot; or &quot;idbif&quot; mapping is a lot faster and more flexible. <p>&quot;flat_array&quot;: see &quot;Array/Scalar&quot; in Tangram::Type</p> <p>&quot;flat_hash&quot;: see &quot;Hash/Scalar&quot; in Tangram::Type</p> </dd> 
<dt><b>References to other objects</b></dt> 
<dd>&quot;ref&quot;: see Tangram::Type::Ref::FromMany (implementing an <b>N to 1</b> relationship, in which any object can be the referant)</dd> 
<dt><b>Sets of other objects</b></dt> 
<dd>Set relationships are closest to the main type of relationship used in an RDBMS. Avid CompSci students will know that the relational database model is based heavily on `Set Theory', which is a subset of a more general concept of `Categories' - generic couplings of a number of classes. <p>In Perl space, these collections are represented via the Set::Object module. Sets may not have duplicate elements, and cannot contain <i>undef</i> values.</p> <p>&quot;set&quot;: see Tangram::Type::Set::FromMany (implementing an <i>unordered</i> <b>N to N</b> relationship, with all objects sharing a common base class)</p> <p>&quot;iset&quot;: see Tangram::Type::Set::FromOne (implementing an <i>unordered</i> <b>1 to</b> <b>N</b> relationship, with all objects sharing a common base class)</p> </dd> 
<dt><b>Arrays of other objects</b></dt> 
<dd>The addition to Sets, you can have `Arrays' of objects, represented by a standard Perl array in memory. Arrays may contain <i>undef</i> values (in the middle of the list), and the &quot;array&quot; type may contain duplicates (ie, the same element present in separate places in the list). <p>&quot;array&quot; : see Tangram::Type::Array::FromMany (implementing an <i>ordered</i> <b>N to N</b> relationship, with all objects sharing a common base class)</p> <p>&quot;iarray&quot;: see Tangram::Type::Array::FromOne (implementing an <i>ordered</i> <b>1</b> <b>to N</b> relationship, with all objects sharing a common base class)</p> </dd> 
<dt><b>Hashes of other objects</b></dt> 
<dd>Much like the Array types, the Hash types are indexed via a string value, and represented as a Perl hash in memory. These hashes may not contain <i>undef</i> values (those are dropped). The &quot;hash&quot; type may contain duplicate elements. <p>&quot;hash&quot; : see Tangram::Type::Hash::FromMany (implementing a <i>keyed</i> <b>N to N</b> relationship, with all objects sharing a common base class)</p> <p>&quot;ihash&quot;: see Tangram::Type::Hash::FromOne (implementing a <i>keyed</i> <b>1 to N</b> relationship, with all objects sharing a common base class)</p> </dd>
</dl>
