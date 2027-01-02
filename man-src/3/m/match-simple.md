---
title: "match::simple(3)"
name: "match-simple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-match-simple/"
description: "match::simple – simplified clone of smartmatch operator"
---

<p>match::simple – simplified clone of smartmatch operator</p> <h2>SYNOPSIS</h2>
<pre><code>   use v5.10;
   use match::simple;
   
   if ( $this |M| $that ) {
      say "$this matches $that";
   }</code></pre><h2>DESCRIPTION</h2>
<p>match::simple provides a simple match operator &quot;|M|&quot; that acts like a sane subset of the (as of Perl 5.18) deprecated smart match operator. Unlike smart match, the behaviour of the match is determined entirely by the operand on the right hand side.</p>
<ul> <li>If the right hand side is &quot;undef&quot;, then there is only a match if the left hand side is also &quot;undef&quot;.</li> <li>If the right hand side is a non-reference, then the match is a simple string match.</li> <li>If the right hand side is a reference to a regexp, then the left hand is evaluated .</li> <li>If the right hand side is a code reference, then it is called in a boolean context with the left hand side being passed as an argument.</li> <li>If the right hand side is an object which provides a &quot;MATCH&quot; method, then it this is called as a method, with the left hand side being passed as an argument.</li> <li>If the right hand side is an object which overloads &quot;~~&quot;, then this will be used.</li> <li>If the right hand side is an arrayref, then the operator recurses into the array, with the match succeeding if the left hand side matches any array element.</li> <li>If any other value appears on the right hand side, the operator will croak.</li>
</ul>
<p>If you don't like the crazy Sub::Infix operator, you can alternatively export a more normal function:</p>

<pre>   use v5.10;
   use match::simple qw(match);
   
   if ( match($this, $that) ) {
      say &quot;$this matches $that&quot;;
   }
</pre>
<p>If you're making heavy use of this module, then this is probably your best option, as it runs significantly faster.</p> <h3>XS Backend</h3>
<p>If you install match::simple::XS, a faster XS-based implementation will be used instead of the pure Perl functions. Depending on what sort of match you are doing, this is likely to be several times faster. In extreme cases, such as matching a string in an arrayref, it can be twenty-five times faster, or more. However, where $that is a single regexp, it's around 30% slower. Overall though, I think the performance improvement is worthwhile.</p>
<p>If you want to take advantage of this speed up, use the &quot;match&quot; function rather than the &quot;|M|&quot; operator. Otherwise all your gains will be lost to the slow implementation of operator overloading.</p>
<p>The constant &quot;match::simple::IMPLEMENTATION&quot; tells you which backend is currently in use.</p> <h3>Environment</h3>
<p>Setting the &quot;MATCH_SIMPLE_IMPLEMENTATION&quot; environment variable to &quot;PP&quot; encourages match::simple to use the pure Perl backend.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-match-simple/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>match::smart, match::simple::sugar.</p>
<p>This module uses Exporter::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017, 2022-2023 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
