---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitBooleanGrep(3)"
name: "perl-critic-policy-builtinfunctions-prohibitbooleangrep"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibitbooleangrep/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitBooleanGrep – Use \"any\" from \"List::Util\", \"List::SomeUtils\", or \"List::MoreUtils\" instead of \"grep\" in boolean context."
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitBooleanGrep – Use &quot;any&quot; from &quot;List::Util&quot;, &quot;List::SomeUtils&quot;, or &quot;List::MoreUtils&quot; instead of &quot;grep&quot; in boolean context.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Using &quot;grep&quot; in boolean context is a common idiom for checking if any elements in a list match a condition. This works because boolean context is a subset of scalar context, and grep returns the number of matches in scalar context. A non-zero number of matches means a match.</p>
<p>But consider the case of a long array where the first element is a match. Boolean &quot;grep&quot; still checks all of the rest of the elements needlessly. Instead, a better solution is to use the &quot;any&quot; function from either List::Util, List::SomeUtils, or List::MoreUtils. The &quot;any&quot; function will return as soon as a successful match is found, rather than processing the entire list. This saves time.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>CAVEATS</h2>
<p>The algorithm for detecting boolean context takes a LOT of shortcuts. There are lots of known false negatives. But, I was conservative in writing this, so I hope there are no false positives.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2021 Chris Dolan. Many rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
