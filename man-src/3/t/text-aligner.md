---
title: "Text::Aligner(3)"
name: "text-aligner"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-aligner/"
description: "Text::Aligner – module to align text."
---

<p>Text::Aligner – justify strings to various alignment styles</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Aligner qw( align );
  # Print the words "just a test!" right-justified each on a line:
  my @lines = align( 'right', qw( just a test!);
  print "$_\n" for @lines;</code></pre><h2>DESCRIPTION</h2>
<p>Text::Aligner exports a single function, <b>align()</b>, which is used to justify strings to various alignment styles. The alignment specification is the first argument, followed by any number of scalars which are subject to alignment.</p>
<p>The operation depends on context. In list context, a list of the justified scalars is returned. In scalar context, the justified arguments are joined into a single string with newlines appended. The original arguments remain unchanged. In void context, in-place justification is attempted. In this case, all arguments must be lvalues.</p>
<p><b>Align()</b> also does one level of scalar dereferencing. That is, whenever one of the arguments is a scalar reference, the scalar pointed to is aligned instead. Other references are simply stringified. An undefined argument is interpreted as an empty string without complaint.</p>
<p>Alignment respects colorizing escape sequences a la Term::ANSIColor which means it knows that these sequences don't take up space on the screen.</p> <h2>NAME</h2>
<p>Text::Aligner - module to align text.</p> <h2>ALIGNMENT</h2>
<p>The first argument of the <b>align()</b> function is an alignment style, a single scalar.</p>
<p>It can be one of the strings &quot;left&quot;, &quot;right&quot;, &quot;center&quot;, &quot;num&quot;, &quot;point&quot;, or &quot;auto&quot;, or a regular expression (qr/.../), or a coderef.</p>
<p>A default style of &quot;left&quot; is assumed for every other value, including &quot;&quot; and undef.</p>
<p>&quot;left&quot;, &quot;right&quot; and &quot;center&quot; have the obvious meanings. These can also be given as numbers 0, 1, and 0.5 respectively. (Other numbers are also possible, but probably not very useful).</p>
<p>&quot;num&quot;, and its synonym &quot;point&quot;, specify that the decimal points be aligned (assumed on the right, unless present). Arbitrary (non-numeric) strings are also aligned in this manner, so they end up one column left of the (possibly assumed) decimal point, flush right with any integers. For the occasional string like &quot;inf&quot;, or &quot;-&quot; for missing values, this may be the right place. A string-only column ends up right-aligned (unless there are points present).</p>
<p>The &quot;auto&quot; style separates numeric strings (that are composed of &quot;-&quot;, &quot;.&quot;, and digits in the usual manner) and aligns them numerically. Other strings are left aligned with the number that sticks out farthest to the left. This gives left alignment for string-only columns and numeric alignment for columns of numbers. In mixed columns, strings are reasonably placed to serve as column headings or intermediate titles.</p>
<p>With &quot;num&quot; (and &quot;point&quot;) it is possible to specify another character for the decimal point in the form &quot;num(,)&quot;. In fact, you can specify any string after a leading &quot;(&quot;, and the closing &quot;)&quot; is optional. &quot;point(=&gt;)&quot; could be used to align certain pieces of Perl code. This option is currently not available with &quot;auto&quot; alignment (because recognition of numbers is Anglo-centric).</p>
<p>If a regular expression is specified, the points are aligned where the first match of the regex starts. A match is assumed immediately after the string if it doesn't match.</p>
<p>A regular expression is a powerful way of alignment specification. It can replace most others easily, except center alignment and, of course, the double action of &quot;auto&quot;.</p> <h2>POSITIONERS</h2>
<p>For entirely self-defined forms of alignment, a coderef, also known as a positioner, can be given instead of an alignment style. This code will be called once or more times with the string to be aligned as its argument. It must return two numbers, a width and a position, that describe how to align a string with other strings.</p>
<p>The width should normally be the length of the string. The position defines a point relative to the beginning of the string, which is aligned with the positions given for other strings.</p>
<p>A zero position for all strings results in left alignment, positioning to the end of the string results in right alignment, and returning half the length gives center alignment. &quot;num&quot; alignment is realized by marking the position of the decimal point.</p>
<p>Note that the position you return is a relative measure. Adding a constant value to all positions results in no change in alignment. It doesn't have to point inside the string (as in right alignment, where it points one character past the end of the string).</p>
<p>The first return value of a positioner should almost always be the length of the given string. However, it may be useful to lie about the string length if the string contains escape sequences that occupy no place on screen.</p> <h2>SUBROUTINES</h2> <h3>align($style, $str)</h3>
<p>See above.</p> <h3>new(...)</h3>
<p>For internal use.</p> <h2>USAGE</h2>
<pre>  use Text::Aligner qw( align );
  align( $style, $str, ...);
  $style must be given and must be an alignment specification.
  Any number of scalars can follow.  An argument that contains a
  scalar reference is dereferenced before it is used.  In scalar
  and list context, the aligned strings are returned.  In void
  context, the values are aligned in place and must be lvalues.
</pre> <h2>BUGS</h2>
<p>None known as of release, but...</p> <h2>AUTHOR</h2>
<pre>    Anno Siegel
    CPAN ID: ANNO
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 Anno Siegel. All rights reserved. This program is free software; you can redistribute it and/or modify it under the terms of the ISC license.</p>
<p>(This program had been licensed under the same terms as Perl itself up to version 1.118 released on 2011, and was relicensed by permission of its originator).</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
<p>Text::Table .</p> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2002 by Anno Siegel.</p>
<p>This is free software, licensed under:</p>

<pre>  The ISC License
</pre>
