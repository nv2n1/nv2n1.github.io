---
title: "Marpa::R2::Deprecated::NAIF::Semantics::Order(3)"
name: "marpa-r2-deprecated-naif-semantics-order"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-deprecated-naif-semantics-order/"
description: "Marpa::R2::Deprecated::NAIF::Semantics::Order – How the NAIF ranks ambiguous parses"
---

<p>Marpa::R2::Deprecated::NAIF::Semantics::Order – How the NAIF ranks ambiguous parses</p> <h2>THE NAIF INTERFACE IS DEPRECATED</h2>
<p>This document describes the NAIF interface, which is deprecated. PLEASE DO NOT USE IT FOR NEW DEVELOPMENT.</p> <h2>Description</h2>
<p>This document deals with Marpa's low-level NAIF interface. If you are new to Marpa, or are not sure which interface you are interested in, or do not know what the Named Argment InterFace (NAIF) is, you probably want to look instead at the document on semantics for the SLIF interface.</p>
<p>Marpa allows ambiguous parses. While an unambiguous parse can produce at most one parse tree and one parse result, an ambiguous parse will produce a parse series. A parse series is a sequence of parse trees, each of which will have its own parse result.</p>
<p>This document describes ways of controlling the order in which the NAIF recognizer's &quot;value&quot; method evaluates the parse trees of an ambiguous parse; It also describes ways to exclude selected parse trees from the parse series.</p>
<p>Almost all of what is said in this document also applies to the SLIF recognizer's &quot;value&quot; method. Certain named arguments which control the parse order are present in the NAIF, but are not present in the SLIF, and this accounts for the differences between the two.</p> <h3>Duplicate parses are eliminated</h3>
<p>When evaluating the parse trees in a parse series, Marpa never evaluates the same parse tree twice. What this means probably matches the programmer intuition of what it should mean. Marpa considers two parse trees to be the same if they are <b>semantic equivalents</b>.</p>
<p>Two parse trees are semantic equivalents if and only if a recursive, top-down evaluation of each applies the same rules in the same order at the same earleme locations. This definition implies that, given any deterministic semantics, two parse trees which are semantic equivalents will always produce the same parse result -- hence the term. When the Marpa documentation refers to duplicate parses, it will mean that the two are semantic equivalents, unless otherwise stated.</p> <h3>Default parse order</h3>
<p>In this document, the term <b>arbitrary parse order</b> is used to mean an arbitrary choice among the strict total orders of the equivalence classes that contain the semantically equivalent parse trees. This set of equivalence classes is finite.</p>
<p>Traversal of the parse trees in arbitrary parse order will be always be well-behaved in the sense that no two parse trees will be semantic duplicates, and no unique (semantic non-duplicate) parse tree will be omitted in it, No other property of arbitrary parse order is guaranteed. For example, the order may change each time the parse series is traversed.</p>
<p>By calling the recognizer's &quot;value&quot; method repeatedly, Marpa can produce all the parse results in the current parse series. The default is for the parse results to be returned in an <b>arbitrary parse order</b>. This corresponds to the &quot;&quot;none&quot;&quot; value of the recognizer's &quot;ranking_method&quot; named argument.</p> <h3>Ranking methods</h3>
<p>Marpa recognizer objects have a &quot;ranking_method&quot; named argument, whose value can be the name of a ranking method, or &quot;&quot;none&quot;&quot;, indicating that the default ranking method is to be used.</p> <h3>The &quot;rule&quot; ranking method</h3>
<p>The rule method ranks alternative parses according to their rules. Every rule has a <b>rule rank</b>. A rule's rank can be specified using the the &quot;rank&quot; named argument for that rule. Rule ranks must be integers. If no rule rank is specified, the rule rank is 0.</p> <h3>The &quot;high_rule_only&quot; ranking method</h3>
<p>The &quot;high_rule_only&quot; ranking method is similar to the &quot;rule&quot; ranking method, except that, at every choice point, it discards all of the choices which have a rank lower than that of the highest ranked alternative.</p>
<p>Since the &quot;high_rule_only&quot; ranking method eliminates some parse trees, it can reduce or eliminate the ambiguity of a parse, but it does not necessarily do either. This is because, at each choice point among the parse trees, it is possible that several of the choices, or all of them, will have the same rank as the highest ranked alternative.</p> <h3>Rule ranking</h3>
<p>A parse series is kept in a structure called a <b>parse bocage</b>. The parse bocage is a tree-like structure, whose root node is the common root of all the parse trees of the parse series. In an unambiguous parse, there will be only one parse tree, and the parse bocage will be equivalent to that parse tree. In an ambiguous parse, there will be <b>choice points</b> in the parse bocage. At the choice points, there will be two or more <b>alternatives</b> -- choices which result in different parse trees.</p>
<p>When ranking, the logic traverses the parse bocage, looking for choice points. From the point of view of the individual parse trees, this traversal will be top-down and left-to-right. At the choice points, the alternatives are ranked (in the &quot;rule&quot; ranking method) or selected (in the &quot;high_rule_only&quot; ranking method), by comparing them as follows:</p>
<ul> <li><b>Different ranks</b>: If the two alternatives have different rule ranks, they must also have different rules. The alternative with the higher rule rank will rank high.</li> <li><b>Same Rule</b>: If the two alternatives have the same rule, they rank as described under &quot;Null variant ranking&quot;.</li> <li><b>Same rank, different rules</b>: Two different rules can have the same rank. If the two alternatives are for different rules, but the two rules have the same rank, the relative order of the two alternatives is arbitrary.</li>
</ul> <h3>Null variant ranking</h3>
<p>Some rules have a RHS which contains <b>proper nullables</b>: symbols which may be nulled, but which are not nulling symbols. (Nulling symbols are symbols which are <b>always</b> nulled.)</p>
<p>When a rule contains proper nullables, each application of that rule to a section of input creates a <b>nulling variant</b> -- that rule with a specific pattern of null and non-null symbols. In many cases, this creates an ambiguity -- different nulling variants could apply to the same substring of input. In ambiguous parsings of this kind, some applications may want to rank nulling variants that start with non-null symbols higher. Other applications may want to do the opposite -- to rank nulling variants that start with null symbols higher.</p>
<p>The &quot;null_ranking&quot; named argument for rules specifies which nulling variants are ranked high or low. Ranking of nulling variants is done left-to-right, with the null preference as indicated by the &quot;null_ranking&quot; named argument. Specifically, if the &quot;null_ranking&quot; is &quot;&quot;low&quot;&quot;, then the closer a nulling variant places its <b>visible</b> (non-null) symbols to the start of the rule, the higher it ranks. &quot;low&quot; null ranking is the default. If the &quot;null_ranking&quot; is &quot;&quot;high&quot;&quot;, then the closer a nulling variant places its <b>null</b> symbols to the start of the rule, the higher it ranks.</p> <h3>A general approach to sorting parses</h3>
<p>The most general way to sort Marpa parses is for the application to take control. The application can set up the Marpa semantic actions so that the parse result of every parse tree is a &quot;&lt;rank, true_value&gt;&quot; duple. The duples can then be sorted by &quot;rank&quot;. Once the resuls are sorted, the &quot;rank&quot; element of the duple can be discarded. (Those familiar with the Schwartzian transform may note a resemblance. In Perl, duples can be implemented as references to arrays of 2 elements.)</p>
<p>The user needs to be careful. In theory, ambiguity can cause an exponential explosion in the number of results. In practice, ambiguity tends to get out of hand very easily. Producing and sorting all the parses can take a very long time.</p> <h2>Copyright and License</h2>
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
