---
title: "Marpa::R2::Deprecated::NAIF::Semantics::Phases(3)"
name: "marpa-r2-deprecated-naif-semantics-phases"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-deprecated-naif-semantics-phases/"
description: "Marpa::R2::Deprecated::NAIF::Semantics::Phases – Details of NAIF parse evaluation"
---

<p>Marpa::R2::Deprecated::NAIF::Semantics::Phases – Details of NAIF parse evaluation</p> <h2>THE NAIF INTERFACE IS DEPRECATED</h2>
<p>This document describes the NAIF interface, which is deprecated. PLEASE DO NOT USE IT FOR NEW DEVELOPMENT.</p> <h2>Overview of the semantic phases</h2>
<p>This document deals with Marpa's low-level NAIF interface. If you are new to Marpa, or are not sure which interface you are interested in, or do not know what the Named Argment InterFace (NAIF) is, you probably want to look instead at the document on semantics for the SLIF interface.</p>
<p>Most applications will find that the order in which Marpa's NAIF executes its semantics &quot;just works&quot;. This document describes that order in detail. These details can matter in some applications, for example, those which exploit side effects. And some readers may also find this background material to be helpful.</p>
<p>An advanced document, this is written on the assumption that the more low-level NAIF interface is in use. The SLIF uses the same code as the NAIF for evaluation and works in the same way, except that it hides even more of these details from the user.</p> <h2>Parse trees, parse results and parse series</h2>
<p>As a reminder, when the semantics are applied to a parse tree, they produce a value called a <b>parse result</b>. Because Marpa allows ambiguous parsing, each parse can produce a <b>parse series</b> -- a series of zero or more parse trees, each with its own parse result. The first call to the the recognizer's &quot;value&quot; method after the recognizer is created is the start of the first parse series. The first parse series continues until there is a call to the the &quot;reset_evaluation&quot; method or until the recognizer is destroyed. Usually, an application is only interested in a single parse series.</p>
<p>When the &quot;reset_evaluation&quot; method is called for a recognizer, it begins a new parse series. The new parse series continues until there is another call to the the &quot;reset_evaluation&quot; method, or until the recognizer is destroyed.</p> <h2>Summary of the phases</h2>
<p>While processing a parse series, we have:</p>
<ul> <li>A Series Setup Phase, which occurs during the first call of the recognizer's &quot;value&quot; method for that series. It is followed by</li> <li>the processing of zero or more parse trees.</li>
</ul>
<p>While processing a parse tree, we have:</p>
<ul> <li>A Tree Setup Phase, which occurs during the call of the recognizer's &quot;value&quot; method for that parse tree. It is followed by</li> <li>a Tree Traveral Phase.</li>
</ul>
<p><b>Node Evaluation Time</b> is the Tree Traversal Phase, as seen from the point of view of each rule node. It is not a separate phase.</p> <h2>Series Setup Phase</h2>
<p>During the Series Setup Phase all value action names are resolved to value actions -- constants or rule evaluation closures. The rule evaluation closures are never called in the Series Setup Phase. They will be called later, in the Tree Traversal Phase. Also, during the Series Setup Phase, the logic which ranks parse trees is executed.</p> <h2>Tree Setup Phase</h2>
<p>In the Tree Setup Phase, the per-parse-tree variable is created. If a constructor was found for the &quot;action_object&quot;, it is run at this point, and the per-parse-tree variable is its return value. Exactly one Tree Setup Phase occurs for each parse tree.</p> <h2>Tree Traversal Phase</h2>
<p>During the Tree Traversal Phase, the rule evaluation closures are called. Node Evaluation Time is the Tree Traversal Phase, as seen from the point of view of the individual nodes of the parse tree.</p> <h2>Copyright and License</h2>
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
