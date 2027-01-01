---
title: "Perl::Critic::Policy::RegularExpressions::ProhibitUnusualDelimiters(3)"
name: "perl-critic-policy-regularexpressions-prohibitunusualdelimiters"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-prohibitunusualdelimiters/"
description: "Perl::Critic::Policy::RegularExpressions::ProhibitUnusualDelimiters – Use only \"//\" or \"{}\" to delimit regexps."
---

<p>Perl::Critic::Policy::RegularExpressions::ProhibitUnusualDelimiters – Use only &quot;//&quot; or &quot;{}&quot; to delimit regexps.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Perl lets you delimit regular expressions with almost any character, but most choices are illegible. Compare these equivalent expressions:</p>

<pre>  s/foo/bar/;   # good
  s{foo}{bar};  # good
  s#foo#bar#;   # bad
  s;foo;bar;;   # worse
  s|\|\||\||;   # eye-gouging bad
</pre> <h2>CONFIGURATION</h2>
<p>There is one option for this policy, &quot;allow_all_brackets&quot;. If this is true, then, in addition to allowing &quot;//&quot; and &quot;{}&quot;, the other matched pairs of &quot;()&quot;, &quot;[]&quot;, and &quot;&lt;&gt;&quot; are allowed.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
