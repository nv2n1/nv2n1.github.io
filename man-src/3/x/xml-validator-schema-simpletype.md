---
title: "XML::Validator::Schema::SimpleType(3)"
name: "xml-validator-schema-simpletype"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-validator-schema-simpletype/"
description: "XML::Validator::Schema::SimpleType – simple XML Schema types"
---

<p>XML::Validator::Schema::SimpleType – simple XML Schema types</p> <h2>DESCRIPTION</h2>
<p>XML Schema simple type system. This module provides objects and class methods to support simple types. For complex types see the ModelNode class.</p> <h2>USAGE</h2>
<pre>  # create a new anonymous type based on an existing type
  my $type = $string-&gt;derive();
  # create a new named type based on an existing type
  my $type = $string-&gt;derive(name =&gt; 'myString');
  # add a restriction
  $type-&gt;restrict(enumeration =&gt; &quot;10&quot;);
  # check a value against a type
  ($ok, $msg) = $type-&gt;check($value);
</pre>
