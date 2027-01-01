---
title: "XString(3)"
name: "xstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xstring/"
description: "XString – Isolated String helpers from B"
---

<p>XString – Isolated String helpers from B</p> <h2>VERSION</h2>
<p>version 0.005</p> <h2>SYNOPSIS</h2>
<pre><code> #!perl
 
 use strict;
 use warnings;
 
 use Test::More;
 
 use XString;
 use B;
 
 is XString::cstring( q[a'string"with quotes] ), B::cstring( q[a'string"with quotes] ), q["a'string\"with quotes"];
 is XString::perlstring( q[a'string"with quotes] ), B::perlstring( q[a'string"with quotes] ), q["a'string\"with quotes"];
 
 done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>XString provides the B string helpers in one isolated package. Right now only cstring and perlstring are available.</p> <h2>FUNCTIONS</h2> <h3>cstring(STR)</h3>
<p>Similar to B::cstring; Returns a double-quote-surrounded escaped version of STR which can be used as a string in C source code.</p> <h3>perlstring(STR)</h3>
<p>Similar to B::perlstring; Returns a double-quote-surrounded escaped version of STR which can be used as a string in Perl source code.</p> <h2>AUTHOR</h2>
<p>Nicolas R &lt;atoomic@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by cPanel, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
