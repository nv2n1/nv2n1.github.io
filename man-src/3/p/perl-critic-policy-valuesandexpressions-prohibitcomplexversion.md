---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitComplexVersion(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitcomplexversion"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitcomplexversion/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitComplexVersion – Prohibit version values from outside the module."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitComplexVersion – Prohibit version values from outside the module.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>One tempting way to keep a group of related modules at the same version number is to have all of them import the version number from a designated module. For example, module &quot;Foo::Master&quot; could be the version master for the &quot;Foo&quot; package, and all other modules could use its $VERSION by</p>

<pre>    use Foo::Master; our $VERSION = $Foo::Master::VERSION;
</pre>
<p>This turns out not to be a good idea, because all sorts of unintended things can happen - anything from unintended version number changes to denial-of-service attacks (since &quot;Foo::Master&quot; is executed by the 'use').</p>
<p>This policy examines statements that assign to $VERSION, and declares a violation under two circumstances: first, if that statement uses a fully-qualified symbol that did not originate in a package declared in the file; second if there is a &quot;use&quot; statement on the same line that makes the assignment.</p>
<p>By default, an exception is made for &quot;use version;&quot; because of its recommendation by Perl Best Practices. See the &quot;forbid_use_version&quot; configuration variable if you do not want an exception made for &quot;use version;&quot;.</p> <h2>CONFIGURATION</h2>
<p>The construction</p>

<pre>    use version; our $VERSION = qv('1.2.3');
</pre>
<p>is exempt from this policy by default, because it is recommended by Perl Best Practices. Should you wish to identify &quot;use version;&quot; as a violation, add the following to your perlcriticrc file:</p>

<pre>    [ValuesAndExpressions::ProhibitComplexVersion]
    forbid_use_version = 1
</pre> <h2>CAVEATS</h2>
<p>This code assumes that the hallmark of a violation is a 'use' on the same line as the $VERSION assignment, because that is the way to have it seen by ExtUtils::MakeMaker-&gt;<b>parse_version()</b>. Other ways to get a version value from outside the module can be imagined, and this policy is currently oblivious to them.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>wyant at cpan dot org</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009-2023 Tom Wyant</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
