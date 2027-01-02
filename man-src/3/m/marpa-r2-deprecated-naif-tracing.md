---
title: "Marpa::R2::Deprecated::NAIF::Tracing(3)"
name: "marpa-r2-deprecated-naif-tracing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-deprecated-naif-tracing/"
description: "Marpa::R2::Deprecated::NAIF::Tracing – Tracing a NAIF grammar"
---

<p>Marpa::R2::Deprecated::NAIF::Tracing – Tracing a NAIF grammar</p> <h2>THE NAIF INTERFACE IS DEPRECATED</h2>
<p>This document describes the NAIF interface, which is deprecated. PLEASE DO NOT USE IT FOR NEW DEVELOPMENT.</p> <h2>Description</h2>
<p>This document is an overview of the techniques for tracing and debugging Marpa parses and grammars. using its named argument interface (NAIF). If you are a beginner, or are not sure which interface you are interested in, or do not know what the NAIF interfaces is, you probably are looking for the document on tracing and debugging for the SLIF interface.</p> <h2>Basic techniques</h2> <h3>Check the input location where parsing failed</h3>
<p>If parsing failed in the recognizer, look at the input location where it happened. Compare the input against the grammar. This step is fairly obvious, but I include it because even experts (actually, especially experts) will sometimes overlook the obvious in a rush to use more advanced techniques.</p> <h3>Turn on warnings</h3>
<p>Make sure that Marpa's &quot;warnings&quot; named arguments for both the grammar and the recognizer are turned on. Warnings are on by default.</p> <h3>Trace terminals</h3>
<p>Turn on the &quot;trace_terminals&quot; recognizer named argument. This tells you which tokens the recognizer is looking for and which ones it thinks it found. If the problem is in lexing, &quot;trace_terminals&quot; tells you the whole story.</p>
<p>Even if the problem is not in the lexing, tracing terminals can tell you a lot. Marpa uses prediction-driven lexing. At any given parse location, Marpa is only looking for those tokens that it thinks could result in a successful parse. Examining the list of tokens that the recognizer is looking for can tell you a lot about what the recognizer thinks it has seen so far.</p> <h3>Trace progress</h3>
<p>Tracing the recognizer's progress with &quot;show_progress&quot; is most powerful tool available in the basic toolkit. &quot;show_progress&quot; should provide all the information necessary to debug an application's grammar. A separate document explains how to interpret the progress reports. That document includes an example of the use of &quot;show_progress&quot; to debug an error in a grammar.</p> <h3>Double check rules and symbols</h3>
<p>It sometimes helps to look carefully at the output of &quot;show_rules&quot; and &quot;show_symbols&quot;. Check if anything there is not what you expected.</p> <h3>Other traces</h3>
<p>&quot;trace_actions&quot; will show you how action names resolve to actions. Setting the &quot;trace_values&quot; evaluator named argument to a trace level of 1 traces the values of the parse tree nodes as they are pushed on, and popped off, the evaluation stack.</p> <h3>Basic checklist</h3>
<p>A full investigation of a parse includes the following:</p>
<ul> <li>Make sure the &quot;warnings&quot; option is turned on. It is on by default.</li> <li>Turn on the &quot;trace_terminals&quot; recognizer named argument.</li> <li>Run &quot;show_symbols&quot; on the precomputed grammar.</li> <li>Run &quot;show_rules&quot; on the precomputed grammar.</li> <li>Run &quot;show_progress&quot; on the recognizer.</li> <li>Turn on the &quot;trace_actions&quot; evaluator named argument.</li> <li>Set the &quot;trace_values&quot; evaluator named argument to level 1.</li>
</ul>
<p>When considering how much tracing to turn on, remember that if the input text to the grammar is large, the outputs from &quot;trace_terminals&quot;, &quot;show_progress&quot;, and &quot;trace_values&quot; will be very lengthy. You want to work with short inputs if at all possible.</p> <h2>Copyright and License</h2>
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
