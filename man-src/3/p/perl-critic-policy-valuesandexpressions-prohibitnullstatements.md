---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitNullStatements(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitnullstatements"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitnullstatements/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitNullStatements – disallow empty statements (stray semicolons)"
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitNullStatements – disallow empty statements (stray semicolons)</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It prohibits empty statements, ie. bare &quot;;&quot; semicolons. This can be a typo doubling up a semi like</p>

<pre>    use Foo;;    # bad
</pre>
<p>Or a stray left at the end of a control structure like</p>

<pre>    if ($foo) {
      print &quot;foo\n&quot;;
      return;
    };           # bad
</pre>
<p>An empty statement is harmless, so this policy is under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic) and medium severity. It's surprisingly easy to leave a semi behind when chopping code around, especially when changing a statement to a loop or conditional.</p> <h3>Allowed forms</h3>
<p>A C style &quot;for (;;) { ...}&quot; loop is ok. Those semicolons are expression separators and empties there are quite usual.</p>

<pre>    for (;;) {   # ok
      print &quot;infinite loop\n&quot;;
    }
</pre>
<p>A semicolon at the start of a &quot;map&quot; or &quot;grep&quot; block is allowed. It's commonly used to ensure Perl parses it as a block, not an anonymous hash. (Perl decides at the point it parses the &quot;{&quot;. A &quot;;&quot; there forces a block when it might otherwise guess wrongly. See &quot;map&quot; in perlfunc for more on this.)</p>

<pre>    map {; $_, 123} @some_list;      # ok
    grep {# this is a block
          ;                          # ok
          length $_ and $something } @some_list;
</pre>
<p>The &quot;map&quot; form is much more common than the &quot;grep&quot;, but both suffer the same ambiguity. &quot;grep&quot; doesn't normally inspire people to quite such convoluted forms as &quot;map&quot; does.</p> <h3>Try/Catch Blocks</h3>
<p>The &quot;Try&quot;, &quot;TryCatch&quot; and &quot;Syntax::Feature::Try&quot; modules all add new &quot;try&quot; block statement forms. These statements don't require a terminating semicolon (the same as an &quot;if&quot; doesn't require one). Any semicolon there is reckoned as a null statement.</p>

<pre>    use TryCatch;
    sub foo {
      try { attempt_something() }
      catch { error_recovery()  };   # bad
    }
</pre>
<p>This doesn't apply to other try modules such as &quot;Try::Tiny&quot; and friends. They're implemented as ordinary function calls (with prototypes), so a terminating semicolon is normal for them.</p>

<pre>    use Try::Tiny;
    sub foo {
      try { attempt_something() }
      catch { error_recovery()  };   # ok
    }
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>&quot;allow_perl4_semihash&quot; (boolean, default false)</dt> 
<dd>If true then Perl 4 style documentation comments like the following are allowed.  <pre>    ;# Usage: 
    ;#      require 'mypkg.pl';
    ;#      ...
    </pre> <p>The &quot;;&quot; must be at the start of the line. This is fairly outdated, so it's disabled by default. If you're crunching through some old code you can enable it by adding to your <i>.perlcriticrc</i> file</p>  <pre>    [ValuesAndExpressions::ProhibitNullStatements]
    allow_perl4_semihash=1
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::CodeLayout::RequireFinalSemicolon</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
