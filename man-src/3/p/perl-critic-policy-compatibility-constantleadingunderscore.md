---
title: "Perl::Critic::Policy::Compatibility::ConstantLeadingUnderscore(3)"
name: "perl-critic-policy-compatibility-constantleadingunderscore"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-compatibility-constantleadingunderscore/"
description: "Perl::Critic::Policy::Compatibility::ConstantLeadingUnderscore – new enough \"constant\" module for leading underscores"
---

<p>Perl::Critic::Policy::Compatibility::ConstantLeadingUnderscore – new enough &quot;constant&quot; module for leading underscores</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks that if you have a constant with a leading underscore,</p>

<pre>    use constant _FOO ...  # leading underscore on name
</pre>
<p>then you explicitly declare &quot;use 5.6&quot; or &quot;use constant 1.02&quot;, or higher, since &quot;constant.pm&quot; before that did not allow leading underscores.</p>

<pre>    use constant _FOO =&gt; 123;        # bad
    use 5.006;
    use constant _FOO =&gt; 123;        # ok
    use constant 1.02;
    use constant _FOO =&gt; 123;        # ok
    use constant 1.02 _FOO =&gt; 123;   # ok
</pre>
<p>The idea is to avoid trouble in code which might run on Perl 5.005, or might in principle still run there. On that basis this policy is under the &quot;compatibility&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>Asking for the new enough module &quot;use constant 1.02&quot; is suggested, since it's the module feature which is required and the code might then still run on Perl 5.005 or earlier if the user has a suitable &quot;constant.pm&quot; from CPAN.</p> <h3>Details</h3>
<p>A version declaration must be before the first leading underscore, so it's checked before the underscore is attempted (and would give an error).</p>

<pre>    use constant _FOO =&gt; 123;        # bad
    use 5.006;
</pre>
<p>A &quot;require&quot; for the Perl version is not enough since &quot;use constant&quot; is at &quot;BEGIN&quot; time, before plain code.</p>

<pre>    require 5.006;                   # doesn't run early enough
    use constant _FOO =&gt; 123;        # bad
</pre>
<p>But a &quot;require&quot; within a &quot;BEGIN&quot; block is ok (a past style, still found occasionally).</p>

<pre>    BEGIN { require 5.006 }
    use constant _FOO =&gt; 123;        # ok
    BEGIN {
      require 5.006;
      and_other_setups ...;
    }
    use constant _FOO =&gt; 123;        # ok
</pre>
<p>Currently &quot;ConstantLeadingUnderscore&quot; pays no attention to any conditionals within the &quot;BEGIN&quot;, it assumes any &quot;require&quot; there always runs. It might be tricked by obscure tests but hopefully anything like that is rare or does the right thing anyway.</p>
<p>A quoted version number like</p>

<pre>    use constant '1.02';    # no good
</pre>
<p>is no good, only a bare number is recognised by the &quot;use&quot; statement as a version check. A string like that in fact goes through to &quot;constant&quot; as a name to define, and which it will reject.</p>
<p>Leading underscores in a multi-constant hash are not flagged, since new enough &quot;constant.pm&quot; to have multi-constants is new enough to have underscores. See Compatibility::ConstantPragmaHash for multi-constants version check.</p>

<pre>    use constant { _FOO =&gt; 1 };      # not checked
</pre>
<p>Leading double-underscore is disallowed by all versions of &quot;constant.pm&quot;. That's not reported by this policy since the code won't run at all.</p>

<pre>    use constant __FOO =&gt; 123;  # not allowed by any constant.pm
</pre> <h3>Drawbacks</h3>
<p>Explicitly adding required version numbers in the code can be irritating, especially if other things you're doing only run on 5.6 up anyway. But declaring what code needs is accurate, it allows maybe for backports of modules, and explicit versions can be grepped out to create or check <i>Makefile.PL</i> or <i>Build.PL</i> prereqs.</p>
<p>As always, if you don't care about this or if you only ever use Perl 5.6 anyway then you can disable &quot;ConstantLeadingUnderscore&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Compatibility::ConstantLeadingUnderscore]
</pre> <h2>OTHER WAYS TO DO IT</h2>
<p>It's easy to write your own constant subr and it can have any name at all (anything acceptable to Perl), bypassing the sanity checks or restrictions in &quot;constant.pm&quot;. Only the &quot;()&quot; prototype is a bit obscure.</p>

<pre>    sub _FOO () { return 123 }
</pre>
<p>The key benefit of subs like this, whether from &quot;constant.pm&quot; or explicitly, is that the value is inlined and can be constant-folded in an arithmetic expression etc (see &quot;Constant Functions&quot; in perlsub).</p>

<pre>    print 2*_FOO;   # folded to 246 at compile-time
</pre>
<p>The purpose of a leading underscore is normally a hint that the sub is meant to be private to the module and/or its friends. If you don't need the constant folding then a &quot;my&quot; scalar is even more private, being invisible to anything outside relevant scope,</p>

<pre>    my $FOO = 123;         # more private
    # ...
    do_something ($FOO);   # nothing to constant-fold anyway
</pre>
<p>The scalar returned from &quot;constant.pm&quot; subs is flagged read-only, which might prevent accidental mis-use when passed around. The &quot;Readonly&quot; module gives the same effect on variables. If you have &quot;Readonly::XS&quot; then it's just a flag too (no performance penalty on using the value).</p>

<pre>    use Readonly;
    Readonly::Scalar my $FOO =&gt; 123;
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::Compatibility::ConstantPragmaHash, Perl::Critic::Policy::ValuesAndExpressions::ProhibitConstantPragma, Perl::Critic::Policy::Modules::RequirePerlVersion</p>
<p>constant, &quot;Constant Functions&quot; in perlsub</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
