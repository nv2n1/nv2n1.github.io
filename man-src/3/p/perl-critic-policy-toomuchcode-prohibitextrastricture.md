---
title: "Perl::Critic::Policy::TooMuchCode::ProhibitExtraStricture(3)"
name: "perl-critic-policy-toomuchcode-prohibitextrastricture"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-toomuchcode-prohibitextrastricture/"
description: "TooMuchCode::ProhibitExtraStricture – Find unnecessary 'use strict'"
---

<p>TooMuchCode::ProhibitExtraStricture -- Find unnecessary 'use strict'</p> <h2>DESCRIPTION</h2>
<p>Code stricture is good but that does not mean you always need to put &quot;use strict&quot; in your code. Several other modules enable code stricture in the current scope, effectively the same having &quot;use strict&quot;</p>
<p>Here's a list of those modules:</p>

<pre>    Moose
    Mouse
    Moo
    Mo
    Moose::Role
    Mouse::Role
    Moo::Role
    Test2::V0
</pre>
<p>When one of these modules are used, &quot;use strict&quot; is considered redundant and is marked as violation by this policy.</p> <h3>Configuration</h3>
<p>The builtin list of stricture modules is obviously not comprehensive. You could extend the list by setting the &quot;stricture_modules&quot; in the config. For example, with the following setting, two modules, &quot;Foo&quot; and &quot;Bar&quot;, are appended to the list of stricture modules.</p>

<pre>    [TooMuchCode::ProhibitExtraStricture]
    stricture_modules = Foo Bar
</pre>
