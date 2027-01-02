---
title: "Perl::Critic::Policy::Compatibility::ConstantPragmaHash(3)"
name: "perl-critic-policy-compatibility-constantpragmahash"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-compatibility-constantpragmahash/"
description: "Perl::Critic::Policy::Compatibility::ConstantPragmaHash – new enough \"constant\" module for multiple constants"
---

<p>Perl::Critic::Policy::Compatibility::ConstantPragmaHash – new enough &quot;constant&quot; module for multiple constants</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It requires that when you use the hash style multiple constants of &quot;use constant&quot; that you explicitly declare either Perl 5.8 or &quot;constant&quot; 1.03 or higher.</p>

<pre>    use constant { AA =&gt; 1, BB =&gt; 2 };       # bad
    use 5.008;
    use constant { CC =&gt; 1, DD =&gt; 2 };       # ok
    use constant 1.03;
    use constant { EE =&gt; 1, FF =&gt; 2 };       # ok
    use constant 1.03 { GG =&gt; 1, HH =&gt; 2 };  # ok
</pre>
<p>The idea is to keep you from using the multi-constant feature in code which might run on Perl 5.6, or might in principle still run there. On that basis this policy is under the &quot;compatibility&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>If you declare &quot;constant 1.03&quot; then the code can still run on Perl 5.6 and perhaps earlier if the user gets a suitably newer &quot;constant&quot; module from CPAN. Or of course for past compatibility just don't use the hash style at all!</p> <h3>Details</h3>
<p>A version declaration must be before the first multi-constant, so it's checked before the multi-constant is attempted and gives an obscure error.</p>

<pre>    use constant { X =&gt; 1, Y =&gt; 2 };       # bad
    use 5.008;
</pre>
<p>A &quot;require&quot; for the perl version is not enough since &quot;use constant&quot; is at &quot;BEGIN&quot; time, before plain code.</p>

<pre>    require 5.008;                         # doesn't run early enough
    use constant { X =&gt; 1, Y =&gt; 2 };       # bad
</pre>
<p>But a &quot;require&quot; within a &quot;BEGIN&quot; block is ok (a past style, still found occasionally).</p>

<pre>    BEGIN { require 5.008 }
    use constant { X =&gt; 1, Y =&gt; 2 };       # ok
    BEGIN {
      require 5.008;
      and_other_setups ...;
    }
    use constant { X =&gt; 1, Y =&gt; 2 };       # ok
</pre>
<p>Currently &quot;ConstantPragmaHash&quot; pays no attention to any conditionals within the &quot;BEGIN&quot;, it assumes any &quot;require&quot; there always runs. It could be tricked by some obscure tests but hopefully anything like that is rare or does the right thing anyway.</p>
<p>A quoted version number like</p>

<pre>    use constant '1.03';    # no good
</pre>
<p>is no good, only a bare number is recognised by &quot;use&quot; and acted on by ConstantPragmaHash. A string like that goes through to &quot;constant&quot; as if a name to define (which you'll see it objects to as soon as you try run it).</p> <h3>Drawbacks</h3>
<p>Explicitly adding required version numbers in the code can be irritating, especially if other things you're doing only run on 5.8 up anyway. But declaring what code needs is accurate, it allows maybe for backports of modules, and explicit versions can be grepped out to create or check <i>Makefile.PL</i> or <i>Build.PL</i> prereqs.</p>
<p>As always if you don't care about this or if you only ever use Perl 5.8 anyway then you can disable &quot;ConstantPragmaHash&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Compatibility::ConstantPragmaHash]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::Compatibility::ConstantLeadingUnderscore, Perl::Critic::Policy::ValuesAndExpressions::ProhibitConstantPragma, Perl::Critic::Policy::Modules::RequirePerlVersion</p>
<p>constant, &quot;Constant Functions&quot; in perlsub</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
