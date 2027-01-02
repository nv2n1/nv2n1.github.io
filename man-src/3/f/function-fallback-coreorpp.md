---
title: "Function::Fallback::CoreOrPP(3)"
name: "function-fallback-coreorpp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-fallback-coreorpp/"
description: "Function::Fallback::CoreOrPP – Functions that use non-core XS module but provide pure-Perl/core fallback"
---

<p>Function::Fallback::CoreOrPP – Functions that use non-core XS module but provide pure-Perl/core fallback</p> <h2>VERSION</h2>
<p>This document describes version 0.090 of Function::Fallback::CoreOrPP (from Perl distribution Function-Fallback-CoreOrPP), released on 2020-02-03.</p> <h2>SYNOPSIS</h2>
<pre><code> use Function::Fallback::CoreOrPP qw(clone unbless uniq);
 my $clone = clone({blah=&gt;1});
 my $unblessed = unbless($blessed_ref);
 my @uniq  = uniq(1, 3, 2, 1, 4);  # -&gt; (1, 3, 2, 4)</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions that use non-core XS modules (for best speed, reliability, feature, etc) but falls back to those that use core XS or pure-Perl modules when the non-core XS module is not available.</p>
<p>This module helps when you want to bootstrap your Perl application with a portable, dependency-free Perl script. In a vanilla Perl installation (having only core modules), you can use App::FatPacker to include non-core pure-Perl dependencies to your script.</p> <h2>FUNCTIONS</h2> <h3>clone($data) =&gt; $cloned</h3>
<p>Try to use Data::Clone's &quot;clone&quot;, but fall back to using Clone::PP's &quot;clone&quot;.</p> <h3>clone_list(@data) =&gt; @data</h3>
<p>A shortcut for:</p>

<pre> return map {clone($_)} @data
</pre> <h3>unbless($ref) =&gt; $unblessed_ref</h3>
<p>Try to use Acme::Damn's &quot;damn&quot; to unbless a reference but fall back to shallow copying.</p>
<p>NOTE: &quot;damn()&quot; <b>MODIFIES</b> the original reference. (XXX in the future an option to clone the reference first will be provided), while shallow copying will return a shallow copy.</p>
<p>NOTE: The shallow copy method currently only handles blessed {scalar,array,hash}ref as those are the most common.</p> <h3>uniq(@ary) =&gt; @uniq_ary</h3>
<p>Try to use List::MoreUtils's &quot;uniq&quot;, but fall back to using slower, pure-Perl implementation.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Function-Fallback-CoreOrPP&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Function-Fallback-CoreOrPP&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Function-Fallback-CoreOrPP&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>Clone::Any can also use multiple backends. I used to avoid it because Storable's &quot;dclone&quot; (which is used as the backend) did not support Regexp objects out of the box until version 3.08. Plus must use deparse to handle coderefs.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020, 2017, 2016, 2014 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
