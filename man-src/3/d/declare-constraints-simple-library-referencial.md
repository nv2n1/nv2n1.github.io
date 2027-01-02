---
title: "Declare::Constraints::Simple::Library::Referencial(3)"
name: "declare-constraints-simple-library-referencial"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library-referencial/"
description: "Declare::Constraints::Simple::Library::Referencial – Ref Constraints"
---

<p>Declare::Constraints::Simple::Library::Referencial – Ref Constraints</p> <h2>SYNOPSIS</h2>
<pre><code>  # scalar or array references
  my $scalar_or_array = IsRefType( qw(SCALAR ARRAY) );
  # scalar reference
  my $int_ref = IsScalarRef( IsInt );
  # accept mappings of ids to objects with "name" methods
  my $id_obj_map = 
    IsHashRef( -keys   =&gt; IsInt,
               -values =&gt; And( IsObject,
                               HasMethods('name') ));
  # an integer list
  my $int_list = IsArrayRef( IsInt );
  # accept code references
  my $is_closure = IsCodeRef;
  # accept a regular expression
  my $is_regex = IsRegex;</code></pre><h2>DESCRIPTION</h2>
<p>This library contains those constraints that can test the validity of references and their types.</p> <h2>CONSTRAINTS</h2> <h3>IsRefType(@types)</h3>
<p>Valid if the value is a reference of a kind in @types.</p> <h3>IsScalarRef($constraint)</h3>
<p>This is true if the value is a scalar reference. A possible constraint for the scalar references target value can be passed. E.g.</p>

<pre>  my $test_integer_ref = IsScalarRef(IsInt);
</pre> <h3>IsArrayRef($constraint)</h3>
<p>The value is valid if the value is an array reference. The contents of the array can be validated by passing another $constraint as argument.</p>
<p>The stack or path part of &quot;IsArrayRef&quot; is &quot;IsArrayRef[$index]&quot; where $index is the index of the failing element.</p> <h3>IsHashRef(-keys =&gt; $constraint, -values =&gt; $constraint)</h3>
<p>True if the value is a hash reference. It can also take two named parameters: &quot;-keys&quot; can pass a constraint to check the hashes keys, &quot;-values&quot; does the same for its values.</p>
<p>The stack or path part of &quot;IsHashRef&quot; looks like &quot;IsHashRef[$type $key]&quot; where $type is either &quot;val&quot; or &quot;key&quot; depending on what was validated, and $key being the key that didn't pass validation.</p> <h3><b>IsCodeRef()</b></h3>
<p>Code references have to be valid to pass this constraint.</p> <h3><b>IsRegex()</b></h3>
<p>True if the value is a regular expression built with &quot;qr&quot;. <b>Note</b> however, that a simple string that could be used like &quot;/$rx/&quot; will not pass this constraint. You can combine multiple constraints with And(@constraints) though.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple, Declare::Constraints::Simple::Library</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
