---
title: "Perl::Critic::Policy::Modules::RequireEndWithOne(3)"
name: "perl-critic-policy-modules-requireendwithone"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-requireendwithone/"
description: "Perl::Critic::Policy::Modules::RequireEndWithOne – End each module with an explicitly \"1;\" instead of some funky expression."
---

<p>Perl::Critic::Policy::Modules::RequireEndWithOne – End each module with an explicitly &quot;1;&quot; instead of some funky expression.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>All files included via &quot;use&quot; or &quot;require&quot; must end with a true value to indicate to the caller that the include was successful. The standard practice is to conclude your .pm files with &quot;1;&quot;, but some authors like to get clever and return some other true value like &quot;return &quot;Club sandwich&quot;;&quot;. We cannot tolerate such frivolity! OK, we can, but we don't recommend it since it confuses the newcomers.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &quot;cdolan@cpan.org&quot;</p>
<p>Some portions cribbed from Perl::Critic::Policy::Modules::RequireExplicitPackage.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Chris Dolan and Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
