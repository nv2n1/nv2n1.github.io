---
title: "Perl::Critic::Policy::TestingAndDebugging::RequireUseStrict(3)"
name: "perl-critic-policy-testinganddebugging-requireusestrict"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-testinganddebugging-requireusestrict/"
description: "Perl::Critic::Policy::TestingAndDebugging::RequireUseStrict – Always \"use strict\"."
---

<p>Perl::Critic::Policy::TestingAndDebugging::RequireUseStrict – Always &quot;use strict&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Using strictures is probably the single most effective way to improve the quality of your code. This policy requires that the 'use strict' statement must come before any other statements except &quot;package&quot;, &quot;require&quot;, and other &quot;use&quot; statements. Thus, all the code in the entire package will be affected.</p>
<p>There are special exemptions for Moose, Moose::Role, and Moose::Util::TypeConstraints because they enforces strictness; e.g. 'use Moose' is treated as equivalent to 'use strict'.</p>
<p>The maximum number of violations per document for this policy defaults to 1.</p> <h2>CONFIGURATION</h2>
<p>If you make use of things like Moose::Exporter, you can create your own modules that import the strict pragma into the code that is &quot;use&quot;ing them. There is an option to add to the default set of pragmata and modules in your <i>.perlcriticrc</i>: &quot;equivalent_modules&quot;.</p>

<pre>    [TestingAndDebugging::RequireUseStrict]
    equivalent_modules = MooseX::My::Sugar
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::TestingAndDebugging::ProhibitNoStrict</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
