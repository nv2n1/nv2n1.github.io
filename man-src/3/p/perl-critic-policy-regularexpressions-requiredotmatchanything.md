---
title: "Perl::Critic::Policy::RegularExpressions::RequireDotMatchAnything(3)"
name: "perl-critic-policy-regularexpressions-requiredotmatchanything"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-requiredotmatchanything/"
description: "Perl::Critic::Policy::RegularExpressions::RequireDotMatchAnything – Always use the \"/s\" modifier with regular expressions."
---

<p>Perl::Critic::Policy::RegularExpressions::RequireDotMatchAnything – Always use the &quot;/s&quot; modifier with regular expressions.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>When asked what &quot;.&quot; in a regular expression means, most people will say that it matches any character, which isn't true. It's actually shorthand for &quot;[^\n]&quot;. Using the &quot;s&quot; modifier makes &quot;.&quot; act like people expect it to.</p>

<pre>    my $match = m&lt; foo.bar &gt;xm;  # not ok
    my $match = m&lt; foo.bar &gt;xms; # ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>Be cautious about slapping modifier flags onto existing regular expressions, as they can drastically alter their meaning. See &lt;http://www.perlmonks.org/?node_id=484238&gt; for an interesting discussion on the effects of blindly modifying regular expression flags.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
