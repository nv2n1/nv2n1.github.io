---
title: "Perl::Critic::Policy::TestingAndDebugging::ProhibitNoWarnings(3)"
name: "perl-critic-policy-testinganddebugging-prohibitnowarnings"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-testinganddebugging-prohibitnowarnings/"
description: "Perl::Critic::Policy::TestingAndDebugging::ProhibitNoWarnings – Prohibit various flavors of \"no warnings\"."
---

<p>Perl::Critic::Policy::TestingAndDebugging::ProhibitNoWarnings – Prohibit various flavors of &quot;no warnings&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>There are good reasons for disabling certain kinds of warnings. But if you were wise enough to &quot;use warnings&quot; in the first place, then it doesn't make sense to disable them completely. By default, any &quot;no warnings&quot; statement will violate this policy. However, you can configure this Policy to allow certain types of warnings to be disabled (See &quot;CONFIGURATION&quot;). A bare &quot;no warnings&quot; statement will always raise a violation.</p> <h2>CONFIGURATION</h2>
<p>The permitted warning types can be configured via the &quot;allow&quot; option. The value is a list of whitespace-delimited warning types that you want to be able to disable. See perllexwarn for a list of possible warning types. An example of this customization:</p>

<pre>    [TestingAndDebugging::ProhibitNoWarnings]
    allow = uninitialized once
</pre>
<p>If a true value is specified for the &quot;allow_with_category_restriction&quot; option, then any &quot;no warnings&quot; that restricts the set of warnings that are turned off will pass.</p>

<pre>    [TestingAndDebugging::ProhibitNoWarnings]
    allow_with_category_restriction = 1
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::TestingAndDebugging::RequireUseWarnings</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2021 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
