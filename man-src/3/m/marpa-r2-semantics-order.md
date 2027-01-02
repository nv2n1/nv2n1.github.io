---
title: "Marpa::R2::Semantics::Order(3)"
name: "marpa-r2-semantics-order"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-semantics-order/"
description: "Marpa::R2::Semantics::Order – How the SLIF ranks ambiguous parses"
---

<p>Marpa::R2::Semantics::Order – How the SLIF ranks ambiguous parses</p> <h2>Description</h2>
<p>Marpa allows ambiguous parses. While an unambiguous parse can produce at most one parse tree and one parse result, an ambiguous parse will produce a parse series. A parse series is a sequence of parse trees, each of which will have its own parse result.</p>
<p>This document describes ways of controlling the order in which the SLIF recognizer's value() method evaluates the parse trees of an ambiguous parse. It also describes ways to exclude selected parse trees from the parse series.</p> <h3>Default parse order</h3>
<p>By calling the recognizer's value() method repeatedly, Marpa can produce all the parse results in the current parse series. The default is for the parse results to be returned in an <b>arbitrary parse order</b>. This corresponds to the &quot;&quot;none&quot;&quot; value of the recognizer's &quot;ranking_method&quot; named argument.</p>
<p>Traversal of the parse trees in arbitrary parse order will be always be well-behaved in the sense that no two parse trees will be semantic duplicates, and no unique (semantic non-duplicate) parse tree will be omitted in it. No other property of arbitrary parse order is guaranteed. For example, the order may change each time the parse series is traversed.</p> <h3>Choicepoints</h3>
<p>When ranking, the logic traverses each node of the parse bocage. In this context, the nodes are also called &quot;choicepoints&quot;. From the point of view of the individual parse trees, the traversal will be top-down and left-to-right.</p>
<p>Each choicepoint has one or more &quot;choices&quot;. Often a choicepoint has only a single choice, in which case the choicepoint is called &quot;trivial&quot;. For two rule instances to be choices of the same choicepoint, they must end at the same location, and their rules must have the same LHS.</p>
<p>The terms &quot;choicepoint&quot; and &quot;choice&quot; are defined carefully in a separate document. That document also gives several examples of ranking, which are explained in detail.</p> <h3>Ranking methods</h3>
<p>SLIF recognizer objects have a &quot;ranking_method&quot; named argument, whose value can be the name of a ranking method, or &quot;&quot;none&quot;&quot;, indicating that the default ranking method is to be used.</p> <h3>The &quot;rule&quot; ranking method</h3>
<p>The rule method ranks alternative parses according to their rule alternatives. Every rule alternative has a <b>numeric rank</b>. A rule's rank can be specified using the the &quot;rank&quot; adverb argument for that RHS alternative. Rule ranks must be integers. They may be negative. If no numeric rank is specified, the numeric rank is 0.</p> <h3>The &quot;high_rule_only&quot; ranking method</h3>
<p>The &quot;high_rule_only&quot; ranking method is similar to the &quot;rule&quot; ranking method, except that, at every choicepoint, it discards all of the choices which have a rank lower than that of the highest ranked choice.</p>
<p>The &quot;high_rule_only&quot; ranking method can reduce the ambiguity of a parse, but it does not necessarily do so. This is because, at each choicepoint among the parse trees, it is possible that several of the choices, or all of them, will have the same rank as the highest ranked choice.</p> <h3>Rule ranking</h3>
<p>At each choicepoint, the choices are ranked as follows:</p>
<ul> <li><b>Different numeric ranks</b>: <p>If the two parse choices have different numeric ranks, they must also have different rule alternatives. The parse choice whose rule alternative has the higher numeric rank will rank high.</p> </li> <li><b>Same rule alternative</b>: <p>If the two parse choices have the same rule alternative, they rank as described under &quot;Null variant ranking&quot;.</p> </li> <li><b>Same numeric rank, different rule alternatives</b>: <p>Two different rule alternatives can have the same numeric rank. If the two parse choices are for rule alternatives that are different, but that have the same numeric rank, the relative order of the two parse choices is arbitrary.</p> </li>
</ul>
<p>Rule alternatives may be part of a single rule in the DSL -- for example, a prioritized rule. Lexical order within a DSL rule makes no difference when ranking rule alternatives. For example, it makes no difference if two rule alternatives come from the same prioritized rule; or from two different prioritized rules.</p> <h3>Null variant ranking</h3>
<p>Some rules have a RHS which contains <b>proper nullables</b>: symbols which may be nulled, but which are not nulling symbols. (Nulling symbols are symbols which are <b>always</b> nulled.)</p>
<p>When a rule alternative contains proper nullables, each instance of that rule creates a <b>nulling variant</b>. A <b>nulling variant</b> is a specific pattern of null and non-null symbols in a rule instance's RHS. In many cases, this creates an ambiguity -- different nulling variants can match the same substring in the input. In ambiguous parsings of this kind, some applications may want to rank nulling variants that start with non-null symbols higher. Other applications may want to do the opposite -- to rank nulling variants that start with null symbols higher.</p>
<p>The &quot;null-ranking&quot; adverb for RHS alternatives specifies which nulling variants are ranked high or low. If the &quot;null-ranking&quot; is &quot;&quot;low&quot;&quot;, then the closer a nulling variant places its <b>visible</b> (non-null) symbols to the start of the rule instance, the higher it ranks. A null ranking of &quot;low&quot; is the default. If the &quot;null-ranking&quot; is &quot;&quot;high&quot;&quot;, then the closer a nulling variant places its <b>null</b> symbols to the start of the rule instance, the higher it ranks. In ranking nulling variants with more than one proper nullable, major-to-minor is left-to-right.</p> <h3>A general approach to sorting parses</h3>
<p>The most general way to sort Marpa parses is for the application to take control. The application can set up the Marpa semantic actions so that the parse result of every parse tree is a &quot;&lt;rank, true_value&gt;&quot; duple. The duples can then be sorted by &quot;rank&quot;. Once the results are sorted, the &quot;rank&quot; element of the duple can be discarded. (Those familiar with the Schwartzian transform may note a resemblance. In Perl, duples can be implemented as references to arrays of 2 elements.)</p>
<p>The user needs to be careful. In theory, ambiguity can cause an exponential explosion in the number of results. In practice, ambiguity tends to get out of hand very easily. Producing and sorting all the parses can take a very long time.</p> <h2>Details</h2>
<p>This section contains additional explanations, not essential to understanding the rest of this document. Often they are formal or mathematical. While some people find these helpful, others find them distracting, which is why they are segregated here.</p> <h3>Duplicate parses</h3>
<p>When evaluating the parse trees in a parse series, Marpa never evaluates the same parse tree twice. What this means probably matches the programmer's intuition of what it should mean. Marpa considers two parse trees to be the same if they are <b>semantic equivalents</b>.</p>
<p>Two parse trees are semantic equivalents if and only if a recursive, top-down evaluation of each applies the same rules in the same order at the same G1 locations. If the semantics are deterministic, and if two parse trees are semantic equivalents according to this definition, the two parse trees will always produce the same parse result.</p>
<p>The two parse trees are called semantic equivalents, because from the point of view of a deterministic semantics they are indistinguishable. When the Marpa documentation refers to duplicate parses, unless otherwise stated, it means that the two are semantic equivalents.</p>
<p>Formally, <b>semantic equivalence</b> is defined as follows: Call the set of parse trees, &quot;T&quot;. <b>Semantic equivalence</b> is an equivalence relation on &quot;T&quot;. Call this relation &quot;~&quot;. Call &quot;E&quot;, the quotient set of &quot;T&quot; by &quot;~&quot;. In this document, the term <b>arbitrary parse order</b> is used to mean an arbitrary choice among the relations which are strict total orders of &quot;E&quot;.</p> <h2>Copyright and License</h2>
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
