---
title: "Perl::Critic::Policy::ControlStructures::ProhibitDeepNests(3)"
name: "perl-critic-policy-controlstructures-prohibitdeepnests"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-controlstructures-prohibitdeepnests/"
description: "Perl::Critic::Policy::ControlStructures::ProhibitDeepNests – Don't write deeply nested loops and conditionals."
---

<p>Perl::Critic::Policy::ControlStructures::ProhibitDeepNests – Don't write deeply nested loops and conditionals.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Deeply nested code is often hard to understand and may be a sign that it needs to be refactored. There are several good books on how to refactor code. I like Martin Fowler's &quot;Refactoring: Improving The Design of Existing Code&quot;.</p> <h2>CONFIGURATION</h2>
<p>The maximum number of nested control structures can be configured via a value for &quot;max_nests&quot; in a <i>.perlcriticrc</i> file. Each for-loop, if-else, while, and until block is counted as one nest. Postfix forms of these constructs are not counted. The default maximum is 5. Customization in a <i>.perlcriticrc</i> file looks like this:</p>

<pre>    [ControlStructures::ProhibitDeepNests]
    max_nests = 3
</pre> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
