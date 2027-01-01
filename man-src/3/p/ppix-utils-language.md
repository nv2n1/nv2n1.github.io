---
title: "PPIx::Utils::Language(3)"
name: "ppix-utils-language"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-utils-language/"
description: "PPIx::Utils::Language – Utility functions for PPI related to the Perl language"
---

<p>PPIx::Utils::Language – Utility functions for PPI related to the Perl language</p> <h2>SYNOPSIS</h2>
<pre><code>    use PPIx::Utils::Language ':all';</code></pre><h2>DESCRIPTION</h2>
<p>This package is a component of PPIx::Utils that contains functions related to aspects of the Perl language.</p> <h2>FUNCTIONS</h2>
<p>All functions can be imported by name, or with the tag &quot;:all&quot;.</p> <h3>precedence_of</h3>
<pre>    my $precedence = precedence_of($element);
</pre>
<p>Given a PPI::Token::Operator or a string, returns the precedence of the operator, where 1 is the highest precedence. Returns undef if the precedence can't be determined (which is usually because it is not an operator).</p> <h3>symbol_without_sigil</h3>
<pre>    my $name = symbol_without_sigil($symbol);
</pre>
<p>Returns the name of the specified symbol with any sigil at the front. The parameter can be a vanilla Perl string or a PPI::Element.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p>
<p>Code originally from Perl::Critic::Utils by Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt; and Perl::Critic::Utils::Perl by Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005-2011 Imaginative Software Systems, 2007-2011 Elliot Shank, 2017 Dan Book.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Utils, Perl::Critic::Utils::Perl</p>
