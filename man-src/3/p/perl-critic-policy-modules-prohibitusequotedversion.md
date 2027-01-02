---
title: "Perl::Critic::Policy::Modules::ProhibitUseQuotedVersion(3)"
name: "perl-critic-policy-modules-prohibitusequotedversion"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-prohibitusequotedversion/"
description: "Perl::Critic::Policy::Modules::ProhibitUseQuotedVersion – avoid quoted version number string in a \"use\" statement"
---

<p>Perl::Critic::Policy::Modules::ProhibitUseQuotedVersion – avoid quoted version number string in a &quot;use&quot; statement</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to quote a version number string as the sole argument to a &quot;use&quot; or &quot;no&quot; statement.</p>

<pre>    use Foo::Bar '1.50';      # bad
    use Foo::Bar 1.50;        # ok
    no Abc::Def '2.000_010';  # bad
    no Abc::Def 2.000_010;    # ok
</pre>
<p>The unquoted form uses Perl's builtin module version check (Perl 5.004 up) and is always enforced. The quoted form is passed to the module's import() and relies on it to do the check. If there's no import() then the quoted form is silently ignored.</p>
<p>&quot;Exporter&quot; as used by many modules provides an import() which checks a version number arg, so those modules are fine. But the idea of this policy is to do what works always and on that basis is under the &quot;bugs&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>The builtin module version check is new in Perl 5.004. For earlier versions both forms behave the same, with the string or number going through to the module &quot;import&quot; and so may or may not be checked. But even in code supporting older Perl it's good to write the unquoted number so later Perl will be certain to enforce it.</p>
<p>The policy only applies to a single number string argument, anything else is taken to be a module parameters.</p>

<pre>    no Abc::Def '123', 'ABC';   # ok
    use lib '..';               # ok
</pre>
<p>If you're a bit nervous about unquoting because floating point version numbers are often not exactly representable in binary, well, yes, that's true, but in practice it works, either by converting the same way everywhere in the program or by treated as a string to the &quot;version.pm&quot; module anyway.</p> <h3>Disabling</h3>
<p>If you're confident about the import() in modules you use and prefer the string form you can always disable &quot;ProhibitUseQuotedVersion&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Modules::ProhibitUseQuotedVersion]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitVersionStrings</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
