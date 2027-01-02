---
title: "Number::Tolerant::Type(3)"
name: "number-tolerant-type"
section: "3"
letter: "n"
url: "/docs/linux/man/3-number-tolerant-type/"
description: "Number::Tolerant::Type – a type of tolerance"
---

<p>Number::Tolerant::Type – a type of tolerance</p> <h2>VERSION</h2>
<p>version 1.710</p>  <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>valid_args</h3>
<pre>  my @args = $type_class-&gt;valid_args(@_);
</pre>
<p>If the arguments to &quot;valid_args&quot; are valid arguments for this type of tolerance, this method returns their canonical form, suitable for passing to &quot;construct&quot;. Otherwise this method returns false.</p> <h3>construct</h3>
<pre>  my $object_guts = $type_class-&gt;construct(@args);
</pre>
<p>This method is passed the output of the &quot;valid_args&quot; method, and should return a hashref that will become the guts of a new tolerance.</p> <h3>parse</h3>
<pre>  my $tolerance = $type_class-&gt;parse($string);
</pre>
<p>This method returns a new, fully constructed tolerance from the given string if the given string can be parsed into a tolerance of this type.</p> <h3>number_re</h3>
<pre>  my $number_re = $type_class-&gt;number_re;
</pre>
<p>This method returns the regular expression (as a &quot;qx&quot; construct) used to match number in parsed strings.</p> <h3>normalize_number</h3>
<pre>  my $number = $type_class-&gt;normalize_number($input);
</pre>
<p>This method will decide whether the given input is a valid number for use with Number::Tolerant and return it in a canonicalized form. Math::BigInt objects are returned intact. Strings holding numbers are also returned intact. Strings that appears to be fractions are converted to Math::BigRat objects.</p>
<p>Anything else is considered invalid, and the method will return false.</p> <h3>variable_re</h3>
<pre>  my $variable_re = $type_class-&gt;variable_re;
</pre>
<p>This method returns the regular expression (as a &quot;qr&quot; construct) used to match the variable in parsed strings.</p>
<p>When parsing &quot;4 &lt;= x &lt;= 10&quot; this regular expression is used to match the letter &quot;x.&quot;</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
