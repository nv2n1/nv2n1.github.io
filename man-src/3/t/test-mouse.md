---
title: "Test::Mouse(3)"
name: "test-mouse"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mouse/"
description: "Test::Mouse – Test functions for Mouse specific features"
---

<p>Test::Mouse – Test functions for Mouse specific features</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More plan =&gt; 1;
  use Test::Mouse;
  meta_ok($class_or_obj, "... Foo has a -&gt;meta");
  does_ok($class_or_obj, $role, "... Foo does the Baz role");
  has_attribute_ok($class_or_obj, $attr_name, "... Foo has the 'bar' attribute");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some useful test functions for Mouse based classes. It is an experimental first release, so comments and suggestions are very welcome.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt><b>meta_ok ($class_or_object)</b></dt> 
<dd>Tests if a class or object has a metaclass.</dd> 
<dt><b>does_ok ($class_or_object, </b><b>$role</b><b>, ?$message)</b></dt> 
<dd>Tests if a class or object does a certain role, similar to what &quot;isa_ok&quot; does for the &quot;isa&quot; method.</dd> 
<dt><b>has_attribute_ok($class_or_object, </b><b>$attr_name</b><b>, ?$message)</b></dt> 
<dd>Tests if a class or object has a certain attribute, similar to what &quot;can_ok&quot; does for the methods.</dd> 
<dt><b>with_immutable { CODE } </b><b>@class_names</b></dt> 
<dd>Runs <i>CODE</i> *which should contain normal tests) twice, and make each class in <i>@class_names</i><i></i> immutable between the two runs.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mouse</p>
<p>Test::Moose</p>
<p>Test::More</p>
