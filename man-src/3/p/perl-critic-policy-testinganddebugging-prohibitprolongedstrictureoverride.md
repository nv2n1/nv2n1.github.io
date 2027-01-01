---
title: "Perl::Critic::Policy::TestingAndDebugging::ProhibitProlongedStrictureOverride(3)"
name: "perl-critic-policy-testinganddebugging-prohibitprolongedstrictureoverride"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-testinganddebugging-prohibitprolongedstrictureoverride/"
description: "Perl::Critic::Policy::TestingAndDebugging::ProhibitProlongedStrictureOverride – Don't turn off strict for large blocks of code."
---

<p>Perl::Critic::Policy::TestingAndDebugging::ProhibitProlongedStrictureOverride – Don't turn off strict for large blocks of code.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Every agrees that &quot;use strict&quot; is the first step to writing maintainable code in Perl. However, sometimes &quot;strict&quot; is a little too strict. In those cases, you can turn it off briefly with a &quot;no strict&quot; directive.</p>
<p>This policy checks that &quot;no strict&quot; is only in effect for a small number of statements.</p> <h2>CONFIGURATION</h2>
<p>The default number of statements allowed per &quot;no strict&quot; is three. To override this number, put the following in your <i>.perlcriticrc</i>:</p>

<pre>    [TestingAndDebugging::ProhibitProlongedStrictureOverride]
    statements = 5
</pre> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
