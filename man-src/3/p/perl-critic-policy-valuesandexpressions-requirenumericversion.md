---
title: "Perl::Critic::Policy::ValuesAndExpressions::RequireNumericVersion(3)"
name: "perl-critic-policy-valuesandexpressions-requirenumericversion"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-requirenumericversion/"
description: "Perl::Critic::Policy::ValuesAndExpressions::RequireNumericVersion – $VERSION a plain number"
---

<p>Perl::Critic::Policy::ValuesAndExpressions::RequireNumericVersion – $VERSION a plain number</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you to use a plain number in a module $VERSION so that Perl's builtin version works.</p>
<p>Any literal number is fine, or a string which is a number,</p>

<pre>    $VERSION = 123;           # ok
    $VERSION = '1.5';         # ok
    $VERSION = 1.200_001;     # ok
</pre>
<p>For Perl 5.10 and higher the extra forms of the &quot;version&quot; module too,</p>

<pre>    use 5.010;
    $VERSION = '1.200_001';   # ok for 5.10 up, version.pm
</pre>
<p>But a non-number string is not allowed,</p>

<pre>    $VERSION = '1.2alpha';    # bad
</pre>
<p>The idea of this requirement is that a plain number is needed for Perl's builtin module version checking like the following, and on that basis this policy is under the &quot;bugs&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>

<pre>    use Foo 1.0;
    Foo-&gt;VERSION(1);
</pre>
<p>A plain number is also highly desirable so applications can do their own compares like</p>

<pre>    if (Foo-&gt;VERSION &gt;= 1.234) {
</pre>
<p>In each case if $VERSION is not a number then it provokes warnings, and may end up appearing as a lesser version than intended.</p>

<pre>    Argument &quot;1.2.alpha&quot; isn't numeric in subroutine entry
</pre>
<p>If you've loaded the &quot;version.pm&quot; module then a $VERSION not accepted by &quot;version.pm&quot; will in fact croak, which is an unpleasant variant behaviour.</p>

<pre>    use version ();
    print &quot;version &quot;,Foo-&gt;VERSION,&quot;\n&quot;;
    # croaks &quot;Invalid version format ...&quot; if $Foo::VERSION is bad
</pre> <h3>Scripts</h3>
<p>This policy only looks at $VERSION in modules. $VERSION in a script can be anything since it won't normally be part of &quot;use&quot; checks etc. A script $VERSION is anything outside any &quot;package&quot; statement scope, or under an explicit &quot;package main&quot;.</p>

<pre>    package main;
    $VERSION = '1.5.prerelease';  # ok, script
    $main::VERSION = 'blah';      # ok, script
    $::VERSION = 'xyzzy';         # ok, script
</pre>
<p>A fully-qualified package name is recognised as belonging to a module,</p>

<pre>    $Foo::Bar::VERSION = 'xyzzy'; # bad
</pre> <h3>Underscores in Perl 5.8 and Earlier</h3>
<p>In Perl 5.8 and earlier a string like &quot;1.200_333&quot; is truncated to the numeric part, ie. 1.200, and can thus fail to satisfy</p>

<pre>    $VERSION = '1.222_333';   # bad
    use Foo 1.222_331;  # not satisfied by $VERSION='string' form
</pre>
<p>But an actual number literal with an &quot;_&quot; is allowed. Underscores in literals are stripped out (see perldata), but not in the automatic string to number conversion so a string like &quot;$VERSION = '1.222_333'&quot; provokes a warning and stops at 1.222.</p>

<pre>    $VERSION = 1.222_333;     # ok
</pre>
<p>On CPAN an underscore in a distribution version number is rated as a developer pre-release. But don't put it in module $VERSION strings due to the problems above. The suggestion is to include the underscore in the distribution filename but either omit it from the $VERSION or make it a number literal not a string,</p>

<pre>    $VERSION = 1.002003;    # ok
    $VERSION = 1.002_003;   # ok, but not for VERSION_FROM
</pre>
<p>&quot;ExtUtils::MakeMaker&quot; &quot;VERSION_FROM&quot; will take the latter as its numeric value, ie. &quot;1.002003&quot; not &quot;1.002_003&quot; as the distribution version. For the latter you can either put an explicit &quot;VERSION&quot; in <i>Makefile.PL</i></p>

<pre>    use ExtUtils::MakeMaker;
    WriteMakefile (VERSION =&gt; '1.002_003');
</pre>
<p>Or you can trick MakeMaker with a string plus &quot;eval&quot;,</p>

<pre>    $VERSION = '1.002_003';    # ok evalled down
    $VERSION = eval $VERSION;
</pre>
<p>&quot;MakeMaker&quot; sees the string &quot;1.002_003&quot; but at runtime the &quot;eval&quot; crunches it down to a plain number 1.002003. &quot;RequireNumericVersion&quot; notices such an &quot;eval&quot; and anything in $VERSION. Something bizarre in $VERSION won't be noticed, but that's too unlikely to worry about.</p> <h3>&quot;version&quot; module in Perl 5.10 up</h3>
<p>In Perl 5.10 &quot;use&quot; etc module version checks parse $VERSION with the &quot;version.pm&quot; module. This policy allows the &quot;version&quot; module forms if there's an explicit &quot;use 5.010&quot; or higher in the file.</p>

<pre>    use 5.010;
    $VERSION = '1.222_333';   # ok for 5.10
    $VERSION = '1.2.3';       # ok for 5.10
</pre>
<p>But this is still undesirable, as an application check like</p>

<pre>    if (Foo-&gt;VERSION &gt;= 1.234) {
</pre>
<p>gets the raw string from $VERSION and thus a non-numeric warning and truncation. Perhaps applications should let &quot;UNIVERSAL.pm&quot; do the work with say</p>

<pre>    if (eval { Foo-&gt;VERSION(1.234) }) {
</pre>
<p>or apply &quot;version-&gt;new()&quot; to one of the args. Maybe another policy to not explicitly compare $VERSION, or perhaps an option to tighten this policy to require numbers even in 5.10?</p> <h3>Exponential Format</h3>
<p>Exponential strings like &quot;1e6&quot; are disallowed</p>

<pre>    $VERSION = '2.125e6';   # bad
</pre>
<p>Except with the &quot;eval&quot; trick as per above</p>

<pre>    $VERSION = '2.125e6';   # ok
    $VERSION = eval $VERSION;
</pre>
<p>Exponential number literals are fine.</p>

<pre>    $VERSION = 1e6;         # ok
</pre>
<p>Exponential strings don't work in Perl 5.10 because they're not recognised by the &quot;version&quot; module (v0.82). They're fine in Perl 5.8 and earlier, but in the interests of maximum compatibility this policy treats such a string as non-numeric. Exponentials in versions should be unusual anyway.</p> <h3>Disabling</h3>
<p>If you don't care about this policy at all then you can disable from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-ValuesAndExpressions::RequireNumericVersion]
</pre> <h3>Other Ways to Do It</h3>
<p>The version number system with underscores, multi-dots, v-nums, etc is diabolical mess, and each new addition to it just seems to make it worse. Even the original floating point in version checks is asking for rounding error trouble, though normally fine in practice. A radical simplification is to just use integer version numbers.</p>

<pre>    $VERSION = 123;
</pre>
<p>If you want sub-versions then increment by 100 or some such. Even a YYYYMMDD date is a possibility.</p>

<pre>    $VERSION = 20110328;
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::Modules::RequireVersionVar, Perl::Critic::Policy::ValuesAndExpressions::ProhibitComplexVersion, Perl::Critic::Policy::ValuesAndExpressions::RequireConstantVersion</p>
<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitVersionStrings, Perl::Critic::Policy::Modules::ProhibitUseQuotedVersion</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
