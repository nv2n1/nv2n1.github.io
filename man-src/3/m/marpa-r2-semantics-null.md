---
title: "Marpa::R2::Semantics::Null(3)"
name: "marpa-r2-semantics-null"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-semantics-null/"
description: "Marpa::R2::Semantics::Null – How the SLIF evaluates null rules and symbols"
---

<p>Marpa::R2::Semantics::Null – How the SLIF evaluates null rules and symbols</p> <h2>Overview</h2>
<p>In Marpa parses, rules and symbols can be nulled -- in other words they can derive the zero-length, or null, string. Which symbols can be, or are, nulled, depends on the grammar and the input. When a symbol or rule is not nulled, the symbol is said to be <b>visible</b>.</p>
<p>Even the start symbol can be nulled, in which case the entire parse derives the null string. A parse in which the start symbol is nulled is called a <b>null parse</b>.</p>
<p>When evaluating a parse, nulled rules and symbols are assigned values as described in the semantics document. This document provides additional detail on the assignment of values to nulled symbols.</p> <h2>Description</h2> <h3>Null values come from rules</h3>
<p>Nulled subtrees are pruned back to their topmost symbol. Lexemes are never nulled, so a nulled symbol is always the LHS of a rule instance, and the action is determined from the rule alternative.</p>
<p>A complication arises if the symbol appears on the LHS of more than one nullable rule alternative. Because the symbol is nulled, the input is no help in determining which rule alternative to use. The rule alternative whose semantics are used for a nulled symbol is determined as follows:</p>
<ul> <li>If all nullable rule alternatives have the same semantics, that semantics is used.</li> <li>If one of the nullable rule alternatives is empty (that is, has a zero-length RHS), then the empty alternative's semantics are used.</li> <li>In the remaining case, two or more of the rule alternatives have different action names, but none of the alternatives has a zero-length RHS. When this happens, Marpa throws an exception. One easy way to fix the issue, is to add an empty rule with the intended semantics.</li>
</ul>
<p>In determining whether the semantics of two nullable rule alternatives is &quot;the same&quot;, the blessing is taken into account. Two rule alternatives are considered to have different semantics if they are blessed differently.</p>
<p>The &quot;lost&quot; semantics of the non-topmost symbols and rules of null subtrees are usually not missed. Nulled subtrees cannot contain input, and therefore do not contain token symbols. So no token values are lost when nulled subtrees are pruned. As bushy as a null subtree might be, all of its symbols and rules are nulled.</p>
<p>Since nulled symbols and rules correspond to zero-length strings, so we are literally dealing here with the &quot;semantics of nothing&quot;. In theory the semantics of nothing can be arbitrarily complex. In practice it should be possible to keep them simple.</p> <h2>Example</h2>
<p>As already stated, Marpa prunes every null subtree back to its topmost null symbol. Here is an example:</p>

<pre>    sub do_L {
        shift;
        return 'L(' . ( join q{;}, map { $_ // '[ERROR!]' } @_ ) . ')';
    }
    sub do_R {
        return 'R(): I will never be called';
    }
    sub do_S {
        shift;
        return 'S(' . ( join q{;}, map { $_ // '[ERROR!]' } @_ ) . ')';
    }
    sub do_X { return 'X(' . $_[1] . ')'; }
    sub do_Y { return 'Y(' . $_[1] . ')'; }
    ## no critic (Variables::ProhibitPackageVars)
    our $null_A = 'null A';
    our $null_B = 'null B';
    our $null_L = 'null L';
    our $null_R = 'null R';
    our $null_X = 'null X';
    our $null_Y = 'null Y';
    ## use critic
    my $slg = Marpa::R2::Scanless::G-&gt;new(
        {   source =&gt; \&lt;&lt;'END_OF_DSL',
    :start ::= S
    S ::= L R     action =&gt; do_S
    L ::= A B X   action =&gt; do_L
    L ::=         action =&gt; null_L
    R ::= A B Y   action =&gt; do_R
    R ::=         action =&gt; null_R
    A ::=         action =&gt; null_A
    B ::=         action =&gt; null_B
    X ::=         action =&gt; null_X
    X ::= 'x'     action =&gt; do_X
    Y ::=         action =&gt; null_Y
    Y ::= 'y'     action =&gt; do_Y
    END_OF_DSL
        }
    );
    my $slr = Marpa::R2::Scanless::R-&gt;new(
        {   grammar           =&gt; $slg,
            semantics_package =&gt; 'main',
        }
    );
    $slr-&gt;read( \'x' );
</pre>
<p>If we write the unpruned parse tree in pre-order, depth-first, indenting children below their parents, we get something like this:</p>

<pre>        0: Visible Rule: S := L R
             1: Visible Rule L := A B X
                 1.1: Nulled Symbol A
                 1.2: Nulled Symbol B
                 1.3: Token, Value is 'x'
             2: Nulled Rule, Rule R := A B Y
                 2.1: Nulled Symbol A
                 2.2: Nulled Symbol B
                 2.3: Nulled Symbol Y
</pre>
<p>In this example, five symbols and a rule are nulled. The rule and three of the symbols are in a single subtree: 2, 2.1, 2.2 and 2.3. Marpa prunes every null subtree back to its topmost symbol, which in this case is the LHS of the rule numbered 2.</p>
<p>The pruned tree looks like this</p>

<pre>        0: Visible Rule: S := L R
             1: Visible Rule L := A B X
                 1.1: Nulled Symbol A
                 1.2: Nulled Symbol B
                 1.3: Token, Value is 'x'
             2: LHS of Nulled Rule, Symbol R
</pre>
<p>Nulled nodes 1.1, 1.2 and 2 were all kept, because they are topmost in their nulled subtree. All the other nulled nodes were discarded.</p>
<p>Here is the output:</p>

<pre>    S(L(null A;null B;X(x));null R)
</pre>
<p>In the output we see</p>
<ul> <li>The null value for symbol 1.1: &quot;&quot;null A&quot;&quot;. This comes from the empty rule for &quot;A&quot;.</li> <li>The null value for symbol 1.2: &quot;&quot;null B&quot;&quot;. This comes from the empty rule for &quot;B&quot;.</li> <li>The token value for symbol 1.3: &quot;&quot;x&quot;&quot;.</li> <li>An application of the rule evaluation closure for the rule &quot;L := A B X&quot;.</li> <li>The null value for rule 2: &quot;&quot;null R&quot;&quot;. This comes from the empty rule for &quot;R&quot;.</li> <li>An application of the rule evaluation closure for the rule &quot;S := L R&quot;</li>
</ul>
<p>We <b>do not</b> see any output for symbols 2.1 (&quot;A&quot;), 2.2 (&quot;B&quot;), or 2.3 (&quot;Y&quot;) because they were not topmost in the pruned subtree. We <b>do not</b> see an application of the rule evaluation closure for rule &quot;R := A B Y&quot;, because there is an empty rule for &quot;R&quot;, and that takes priority.</p> <h2>Copyright and License</h2>
<pre>  Copyright 2022 Jeffrey Kegler
  This file is part of Marpa::R2.  Marpa::R2 is free software: you can
  redistribute it and/or modify it under the terms of the GNU Lesser
  General Public License as published by the Free Software Foundation,
  either version 3 of the License, or (at your option) any later version.
  Marpa::R2 is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  Lesser General Public License for more details.
  You should have received a copy of the GNU Lesser
  General Public License along with Marpa::R2.  If not, see
  http://www.gnu.org/licenses/.
</pre>
