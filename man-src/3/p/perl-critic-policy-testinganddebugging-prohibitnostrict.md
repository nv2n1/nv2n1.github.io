---
title: "Perl::Critic::Policy::TestingAndDebugging::ProhibitNoStrict(3)"
name: "perl-critic-policy-testinganddebugging-prohibitnostrict"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-testinganddebugging-prohibitnostrict/"
description: "Perl::Critic::Policy::TestingAndDebugging::ProhibitNoStrict – Prohibit various flavors of \"no strict\"."
---

<p>Perl::Critic::Policy::TestingAndDebugging::ProhibitNoStrict – Prohibit various flavors of &quot;no strict&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>There are good reasons for disabling certain kinds of strictures, But if you were wise enough to &quot;use strict&quot; in the first place, then it doesn't make sense to disable it completely. By default, any &quot;no strict&quot; statement will violate this policy. However, you can configure this Policy to allow certain types of strictures to be disabled (See &quot;CONFIGURATION&quot;). A bare &quot;no strict&quot; statement will always raise a violation.</p> <h2>CONFIGURATION</h2>
<p>The permitted strictures can be configured via the &quot;allow&quot; option. The value is a list of whitespace-delimited stricture types that you want to permit. These can be &quot;vars&quot;, &quot;subs&quot; and/or &quot;refs&quot;. An example of this customization:</p>

<pre>    [TestingAndDebugging::ProhibitNoStrict]
    allow = vars subs refs
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::TestingAndDebugging::RequireUseStrict</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2021 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
