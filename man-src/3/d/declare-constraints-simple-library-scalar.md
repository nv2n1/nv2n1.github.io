---
title: "Declare::Constraints::Simple::Library::Scalar(3)"
name: "declare-constraints-simple-library-scalar"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library-scalar/"
description: "Declare::Constraints::Simple::Library::Scalar – Scalar Constraints"
---

<p>Declare::Constraints::Simple::Library::Scalar – Scalar Constraints</p> <h2>SYNOPSIS</h2>
<pre><code>  # match one of a set of regexes
  my $some_regexes = Matches(qr/foo/, qr/bar/);
  # allow only defined values
  my $is_defined = IsDefined;
  # between 5 and 50 chars
  my $five_to_fifty = HasLength(5, 50);
  # match against a set of values
  my $command_constraint = IsOneOf(qw(create update delete));
  # check for trueness
  my $is_true = IsTrue;
  # simple equality
  my $is_foo = IsEq('foo');</code></pre><h2>DESCRIPTION</h2>
<p>This library contains all constraints to validate scalar values.</p> <h2>CONSTRAINTS</h2> <h3>Matches(@regex)</h3>
<pre>  my $c = Matches(qr/foo/, qr/bar/);
</pre>
<p>If one of the parameters matches the expression, this is true.</p> <h3><b>IsDefined()</b></h3>
<p>True if the value is defined.</p> <h3>HasLength([$min, [$max]])</h3>
<p>Is true if the value has a length above $min (which defaults to 1&gt; and, if supplied, under the value of $max. A simple</p>

<pre>  my $c = HasLength;
</pre>
<p>checks if the value has a length of at least 1.</p> <h3>IsOneOf(@values)</h3>
<p>True if one of the @values equals the passed value. &quot;undef&quot; values work with this too, so</p>

<pre>  my $c = IsOneOf(1, 2, undef);
</pre>
<p>will return true on an undefined value.</p> <h3><b>IsTrue()</b></h3>
<p>True if the value evulates to true in boolean context.</p> <h3>IsEq($comparator)</h3>
<p>Valid if the value is &quot;eq&quot; the $comparator.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple, Declare::Constraints::Simple::Library</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
