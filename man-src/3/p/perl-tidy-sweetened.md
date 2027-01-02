---
title: "Perl::Tidy::Sweetened(3)"
name: "perl-tidy-sweetened"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-tidy-sweetened/"
description: "Perl::Tidy::Sweetened – Tweaks to Perl::Tidy to support some syntactic sugar"
---

<p>Perl::Tidy::Sweetened – Tweaks to Perl::Tidy to support some syntactic sugar</p> <h2>VERSION</h2>
<p>version 1.20</p>  <h2>DESCRIPTION</h2>
<p>There are a number of modules on CPAN that allow users to write their classes with a more &quot;modern&quot; syntax. These tools eliminate the need to shift off $self, can support type checking and offer other improvements. Unfortunately, they can break the support tools that the Perl community has come to rely on. This module attempts to work around those issues.</p>
<p>The module uses Perl::Tidy's &quot;prefilter&quot; and &quot;postfilter&quot; hooks to support &quot;method&quot; and &quot;func&quot; keywords, including the (possibly multi-line) parameter lists. This is quite an ugly hack, but it is the recommended method of supporting these new keywords (see the 2010-12-17 entry in the Perl::Tidy CHANGES &lt;https://metacpan.org/source/SHANCOCK/Perl-Tidy-20120714/CHANGES&gt; file). <b>The resulting formatted code will leave the parameter lists untouched.</b></p>
<p>&quot;Perl::Tidy::Sweetened&quot; attempts to support the syntax outlined in the following modules, but most of the new syntax styles should work:</p>
<ul> <li>p5-mop</li> <li>Method::Signatures::Simple</li> <li>MooseX::Method::Signatures</li> <li>MooseX::Declare</li> <li>Moops</li> <li>perl 5.20 signatures</li> <li>Kavorka</li>
</ul> <h2>THANKS</h2>
<p>The idea and much of original code taken from Jonathan Swartz' blog &lt;http://www.openswartz.com/2010/12/19/perltidy-and-method-happy-together/&gt;.</p> <h2>SEE ALSO</h2>
<p>Perl::Tidy</p> <h2>AUTHOR</h2>
<p>Mark Grimes &lt;mgrimes@cpan.org&gt;</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/mvgrimes/Perl-Tidy-Sweetened&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mvgrimes/Perl-Tidy-Sweetened/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mark Grimes &lt;mgrimes@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
