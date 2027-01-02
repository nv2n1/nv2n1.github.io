---
title: "Marpa::R2::Deprecated::Stuifzand(3)"
name: "marpa-r2-deprecated-stuifzand"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-deprecated-stuifzand/"
description: "Marpa::R2::Deprecated::Stuifzand – Stuifzand Interface (DEPRECATED)"
---

<p>Marpa::R2::Deprecated::Stuifzand - Stuifzand Interface (DEPRECATED)</p> <h2>THE STUIFZAND INTERFACE IS DEPRECATED</h2>
<p>The Stuifzand interface (also sometimes called the &quot;BNF interface&quot;) is deprecated. PLEASE DO NOT USE IT FOR NEW DEVELOPMENT.</p> <h2>Synopsis</h2>
<pre><code>    use Marpa::R2;
    my $grammar = Marpa::R2::Grammar-&gt;new(
        {   
            actions        =&gt; 'My_Actions',
            default_action =&gt; 'do_first_arg',
            source          =&gt; \(&lt;&lt;'END_OF_SOURCE'),
    :start ::= Script
    Script ::= Expression+ separator =&gt; &lt;op comma&gt; action =&gt; do_script
    Expression ::=
        Number
        | (&lt;op lparen&gt;) Expression (&lt;op rparen&gt;) action =&gt; do_parens assoc =&gt; group
       || Expression (&lt;op pow&gt;) Expression action =&gt; do_pow assoc =&gt; right
       || Expression (&lt;op times&gt;) Expression action =&gt; do_multiply
        | Expression (&lt;op divide&gt;) Expression action =&gt; do_divide
       || Expression (&lt;op add&gt;) Expression action =&gt; do_add
        | Expression (&lt;op subtract&gt;) Expression action =&gt; do_subtract
    END_OF_SOURCE
        }
    );</code></pre><h2>Overview</h2>
<p>This page is the reference for the Marpa's &quot;Stuifzand interface&quot;, also called its &quot;BNF interface&quot;. Use of the Stuifzand interface is now deprecated, in favor of the SLIF interface. Almost all of the functionality of the Stuifzand interface can be duplicated in the SLIF interface by switching immediately to external scanning, and never switching back to internal scanning. To switch immediately to external scanning in the SLIF, specify a length of zero for its initial read(). For more details, see the document for the SLIF itself.</p> <h2>The source string</h2>
<p>Stuifzand interface source strings are specified using the the &quot;source&quot; named argument of Marpa::R2's grammars. BNF source strings perform the functions of the &quot;rules&quot; and the &quot;start&quot; named arguments of Marpa grammars. When the &quot;source&quot; named argument is used to specify a grammar, the &quot;rules&quot; and &quot;start&quot; named arguments should not be used, and vice versa. The syntax for the Stuifzand interface's source string is the same as the syntax for the SLIF DSL, except that features and syntax not relevant to the Stuifzand interface are not supported.</p>
<p>Everything related to L0 grammars is unsupported. L0 grammars do not exist in the Stuifzand interface. Lexemes, character classes and quoted strings all implicitly require a L0 grammar to exist and therefore, they also are not supported.</p>
<p>Since the Stuifzand interface does not implement internal scanning, everything to do with internal scanning is unsupported. SLIF parse events are the most visible of these features.</p>
<p>In most cases, when features have introduced after the SLIF replaced the Stuifzand interface as Marpa's primary interface, those features have been retro-ported if they make sense in the Stuifzand context. However, this will necessarily always be the case in the future.</p>
<p>Here is a list of some of the unsupported SLIF DSL features,</p>
<ul> <li>Character classes <p>These implicitly use the L0 grammar.</p> </li> <li>Quoted strings <p>These implicitly use the L0 grammar.</p> </li> <li>Discard rules <p>&quot;:discard&quot; rules control the behavior of the L0 grammar.</p> </li> <li>The lexeme and lexeme default statements <p>The &quot;:lexeme&quot; pseudo-rule and the lexeme default statement define the behavior of lexemes. Lexemes in the SLIF sense do not exist in the Stuifzand interface.</p> </li> <li>L0 rules <p>Rules with the tilde declarator (&quot;&quot;~&quot;&quot;) defined L0 rules.</p> </li> <li>Event declarations <p>Parse events exist to trigger returns from the SLIF internal scanning methods.</p> </li> <li>The pause adverb <p>The pause adverb exists to trigger returns from the SLIF internal scanning methods.</p> </li> <li>The priority adverb <p>The priority adverb defines lexeme priorities. Lexemes in the SLIF sense do not exist in the Stuifzand interface.</p> </li> <li>Actions specified as array descriptors <p>Actions specified as array descriptors, for example,</p>  <pre>    action =&gt; [start,length,value]
    </pre> <p>exist primarily to support lexeme semantics. They can also specify rule semantics, but their functionality has not been retro-ported to the Stuifzand interface, and probably never will be.</p> </li>
</ul> <h2>Copyright and License</h2>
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
