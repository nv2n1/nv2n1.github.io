---
title: "Number::Tolerant::Constant(3)"
name: "number-tolerant-constant"
section: "3"
letter: "n"
url: "/docs/linux/man/3-number-tolerant-constant/"
description: "Number::Tolerant::Constant – a blessed constant type"
---

<p>Number::Tolerant::Constant – a blessed constant type</p> <h2>VERSION</h2>
<p>version 1.710</p> <h2>SYNOPSIS</h2>
<pre><code> use Number::Tolerant;
 use Number::Tolerant::Constant;
 my $range  = tolerance(10);
 ref $range; # "Number::Tolerant" -- w/o ::Constant, would be undef</code></pre><h2>DESCRIPTION</h2>
<p>When Number::Tolerant is about to return a tolerance with zero variation, it will return a constant instead. This module will register a constant type that will catch these constants and return them as Number::Tolerant objects.</p>
<p>I wrote this module to make it simpler to use tolerances with Class::DBI, which would otherwise complain that the constructor hadn't returned a blessed object.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
