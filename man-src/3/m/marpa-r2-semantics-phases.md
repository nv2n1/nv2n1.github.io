---
title: "Marpa::R2::Semantics::Phases(3)"
name: "marpa-r2-semantics-phases"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-semantics-phases/"
description: "Marpa::R2::Semantics::Phases – SLIF recognizer phases"
---

<p>Marpa::R2::Semantics::Phases – SLIF recognizer phases</p> <h2>About this document</h2>
<p>This document describes in detail the sequence of events in the SLIF recognizer. It serves two purposes.</p>
<ul> <li>It describes the sequence of events in the SLIF recognizer in fuller detail than the other documents do.</li> <li>It describes the use of more than one parse series.</li>
</ul>
<p>Full detail of the sequence of events inside the SLIF recognizer is not usually necessary. Applications usually find that things &quot;just work&quot;. But some application <b>do</b> depend on the details. These include</p>
<ul> <li>applications which make unusual use of side effects in the semantics; and</li> <li>applications which alter their symbol tables at runtime.</li>
</ul>
<p>The semantics has two different modes, one of which is deprecated. If the SLIF recognizer is created from a grammar which uses the SLIF grammar's &quot;action_object&quot; setting, the SLIF's semantics will be in &quot;legacy&quot; mode. Otherwise, the SLIF's semantics will be in &quot;standard&quot; mode.</p>
<p>Legacy mode is deprecated and should not be used in new applications. It is documented in its own section. Unless otherwise specified, the other sections of this document assume that &quot;standard&quot; mode is in use.</p> <h2>Parse trees and parse series</h2>
<p>Because Marpa allows ambiguous parsing, each parse can produce a a series of zero or more parse trees, -- a <b>parse series</b>. Each parse tree has its own parse result. Because the parse may fail, there may be zero parse trees in a parse series. Because a parse may be ambiguous, there may be more than one parse tree in a parse series.</p>
<p>The SLIF allows the recognizer to be run several times on the same virtual input stream. Each of these runs is a separate <b>parse series</b>. Most applications use only one parse series.</p>
<p>The call to the SLIF recognizer's read() method is the start of the first parse series. The first parse series continues until there is a call to the series_restart() method or until the recognizer is destroyed. Each call of the series_restart() method starts a new parse series.</p>
<p>Few applications need to use more than a single parse series. But they are useful in some specialized applications. Starting a new parse series allows the applications to change some settings and to extend the input. Specifically,</p>
<ul> <li>Once input is read into a SLIF recognizer's virtual input stream, it is there for the life of the recognizer. It cannot be &quot;unread&quot;. But during the Reading Phase of a new parse series, a recognizer can extend the virtual input stream, using the recognizer's resume() method.</li> <li>Within a parse series, the semantics package cannot change. But you can specify a new semantics package after starting a new parse series.</li> <li>Certain other SLIF recognizer settings can be changed after starting a new parse series. These include the SLIF recognizer's &quot;end&quot; setting. For details, see &quot;Recognizer settings&quot; in Marpa::R2::Scanless::R.</li>
</ul> <h2>SLIF recognizer phases</h2>
<p>A SLIF recognizer is always in one of three phases:</p>
<ul> <li>The Initial Phase;</li> <li>a Reading Phase; or</li> <li>an Evaluation Phase.</li>
</ul>
<p>In these documents, phase and subphase names are capitalized for clarity.</p>
<p>Reading and Evaluation Phases are always part of a parse series. The Initial Phase is never part of any parse series.</p> <h2>The Initial Phase</h2>
<p>The <b>Initial Phase</b> of a SLIF recognizer begins when the recognizer is created with the a call of the new() method. It ends when the read() method is called. It will also end, of course, if the recognizer is destroyed, but most applications will want to continue into the next phases.</p>
<p>There is always exactly one Initial Phase for every recognizer. The Initial Phase is not part of any parse series. Very little can happen in the Initial Phase, but it is possible to change some recognizer settings using the set() method.</p> <h2>The Reading Phase</h2>
<p>The Reading Phase starts when a parse series starts, that is, with either a call to the read() method or a call to the series_restart() method. The Reading Phase ends when the first of the following occurs:</p>
<ul> <li>The recognizer is destroyed.</li> <li>A new parse series is begun by calling the series_restart() method. This and the previous case are unusual. Applications almost always want to continue the parse series into the Evaluation Phase.</li> <li>The value() method is called for this SLIF recognizer. This is the most common case.</li>
</ul>
<p>The read() method can be called only once for a SLIF recognizer. But, while a Reading Phase continues, the resume() method may be called multiple times to continue reading input. The resume() method should only be called except during the Reading Phase of a parse series.</p>
<p>A Reading Phase is always part of a parse series. There is always exactly one Reading Phase for every parse series.</p> <h2>The Evaluation Phase</h2>
<p>The Evaluation Phase begins with a recognizer's first call to the SLIF's value() method. It ends when the recognizer is destroyed, or when the SLIF's series_restart() method is called for that recognizer. If a parse series ends before the value() method is called, there is no Evaluation Phase.</p>
<p>The value() method may be called more than once during the Evaluation Phase. The second and later calls of the value() method will return the result of the next parse tree, if there is one. When there are no more parse trees, the value() method will return a Perl &quot;undef&quot;.</p>
<p>If you call the resume() method during an Evaluation Phase, the behavior of Marpa::R2 is not defined. You should not do this.</p>
<p>When it occurs, an Evaluation Phase is always part of a parse series. But the Evaluation Phase is optional -- a parse series may end without entering into an Evalution Phase.</p>
<p>The Evaluation Phase has two subphases:</p>
<ul> <li>The Parse Tree Setup Subphase.</li> <li>The Parse Tree Traveral Subphase.</li>
</ul>
<p><b>Node Evaluation Time</b> is the Tree Traversal Subphase, as seen from the point of view of each rule node. It is not a separate phase.</p> <h2>Parse Tree Setup Subphase</h2>
<p>The Parse Tree Setup Subphase occurs during during the first call to the value() method of every series. In the Parse Tree Setup Subphase, the following happens:</p>
<ul> <li>The per-parse argument is created. If a per-parse constructor was found, it is run at this point, and the per-parse argument is its return value.</li> <li>All action names are resolved to actions -- Perl scalars or rule evaluation closures. The rule evaluation closures are not called in the Parse Tree Setup Subphase. They will be called later, in the Parse Tree Traversal Subphase.</li>
</ul>
<p>Exactly one Parse Tree Setup Subphase occurs for each parse tree.</p> <h2>Parse Tree Traversal Subphase</h2>
<p>During the Parse Tree Traversal Subphase, the rule evaluation closures are called.</p> <h2>Legacy mode</h2>
<p>If the SLIF recognizer is created from a grammar which uses the &quot;action_object&quot; SLIF grammar setting, the SLIF recognizer will be in &quot;legacy&quot; mode. Legacy mode is deprecated. It is documented here only for the support of legacy applications.</p>
<p>In legacy mode, there is an additional evaluation subphase, the Parse Series Setup Subphase, and tasks performed in standard mode by the Parse Tree Setup Subphase are split between the two subphases.</p>
<p>The Parse Series Setup Subphase occurs just before the Parse Tree Setup Subphase, in the first &quot;value&quot; method call of <b>the first</b> parse series. It is important to emphasize that the Parse Series Setup Subphase occurs <b>only in the first parse series</b>.</p>
<p>In legacy mode, the only task performed by the Parse Tree Setup Phase is creation of the per-parse argument. Action resolution is performed in the the Parse Series Setup Phase.</p>
<p>One practical implication of this is that, in legacy mode, the semantics package cannot be changed by starting a new parse series. Both are decided once and for all in the Parse Series Setup Subphase, and the Parse Series Setup Subphase occurs only once during the life cycle of a SLIF recognizer.</p>
<p>The precise timing of semantics operations is affected by the changes described above. These changed timings, in turn, may affect applications that rely on side effects of the semantics.</p> <h2>Copyright and License</h2>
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
