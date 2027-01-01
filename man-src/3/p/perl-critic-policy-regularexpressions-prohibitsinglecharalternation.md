---
title: "Perl::Critic::Policy::RegularExpressions::ProhibitSingleCharAlternation(3)"
name: "perl-critic-policy-regularexpressions-prohibitsinglecharalternation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-prohibitsinglecharalternation/"
description: "Perl::Critic::Policy::RegularExpressions::ProhibitSingleCharAlternation – Use \"[abc]\" instead of \"a|b|c\"."
---

<p>Perl::Critic::Policy::RegularExpressions::ProhibitSingleCharAlternation – Use &quot;[abc]&quot; instead of &quot;a|b|c&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Character classes (like &quot;[abc]&quot;) are significantly faster than single character alternations (like &quot;(?:a|b|c)&quot;). This policy complains if you have more than one instance of a single character in an alternation. So &quot;(?:a|the)&quot; is allowed, but &quot;(?:a|e|i|o|u)&quot; is not.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
