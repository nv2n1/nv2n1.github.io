---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitDuplicateHashKeys(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitduplicatehashkeys"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitduplicatehashkeys/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitDuplicateHashKeys – disallow duplicate literal hash keys"
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitDuplicateHashKeys – disallow duplicate literal hash keys</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It reports duplicate literal hash keys in a hash assignment or anonymous hashref.</p>

<pre>    my %hash = (red   =&gt; 1,
                green =&gt; 2,
                red   =&gt; 3,    # bad
               );
    my $hashref = { red   =&gt; 1,
                    red   =&gt; 3,   # bad
                  };
</pre>
<p>Writing duplicate literal keys is probably a mistake or too much cut and paste, and if the values are different will make it unclear to human readers what was meant. On that basis this policy is under the &quot;bugs&quot; theme and medium severity (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>Perl is happy to run code like the above. The value of the last &quot;red&quot; is stored. As runtime behaviour, this is good since you can give defaults which further values from a caller or similar can replace. For example,</p>

<pre>    sub new {
      my $class = shift;
      return bless { foo =&gt; 'default',
                     bar =&gt; 'default',
                     @_ }, $class;
    }
    MyClass-&gt;new (foo =&gt; 'caller value'); # overriding 'default'
</pre> <h3>Expressions</h3>
<p>Expressions within a hash list cannot be checked in general. Some concatenations of literals are recognised though they're probably unusual.</p>

<pre>    my %hash = (ab      =&gt; 1,
                'a'.'b' =&gt; 2);  # bad
    my %hash = (__PACKAGE__.'a' =&gt; 1,
                __PACKAGE__.'a' =&gt; 2);  # bad
</pre>
<p>Function calls etc within a list might return an odd or even number of values. Fat commas &quot;=&gt;&quot; are taken as indicating a key when in doubt.</p>

<pre>    my %hash = (blah()    =&gt; 1,  # guided by =&gt;
                a         =&gt; 2,
                a         =&gt; 3); # bad
    my %hash = (blah(),
                a         =&gt; 2,  # guided by =&gt;
                a         =&gt; 3); # bad
</pre>
<p>A hash substitution is always an even number of arguments,</p>

<pre>    my %hash = (a         =&gt; 1,
                %blah,           # even number
                a         =&gt; 5); # bad, duplicate
</pre>
<p>qw() words are recognised too</p>

<pre>    my %hash = (qw(foo value1
                   foo value2));  # bad
</pre> <h3>Disabling</h3>
<p>If you don't care about this you can always disable &quot;ProhibitDuplicateHashKeys&quot; from your <i>.perlcriticrc</i> file in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-ValuesAndExpressions::ProhibitDuplicateHashKeys]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::CodeLayout::RequireTrailingCommas, Perl::Critic::Policy::CodeLayout::RequireTrailingCommaAtNewline</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2020, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
