---
title: "Number::Fraction(3)"
name: "number-fraction"
section: "3"
letter: "n"
url: "/docs/linux/man/3-number-fraction/"
description: "Number::Fraction – Perl extension to model fractions"
---

<p>Number::Fraction – Perl extension to model fractions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Number::Fraction;
  my $f1 = Number::Fraction-&gt;new(1, 2);
  my $f2 = Number::Fraction-&gt;new('1/2');
  my $f3 = Number::Fraction-&gt;new($f1); # clone
  my $f4 = Number::Fraction-&gt;new; # 0/1</code></pre><p>or</p><pre><code>  use Number::Fraction ':constants';
  my $f1 = '1/2';
  my $f2 = $f1;
  my $one = $f1 + $f2;
  my $half = $one - $f1;
  print $half; # prints '1/2'</code></pre><p>or some famous examples from Ovid or the perldoc</p><pre><code>  use Number::Fraction ':constants';
  print '0.1' + '0.2' - '0.3';
  # except for perl6, this is the usual suspect 5.55111512312578e-17
  # times the mass of the sun, this would be the size of Mount Everest
  # just a small rounding difference
  my $f1 = Number::Fraction-&gt;new(-6.725);
  my $f2 = Number::Fraction-&gt;new( 0.025);
  print int $f1/$f2;
  # the correct -269, no internal  -268.99999999999994315658</code></pre><p>and as of the latest release with unicode support</p><pre><code>  my $f1 = Number::Fraction-&gt;new('3½');
  my $f2 = Number::Fraction-&gt;new(4.33);
  my $f0 = $f1 * $f2;
  print $f0-&gt;to_simple; # 15⅙</code></pre><p>and for those who love pie</p><pre><code>  print '3.14159265359'-&gt;nearest(1 ..   10)-&gt;to_unicode_mixed  # 3¹⁄₇
  print '3.14159265359'-&gt;nearest(1 .. 1000)-&gt;to_unicode_string # ³⁵⁵⁄₁₁₃</code></pre><h2>ABSTRACT</h2>
<p>Number::Fraction is a Perl module which allows you to work with fractions in your Perl programs.</p> <h2>DESCRIPTION</h2>
<p>Number::Fraction allows you to work with fractions (i.e. rational numbers) in your Perl programs in a very natural way.</p>
<p>It was originally written as a demonstration of the techniques of overloading.</p>
<p>If you use the module in your program in the usual way</p>

<pre>  use Number::Fraction;
</pre>
<p>you can then create fraction objects using &quot;Number::Fraction-&quot;new&gt; in a number of ways.</p>

<pre>  my $f1 = Number::Fraction-&gt;new(1, 2);
</pre>
<p>creates a fraction with a numerator of 1 and a denominator of 2.</p>

<pre>  my $fm = Number::Fraction-&gt;new(1, 2, 3);
</pre>
<p>creates a fraction from an integer of 1, a numerator of 2 and a denominator of 3; which results in a fraction of 5/3 since fractions are normalised.</p>

<pre>  my $f2 = Number::Fraction-&gt;new('1/2');
</pre>
<p>does the same thing but from a string constant.</p>

<pre>  my $f3 = Number::Fraction-&gt;new($f1);
</pre>
<p>makes $f3 a copy of $f1</p>

<pre>  my $f4 = Number::Fraction-&gt;new; # 0/1
</pre>
<p>creates a fraction with a denominator of 0 and a numerator of 1.</p>
<p>If you use the alternative syntax of</p>

<pre>  use Number::Fraction ':constants';
</pre>
<p>then Number::Fraction will automatically create fraction objects from string constants in your program. Any time your program contains a string constant of the form &quot;\d+/\d+&quot; then that will be automatically replaced with the equivalent fraction object. For example</p>

<pre>  my $f1 = '1/2';
</pre>
<p>Having created fraction objects you can manipulate them using most of the normal mathematical operations.</p>

<pre>  my $one = $f1 + $f2;
  my $half = $one - $f1;
</pre>
<p>Additionally, whenever a fraction object is evaluated in a string context, it will return a string in the format x/y. When a fraction object is evaluated in a numerical context, it will return a floating point representation of its value.</p>
<p>Fraction objects will always &quot;normalise&quot; themselves. That is, if you create a fraction of '2/4', it will silently be converted to '1/2'.</p> <h3>Mixed Fractions and Unicode Support</h3>
<p>Since version 3.0 the interpretation of strings and constants has been enriched with a few features for mixed fractions and Unicode characters.</p>
<p>Number::Fraction now recognises a more Perlish way of entering mixed fractions which consist of an integer-part and a fraction in the form of &quot;\d+_\d+/\d+&quot;. For example</p>

<pre>  my $mixed = '2_3/4'; # two and three fourths, stored as 11/4
</pre>
<p>or</p>

<pre>  my $simple = '2½'; # two and a half, stored as 5/2
</pre>
<p>Mixed fractions, either in Perl notation or with Unicode fractions can be negative, prepending it with a minus-sign.</p>

<pre>  my $negative = '-⅛'; # minus one eighth
</pre> <h3>Experimental Support for Exponentiation</h3>
<p>Version 1.13 of Number::Fraction adds experimental support for exponentiation operations. Version 3 has extended support and returns a Number::Fraction.</p>
<p>It does a lot of cheating, but can give very useful results. And for now will try to make a real number into a Number::Fraction if that real does not have a power of ten component (like 1.234e45, thes numbers will simply fail). Such that</p>

<pre>  ('5⅞' ** '1¼') ** '⅘'
</pre>
<p>will produce still the right fraction!</p>
<p>In a future version, I might use automatic rounding to a optional accuracy, so that it also works for less forced examples as the above. One could still use &quot;nearest&quot; to find the nearest fraction to the result of the previous computation.</p>
<p>For example:</p>

<pre>  '1/2' ** 2 #   Returns a Number::Fraction ('1/4')
  '2/1' ** '2/1' Returns a Number::Fraction ('4/1')
  '2/1' ** '1/2' Returns a real number (1.414213)
   0.5  ** '2/1' Returns a Number::Fraction ('1/4')
   0.25 ** '1/2' Returns a Number::Fraction ('1/2')
</pre> <h3>Version 3: Now With Added Moo</h3>
<p>Version 3 of Number::Fraction has been reimplemented using Moo. You should see very little difference in the way that the class works. The only difference I can see is that &quot;new&quot; used to return &quot;undef&quot; if it couldn't create a valid object from its arguments, it now dies. If you aren't sure of the values that are being passed into the constructor, then you'll want to call it within an &quot;eval { ... }&quot; block (or using something equivalent like Try::Tiny).</p> <h2>METHODS</h2> <h3>import</h3>
<p>Called when module is &quot;use&quot;d. Use to optionally install constant handler.</p> <h3>unimport</h3>
<p>Be a good citizen and uninstall constant handler when caller uses &quot;no Number::Fraction&quot;.</p> <h3>BUILDARGS</h3>
<p>Parameter massager for Number::Fraction object. Takes the following kinds of parameters:</p>
<ul> <li>A single Number::Fraction object which is cloned.</li> <li>A string in the form 'x/y' where x and y are integers. x is used as the numerator and y is used as the denominator of the new object. <p>A string in the form 'a_b/c' where a,b and c are integers. The numerator will be equal to a*c+b! and c is used as the denominator of the new object.</p> </li> <li>Three integers which are used as the integer, numerator and denominator of the new object. <p>In order for this to work in version 2.x, one needs to enable 'mixed' fractions:</p>  <pre>  use Number::Fractions ':mixed';
    </pre> <p>This will be the default behaviour in version 3.x; when not enabled in version 2.x it will omit a warning to revise your code.</p> </li> <li>Two integers which are used as the numerator and denominator of the new object.</li> <li>A single integer which is used as the numerator of the the new object. The denominator is set to 1.</li> <li>No arguments, in which case a numerator of 0 and a denominator of 1 are used.</li> <li>Note <p>As of version 2.1 it no longer allows for an array of four or more integer. Before then, it would simply pass in the first two integers. Version 2.1 allows for three integers (when using &quot;:mixed&quot;) and issues a warning when more then two parameters are passed. Starting with version 3, it will die as it is seen as an error to pass invalid input.</p> </li>
</ul>
<p>Dies if a Number::Fraction object can't be created.</p> <h3>BUILD</h3>
<p>Object initialiser for Number::Fraction. Ensures that fractions are in a normalised format.</p> <h3>to_string</h3>
<p>Returns a string representation of the fraction in the form &quot;numerator/denominator&quot;.</p> <h3>to_mixed</h3>
<p>Returns a string representation of the fraction in the form &quot;integer numerator/denominator&quot;.</p> <h3>to_unicode_string</h3>
<p>Returns a string representation of the fraction in the form &quot;superscript numerator / subscript denominator&quot;. A Unicode 'FRACTION SLASH' is used instead of a normal slash.</p> <h3>to_unicode_mixed</h3>
<p>Returns a string representation of the fraction in the form &quot;integer superscript numerator / subscript denominator&quot;. A Unicode 'FRACTION SLASH' is used instead of a normal slash.</p> <h3>to_halfs</h3> <h3>to_quarters</h3> <h3>to_eighths</h3> <h3>to_thirds</h3> <h3>to_sixths</h3> <h3>to_fifths</h3>
<p>Returns a string representation as a mixed fraction, rounded to the nearest possible 'half', 'quarter' ... and so on.</p> <h3>to_simple</h3>
<p>Returns a string representation as a mixed fraction, rounded to the nearest possible to any of the above mentioned standard fractions. NB ⅐, ⅑ or ⅒ are not being used.</p>
<p>Optionally, one can pass in a list of well-known denominators (2, 3, 4, 5, 6, 8) to choose which fractions can be used.</p> <h3>to_num</h3>
<p>Returns a numeric representation of the fraction by calculating the sum numerator/denominator. Normal caveats about the precision of floating point numbers apply.</p> <h3>add</h3>
<p>Add a value to a fraction object and return a new object representing the result of the calculation.</p>
<p>The first parameter is a fraction object. The second parameter is either another fraction object or a number.</p> <h3>mult</h3>
<p>Multiply a fraction object by a value and return a new object representing the result of the calculation.</p>
<p>The first parameter is a fraction object. The second parameter is either another fraction object or a number.</p> <h3>subtract</h3>
<p>Subtract a value from a fraction object and return a new object representing the result of the calculation.</p>
<p>The first parameter is a fraction object. The second parameter is either another fraction object or a number.</p> <h3>div</h3>
<p>Divide a fraction object by a value and return a new object representing the result of the calculation.</p>
<p>The first parameter is a fraction object. The second parameter is either another fraction object or a number.</p> <h3>exp</h3>
<p>Raise a Number::Fraction object to a power.</p>
<p>The first argument is a number fraction object. The second argument is another Number::Fraction object or a number. It will try to compute another new Number::Fraction object. This may fail if either numerator or denominator of the new one are getting too big. In such case the value returned is a real number.</p> <h3>abs</h3>
<p>Returns a copy of the given object with both the numerator and denominator changed to positive values.</p> <h3>fract</h3>
<p>Returns the fraction part of a Number::Fraction object as a new Number::Fraction object.</p> <h3>int</h3>
<p>Returns the integer part of a Number::Fraction object as a new Number::Fraction object.</p> <h3>nearest</h3>
<p>Takes a list of integers and creates a new Number::Fraction object nearest to a fraction with a deniminator from that list.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>perldoc overload</p>
<p>Lingua::EN::Fractions</p> <h2>AUTHOR</h2>
<p>Dave Cross, &lt;dave@mag-sol.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002-20 by Dave Cross</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
