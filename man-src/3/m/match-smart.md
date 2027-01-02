---
title: "match::smart(3)"
name: "match-smart"
section: "3"
letter: "m"
url: "/docs/linux/man/3-match-smart/"
description: "match::smart – clone of smartmatch operator"
---

<p>match::smart – clone of smartmatch operator</p> <h2>SYNOPSIS</h2>
<pre><code>   use v5.10;
   use match::smart;
   
   if ($this |M| $that)
   {
      say "$this matches $that";
   }</code></pre><h2>DESCRIPTION</h2>
<p>match::smart provides a match operator &quot;|M|&quot; that acts like more or less identically to the (as of Perl 5.18) deprecated smart match operator.</p>
<p>If you don't like the crazy Sub::Infix operator, you can alternatively export a more normal function:</p>

<pre>   use v5.10;
   use match::smart qw(match);
   
   if (match($this, $that))
   {
      say &quot;$this matches $that&quot;;
   }
</pre> <h3>Differences with ~~</h3>
<p>There were major changes to smart match between 5.10.0 and 5.10.1. This module attempts to emulate the behaviour of the operator in more recent versions of Perl. In particular, 5.18.0 (minus the warnings). Divergences not noted below should be considered bugs.</p>
<p>While the real smart match operator implicitly takes references to operands that are hashes or arrays, match::smart's operator does not.</p>

<pre>   @foo ~~ %bar       # means: \@foo ~~ \%bar
   @foo |M| %bar      # means: scalar(@foo) |M| scalar(%bar)
</pre>
<p>If you want the &quot;\@foo ~~ \%bar&quot; behaviour, you need to add the backslashes yourself:</p>

<pre>   \@foo |M| \%bar
</pre>
<p>Similarly:</p>

<pre>   &quot;foo&quot; ~~  /foo/    # works
   &quot;foo&quot; |M| /foo/    # no worky!
   &quot;foo&quot; |M| qr/foo/  # do this instead
</pre>
<p>match::smart treats the &quot;MATCH&quot; method on blessed objects (if it exists) like an overloaded &quot;~~&quot;. This is for compatibility with match::simple, and for compatibility with versions of Perl that don't have documented support for overloading &quot;~~&quot;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-match-simple/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>match::simple.</p>
<p>This module uses Exporter::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017, 2022-2023 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
