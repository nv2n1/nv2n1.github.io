---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitVersionStrings(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitversionstrings"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitversionstrings/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitVersionStrings – Don't use strings like \"v1.4\" or \"1.4.5\" when including other modules."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitVersionStrings – Don't use strings like &quot;v1.4&quot; or &quot;1.4.5&quot; when including other modules.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Whenever you &quot;use&quot; or &quot;require&quot; a module, you can specify a minimum version requirement. To ensure compatibility with older Perls, this version number should be expressed as a floating-point number. Do not use v-strings or three-part numbers. The Perl convention for expressing version numbers as floats is: version + (patch level / 1000).</p>

<pre>    use Foo v1.2    qw(foo bar);  # not ok
    use Foo 1.2.03  qw(foo bar);  # not ok
    use Foo 1.00203 qw(foo bar);  # ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
