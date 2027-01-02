---
title: "Marpa::R2::Deprecated::NAIF::Semantics::Infinite(3)"
name: "marpa-r2-deprecated-naif-semantics-infinite"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-deprecated-naif-semantics-infinite/"
description: "Marpa::R2::Deprecated::NAIF::Semantics::Infinite – How the NAIF deals with infinite ambiguity"
---

<p>Marpa::R2::Deprecated::NAIF::Semantics::Infinite – How the NAIF deals with infinite ambiguity</p> <h2>THE NAIF INTERFACE IS DEPRECATED</h2>
<p>This document describes the NAIF interface, which is deprecated. PLEASE DO NOT USE IT FOR NEW DEVELOPMENT.</p> <h2>Infinitely ambiguous grammars</h2>
<p>This document deals with Marpa's low-level NAIF interface. If you are new to Marpa, or are not sure which interface you are interested in, or do not know what the Named Argment InterFace (NAIF) is, you probably want to look instead at the document on semantics for the SLIF interface.</p>
<p>Marpa will parse using an infinitely ambiguous grammar. (In the technical literature, an infinite ambiguity is more usually called a <b>cycle</b> or a <b>loop</b>.)</p>
<p>An example of an infinitely ambiguous grammar is the following:</p>

<pre>    S ::= A
    A ::= B
    B ::= A
    B :: 'x'
</pre>
<p>Given the input 'x', this grammar will produce these parses</p>

<pre>    S -&gt; A -&gt; B -&gt; x
    S -&gt; A -&gt; B -&gt; A -&gt; B -&gt; x
    S -&gt; A -&gt; B -&gt; A -&gt; B -&gt; A -&gt; B -&gt; x
    .
    .
    .
</pre>
<p>Because of the two rules &quot;A ::= B&quot; and &quot;B ::= A&quot;, this list of parses could go on forever. The two rules &quot;A ::= B&quot; and &quot;B ::= A&quot; form what is called a <b>cycle</b>.</p>
<p>Typically, if a user has written an grammar with an infinite cycle, it was a mistake and he wants to rewrite it before proceeding. By default, an infinitely ambiguous grammar is a fatal error. This is the behavior most users will want.</p>
<p>To produce parse results from an infinitely ambiguous grammar, the user must set the grammar's &quot;infinite_action&quot; named argument to a value other than &quot;&quot;fatal&quot;&quot;. The other choices are &quot;&quot;warn&quot;&quot; and &quot;&quot;quiet&quot;&quot;.</p> <h2>Cycle-free parse results</h2>
<p>Obviously, Marpa cannot list all of an infinite number of parse results. When Marpa iterates through the parse results returned by a grammar with cycles, it produces only those which are cycle-free. For examples, in the above list of derivations, Marpa would return only the parse result corresponding to this derivation:</p>

<pre>    S -&gt; A -&gt; B -&gt; x
</pre>
<p>More specifically, Marpa guarantees to eliminate all parse results that contain nulling-sensitive cycles. Intuitively, a nulling-sensitive cycle is a case where the same rule, with the same pattern of nulled and non-nulled symbols, is applied at the same locations.</p>
<p>More carefully, a &quot;nulling-sensitive cycle&quot; is defined as a derivation which contains the same nulling-sensitive rule instance twice. A &quot;rule instance&quot; is an application of a rule, with the same start location, and the same end location. A &quot;nulling-sensitive rule instance&quot; is a rule instance in a specific nulling variant. &quot;Nulling-indifferent rule instance&quot; is another term for &quot;rule instance.&quot;</p>
<p>&quot;Nulling variants&quot; apply to rules with properly nullable symbols. When these rules are applied in a parse, the properly nullable symbols will sometimes be nulled, and sometimes not. Each pattern of nulled and non-nulled symbols is a nulling variant. Note that Marpa does not implement empty rules directly, so that there will never be a nulling variant which creates an empty rule.</p>
<p>While the author expects Marpa to continue to eliminate cycles as defined by &quot;rule instance&quot;, applications should be prepared for Marpa's elimination of parse results with cycles to change in its treatment of null variants. In particular, it is possible that Marpa may switch to a system that treats parses as cycle-free if and only if they contain no cycles as defined by nulling-indifferent rule instance.</p> <h2>Copyright and License</h2>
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
