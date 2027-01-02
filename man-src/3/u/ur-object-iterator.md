---
title: "UR::Object::Iterator(3)"
name: "ur-object-iterator"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-iterator/"
description: "UR::Object::Iterator – API for iterating through objects matching a rule"
---

<p>UR::Object::Iterator – API for iterating through objects matching a rule</p> <h2>SYNOPSIS</h2>
<pre><code>  my $rule = UR::BoolExpr-&gt;resolve('Some::Class', foo =&gt; 1);
  my $iter = UR::Object::Iterator-&gt;create_for_filter_rule($rule);
  while (my $obj = $iter-&gt;next()) {
      print "Got an object: ",$obj-&gt;id,"\n";
  }
  # Equivalent
  my $iter2 = Some::Class-&gt;create_iterator(foo =&gt; 1);
  while (my $obj = $iter2-&gt;next()) {
      print "Got an object: ",$obj-&gt;id,"\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>get()</b>, implemented in UR::Object, is the usual way for retrieving sets of objects matching particular properties. When the result set of data is large, it is often more efficient to use an iterator to access the data instead of getting it all in one list.</p>
<p>UR::Object implements <b>create_iterator()</b>, which is just a wrapper around <b>create_for_filter_rule()</b>.</p>
<p>UR::Object::Iterator instances are normal Perl object references, not UR-based objects. They do not live in the Context's object cache, and obey the normal Perl rules about scoping.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>create_for_filter_rule</dt> 
<dd> <pre>  $iter = UR::Object::Iterator-&gt;create_for_filter_rule($boolexpr);
    </pre> <p>Creates an iterator object based on the given BoolExpr (rule). Under the hood, it calls <b>get_objects_for_class_and_rule()</b> on the current Context with the $return_closure flag set to true.</p> </dd>
</dl> <h3>Methods inherited from UR::Iterator</h3>
<dl> 
<dt>next</dt> 
 
<dt>map</dt> 
 
<dt>peek</dt> 
 
<dt>remaining</dt> 

</dl> <h2>SEE ALSO</h2>
<p>UR::Iterator, UR::Object, UR::Context</p>
