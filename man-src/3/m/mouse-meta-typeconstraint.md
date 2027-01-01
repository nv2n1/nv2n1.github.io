---
title: "Mouse::Meta::TypeConstraint(3)"
name: "mouse-meta-typeconstraint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-meta-typeconstraint/"
description: "Mouse::Meta::TypeConstraint – The Mouse Type Constraint metaclass"
---

<p>Mouse::Meta::TypeConstraint – The Mouse Type Constraint metaclass</p> <h2>VERSION</h2>
<p>This document describes Mouse version v2.6.2</p> <h2>DESCRIPTION</h2>
<p>This class represents a type constraint, including built-in type constraints, union type constraints, parameterizable/ parameterized type constraints, as well as custom type constraints</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;Mouse::Meta::TypeConstraint-&gt;new(%options)&quot;</dt> 
 
<dt>&quot;$constraint-&gt;name&quot;</dt> 
 
<dt>&quot;$constraint-&gt;parent&quot;</dt> 
 
<dt>&quot;$constraint-&gt;constraint&quot;</dt> 
 
<dt>&quot;$constraint-&gt;has_coercion&quot;</dt> 
 
<dt>&quot;$constraint-&gt;message&quot;</dt> 
 
<dt>&quot;$constraint-&gt;is_a_type_of($name or $object)&quot;</dt> 
 
<dt>&quot;$constraint-&gt;coerce($value)&quot;</dt> 
 
<dt>&quot;$constraint-&gt;check($value)&quot;</dt> 
 
<dt>&quot;$constraint-&gt;assert_valid($value)&quot;</dt> 
 
<dt>&quot;$constraint-&gt;get_message($value)&quot;</dt> 
 
<dt>&quot;$constraint-&gt;create_child_type(%options)&quot;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Moose::Meta::TypeConstraint</p>
