---
title: "Declare::Constraints::Simple::Library::Array(3)"
name: "declare-constraints-simple-library-array"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library-array/"
description: "Declare::Constraints::Simple::Library::Array – Array Constraints"
---

<p>Declare::Constraints::Simple::Library::Array – Array Constraints</p> <h2>SYNOPSIS</h2>
<pre><code>  # accept a list of pairs
  my $pairs_validation = IsArrayRef( HasArraySize(2,2) );
  # integer =&gt; object pairs
  my $pairs = And( OnEvenElements(IsInt), 
                   OnOddElements(IsObject) );
  # a three element array
  my $tri = And( HasArraySize(3,3),
                 OnArrayElements(0, IsInt,
                                 1, IsDefined,
                                 2, IsClass) );</code></pre><h2>DESCRIPTION</h2>
<p>This module contains all constraints that can be applied to array references.</p> <h2>CONSTRAINTS</h2> <h3>HasArraySize([$min, [$max]])</h3>
<p>With $min defaulting to 1. So a specification of</p>

<pre>  my $profile = HasArraySize;
</pre>
<p>checks for at least one value. To force an exact size of the array, specify the same values for both:</p>

<pre>  my $profile = HasArraySize(3, 3);
</pre> <h3>OnArrayElements($key =&gt; $constraint, $key =&gt; $constraint, ...)</h3>
<p>Applies the the $constraints to the corresponding $keys if they are present. For required keys see &quot;HasArraySize&quot;.</p> <h3>OnEvenElements($constraint)</h3>
<p>Runs the constraint on all even elements of an array. See also &quot;OnOddElements&quot;.</p> <h3>OnOddElements($constraint)</h3>
<p>Runs the constraint on all odd elements of an array. See also &quot;OnEvenElements&quot;.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple, Declare::Constraints::Simple::Library</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
