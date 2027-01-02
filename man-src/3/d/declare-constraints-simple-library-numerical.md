---
title: "Declare::Constraints::Simple::Library::Numerical(3)"
name: "declare-constraints-simple-library-numerical"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library-numerical/"
description: "Declare::Constraints::Simple::Library::Numerical – Numerical Constraints"
---

<p>Declare::Constraints::Simple::Library::Numerical – Numerical Constraints</p> <h2>SYNOPSIS</h2>
<pre><code>  # test for number-conformity
  my $looks_like_number = IsNumber;
  # only integers
  my $is_int = IsInt;</code></pre><h2>DESCRIPTIONS</h2>
<p>This library contains the constraints needed to validate numerical values.</p> <h2>CONSTRAINTS</h2> <h3><b>IsNumber()</b></h3>
<p>True if the value is a number according to Scalar::Utils &quot;looks_like_number&quot;.</p> <h3><b>IsInt()</b></h3>
<p>True if the value is an integer.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple, Declare::Constraints::Simple::Library</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
