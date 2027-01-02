---
title: "Syntax::Keyword::Junction(3)"
name: "syntax-keyword-junction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-keyword-junction/"
description: "Syntax::Keyword::Junction – Comparisons against multiple values"
---

<p>Syntax::Keyword::Junction – Comparisons against multiple values</p> <h2>SYNOPSIS</h2>
<pre><code>  use Syntax::Keyword::Junction qw/ all any none one /;
  if (any(@grant) eq 'su') {
    ...
  }
  if (all($foo, $bar) &gt;= 10) {
    ...
  }
  if (qr/^\d+$/ == all(@answers)) {
    ...
  }
  if (all(@input) &lt;= scalar @limits) {
    ...
  }
  if (none(@pass) eq 'password') {
    ...
  }
  if (one(@answer) == 42) {
    ...
  }</code></pre><p>or if you want to rename an export, use Sub::Exporter options:</p><pre><code>  use Syntax::Keyword::Junction any =&gt; { -as =&gt; 'robot_any' };
  if (robot_any(@grant) eq 'su') {
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a lightweight module which provides 'Junction' operators, the most commonly used being &quot;any&quot; and &quot;all&quot;.</p>
<p>Inspired by the Perl 6 design docs, &lt;https://web.archive.org/web/20230922160729/https://raku.org/archive/doc/design/exe/E06.html#The%20Wonderful%20World%20of%20Junctions&gt;.</p>
<p>Provides a limited subset of the functionality of Quantum::Superpositions, see &quot;SEE ALSO&quot; for comment.</p>
<p>Notice in the &quot;SYNOPSIS&quot; above, that if you want to match against a regular expression, you must use &quot;==&quot; or &quot;!=&quot;. <b>Not</b> &quot;=~&quot; or &quot;!~&quot;. You must also use a regex object, such as &quot;qr/\d/&quot;, not a plain regex such as &quot;/\d/&quot;.</p> <h2>SUBROUTINES</h2> <h3><b>all()</b></h3>
<p>Returns an object which overloads the following operators:</p>

<pre>  '&lt;',  '&lt;=', '&gt;',  '&gt;=', '==', '!=',
  'lt', 'le', 'gt', 'ge', 'eq', 'ne',
  '~~'
</pre>
<p>Returns true only if <b>all</b> arguments test true according to the operator used.</p> <h3><b>any()</b></h3>
<p>Returns an object which overloads the following operators:</p>

<pre>  '&lt;',  '&lt;=', '&gt;',  '&gt;=', '==', '!=',
  'lt', 'le', 'gt', 'ge', 'eq', 'ne',
  '~~'
</pre>
<p>Returns true if <b>any</b> argument tests true according to the operator used.</p> <h3><b>none()</b></h3>
<p>Returns an object which overloads the following operators:</p>

<pre>  '&lt;',  '&lt;=', '&gt;',  '&gt;=', '==', '!=',
  'lt', 'le', 'gt', 'ge', 'eq', 'ne',
  '~~'
</pre>
<p>Returns true only if <b>no</b> argument tests true according to the operator used.</p> <h3><b>one()</b></h3>
<p>Returns an object which overloads the following operators:</p>

<pre>  '&lt;',  '&lt;=', '&gt;',  '&gt;=', '==', '!=',
  'lt', 'le', 'gt', 'ge', 'eq', 'ne',
  '~~'
</pre>
<p>Returns true only if <b>one and only one</b> argument tests true according to the operator used.</p> <h2>ALTERING JUNCTIONS</h2>
<p>You cannot alter junctions. Instead, you can create new junctions out of old junctions. You can do this by calling the &quot;values&quot; method on a junction.</p>

<pre>  my $numbers = any(qw/1 2 3 4 5/);
  print $numbers == 3 ? 'Yes' : 'No';   # Yes
  $numbers = any( grep { $_ != 3 } $numbers-&gt;values );
  print $numbers == 3 ? 'Yes' : 'No';   # No
</pre>
<p>You can also use the &quot;map&quot; method:</p>

<pre>  my $numbers = any(qw/1 2 3 4 5/);
  my $prime   = $numbers-&gt;map( \&amp;is_prime );
  say for $prime-&gt;values; # prints 0, 1, 1, 0, 1
</pre> <h2>EXPORT</h2>
<p>'all', 'any', 'none', 'one', as requested.</p>
<p>All subroutines can be called by its fully qualified name, if you don't want to export them.</p>

<pre>  use Syntax::Keyword::Junction;
  if (Syntax::Keyword::Junction::any( @questions )) {
    ...
  }
</pre> <h2>WARNING</h2>
<p>When comparing against a regular expression, you must remember to use a regular expression object: &quot;qr/\d/&quot; <b>Not</b> &quot;/d/&quot;. You must also use either &quot;==&quot; or &quot;!=&quot;. This is because &quot;=~&quot; and &quot;!~&quot; cannot be overridden.</p> <h2>TO DO</h2>
<p>Add overloading for arithmetic operators, such that this works:</p>

<pre>  $result = any(2,3,4) * 2;
  if ($result == 8) {...}
</pre> <h2>SEE ALSO</h2>
<p>This module is actually a fork of Perl6::Junction with very few (initial) changes. The reason being that we want to avoid the incendiary name containing Perl 6.</p>
<p>Quantum::Superpositions provides the same functionality as this, and more. However, this module provides this limited functionality at a much greater runtime speed, with my benchmarks showing between 500% and 6000% improvement.</p>
<p>&lt;https://web.archive.org/web/20230922160729/https://raku.org/archive/doc/design/exe/E06.html#The%20Wonderful%20World%20of%20Junctions&gt; - &quot;The Wonderful World of Junctions&quot;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/haarg/Syntax-Keyword-Junction/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Arthur Axel 'fREW' Schmidt &lt;frioux@gmail.com&gt;</li> <li>Carl Franks &lt;cpan@fireartist.com&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Maxime Soulé &lt;btik-cpan@scoubidou.com&gt;</li> <li>Michael Schout &lt;schoutm@gmail.com&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Paul Cochrane &lt;paul.cochrane@posteo.de&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Rob Hoelz &lt;rob@hoelz.ro&gt;</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</li> <li>Carl Franks</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
