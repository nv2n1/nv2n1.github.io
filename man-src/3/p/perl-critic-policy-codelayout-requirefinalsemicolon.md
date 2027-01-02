---
title: "Perl::Critic::Policy::CodeLayout::RequireFinalSemicolon(3)"
name: "perl-critic-policy-codelayout-requirefinalsemicolon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-codelayout-requirefinalsemicolon/"
description: "Perl::Critic::Policy::CodeLayout::RequireFinalSemicolon – require a semicolon at the end of code blocks"
---

<p>Perl::Critic::Policy::CodeLayout::RequireFinalSemicolon – require a semicolon at the end of code blocks</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you to put a semicolon &quot;;&quot; on the final statement of a subroutine or block.</p>

<pre>    sub foo {
      do_something();      # ok
    }
    sub bar {
      do_something()       # bad
    }
</pre>
<p>The idea is that if you add more code you don't have to notice the previous line needs a terminator. It's also more like the C language, if you consider that a virtue.</p>
<p>This is only a matter of style since the code runs the same either way, and on that basis this policy is low severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p> <h3>Same Line Closing Brace</h3>
<p>By default (see &quot;CONFIGURATION&quot; below), a semicolon is not required when the closing brace is on the same line as the last statement. This is good for constants and one-liners.</p>

<pre>    sub foo { 'my-constant-value' }     # ok
    sub square { return $_[0] ** 2 }    # ok
</pre> <h3>Final Value Expression</h3>
<p>A semicolon is not required in places where the last statement is an expression giving a value.</p>

<pre>    map { some_thing();
          $_+123             # ok
        } @values;
    do {
      foo();
      1+2+3                  # ok
    }
</pre>
<p>This currently means</p>

<pre>    do grep map sort                         # builtins
    reduce any all none notall first         # List::Util
    pairfirst pairgrep pairmap
    mapp map_pairwise grepp grep_pairwise    # List::Pairwise
    firstp first_pairwise lastp last_pairwise
</pre>
<p>These module function names are always treated as expressions. There's no check for whether the respective module is actually in use. Fully qualified names like &quot;List::Util::first&quot; are recognised too.</p>
<p>&quot;do {} while&quot; or &quot;do {} until&quot; loops are ordinary blocks, not expression blocks, so still require a semicolon on the last statement inside.</p>

<pre>    do {
      foo()                  # bad
    } until ($condition);
</pre> <h3>Try/Catch Blocks</h3>
<p>The &quot;Try&quot;, &quot;TryCatch&quot; and &quot;Syntax::Feature::Try&quot; modules all add &quot;try&quot; block forms. These are blocks not requiring a terminating semicolon, the same as an &quot;if&quot; etc doesn't.</p>

<pre>    use TryCatch;
    sub foo {
      try {
          attempt_something();
      } catch {
          error_recovery();
      } # ok, no semi required here for TryCatch
    }
</pre>
<p>The insides of the &quot;try&quot; and &quot;catch&quot; are the same as other blocks, but the &quot;try&quot; statement itself doesn't require a semicolon. (See policy &quot;ValuesAndExpressions::ProhibitNullStatements&quot; to notice one added unnecessarily.)</p>
<p>For reference, &quot;PPI&quot; doesn't know &quot;try&quot;/&quot;catch&quot; specifically, so when they don't have a final semicolon the next statement runs together and the nature of those parts might be lost. This could upset things like recognition of &quot;for&quot; loops and could potentially make some perlcritic reports go wrong.</p>
<p>The &quot;try&quot;/&quot;catch&quot; block exemption here is only for the modules with this block syntax. There are other try modules such as &quot;Try::Tiny&quot; and friends where a final semicolon is normal and necessary if more code follows (because their &quot;try&quot; and &quot;catch&quot; are ordinary function calls prototyped to take code blocks).</p>

<pre>    use Try::Tiny;
    sub foo {
      try {
          attempt_something();
      } catch {
          error_recovery();
      } # bad, semi required here for Try::Tiny
    }
</pre> <h3>Disabling</h3>
<p>If you don't care about this you can always disable from your <i>.perlcriticrc</i> file in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-CodeLayout::RequireFinalSemicolon]
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>&quot;except_same_line&quot; (boolean, default true)</dt> 
<dd>If true (the default) then don't demand a semicolon if the closing brace is on the same line as the final statement.  <pre>    sub foo { return 123 }     # ok  if &quot;except_same_line=yes&quot;
                               # bad if &quot;except_same_line=no&quot;
    </pre> </dd> 
<dt>&quot;except_expression_blocks&quot; (boolean, default true)</dt> 
<dd>If true (the default) then don't demand a semicolon at the end of an expression block, as described under &quot;Final Value Expression&quot; above.  <pre>    # ok under &quot;except_expression_blocks=yes&quot;
    # bad under &quot;except_expression_blocks=no&quot;
    do { 1+2+3 }               
    map { $_+1 } @array
    grep {defined} @x
    </pre> <p>The statements and functions for this exception are currently hard coded. Maybe in the future they could be configurable, though multi-line expressions in this sort of thing tends to be unusual anyway. (See policy &quot;BuiltinFunctions::RequireSimpleSortBlock&quot; for example to demand &quot;sort&quot; is only one line.)</p> </dd>
</dl> <h2>BUGS</h2>
<p>It's very difficult to distinguish a code block from an anonymous hashref constructor if there might be a function prototype in force, eg.</p>

<pre>    foo { abc =&gt; 123 };   # hash ref normally
                          # code block if foo() has prototype
</pre>
<p>&quot;PPI&quot; tends to assume code. &quot;RequireFinalSemicolon&quot; currently assumes hashref so as to avoid false violations. Any &quot;try&quot;, &quot;catch&quot; or &quot;finally&quot; are presumed to be code blocks (the various Try modules). Perhaps other common or particular functions or syntax with code blocks could be recognised. In general this sort of ambiguity is another good reason to avoid function prototypes.</p>
<p>PPI as of its version 1.270 sometimes takes hashrefs in lists and arrarefs to be code blocks, eg.</p>

<pre>    ppidump 'foo({%y,x=&gt;1})'
    ppidump '[{%y,x=&gt;1}]'
    ppidump '[{x=&gt;1,%y}]'       # ok, hash
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::CodeLayout::RequireTrailingCommas, Perl::Critic::Policy::CodeLayout::RequireTrailingCommaAtNewline, Perl::Critic::Policy::Subroutines::RequireFinalReturn, Perl::Critic::Policy::ValuesAndExpressions::ProhibitNullStatements, Perl::Critic::Policy::BuiltinFunctions::RequireSimpleSortBlock</p>
<p>List::Util, List::Pairwise, Try, TryCatch, Syntax::Feature::Try</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses&gt;.</p>
