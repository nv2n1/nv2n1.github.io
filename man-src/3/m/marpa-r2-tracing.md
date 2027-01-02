---
title: "Marpa::R2::Tracing(3)"
name: "marpa-r2-tracing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-tracing/"
description: "Marpa::R2::Tracing – Tracing your grammar"
---

<p>Marpa::R2::Tracing – Tracing your grammar</p> <h2>Description</h2>
<p>This document is an overview of the techniques for tracing and debugging parses and grammars using Marpa's SLIF interface.</p> <h2>Basic techniques</h2> <h3>Check the input location where parsing failed</h3>
<p>If parsing failed in the recognizer, look at the input location where it happened. Compare the input against the grammar. This step is fairly obvious, but I include it because even experts (actually, especially experts) will sometimes overlook the obvious in a rush to use more advanced techniques.</p> <h3>Dump the parse value</h3>
<p>Sometimes, even when there is a parse error, you can still evaluate the parse using the SLIF recognizer's value() method. If you are fortunate enough to have a parse value at the point of failure, it can be an excellent way to determine what the parser thinks it has seen so far. It is more likely that there will be a parse value if you are using incremental development, and the parse values will be especially helpful if your parse values are AST's.</p>
<p>If you are trying to run diagnostics on a failed parse, it is useful to catch the exception using &quot;eval&quot;:</p>

<pre>    my $eval_error = $EVAL_ERROR if not eval { $recce-&gt;read( \$test_input ); 1 };
    $progress_report = $recce-&gt;show_progress( 0, -1 );
</pre> <h3>Trace terminals</h3>
<p>Set the &quot;trace_terminals&quot; recognizer named argument to 1. This tells you which tokens the recognizer is looking for and which ones it thinks it found. If the problem is in lexing, &quot;trace_terminals&quot; tells you the whole story. Even if the problem is not in the lexing, tracing terminals can tell you a lot.</p> <h3>Trace progress</h3>
<p>Tracing the recognizer's progress with &quot;show_progress&quot; is the most powerful tool available in the basic toolkit. &quot;show_progress&quot; should provide all the information necessary to debug an application's grammar. A separate document explains how to interpret the progress reports. That document includes an example of the use of &quot;show_progress&quot; to debug an error in a grammar.</p> <h3>Double check rules and symbols</h3>
<p>It sometimes helps to look carefully at the output of &quot;show_symbols&quot; and &quot;show_rules&quot;. Check if anything there is not what you expected. For thorough checking, it can be helpful to use a verbosity level higher than 1.</p> <h3>Other traces</h3>
<p>Setting the SLIF recognizer's &quot;trace_values&quot; named argument to a trace level of 1 traces the values of the parse tree nodes as they are pushed on, and popped off, the evaluation stack.</p> <h3>Basic checklist</h3>
<p>A full investigation of a parse includes the following:</p>
<ul> <li>Of course, the error message.</li> <li>If the failed parse returns a value, a dump of that value.</li> <li>Set the SLIF recognizer's &quot;trace_terminals&quot; named argument to level 1.</li> <li>Run &quot;show_rules&quot; on the SLIF grammar.</li> <li>Run &quot;show_symbols&quot; on the SLIF grammar.</li> <li>Run show_progress() on the SLIF recognizer.</li>
</ul>
<p>When considering how much tracing to turn on, remember that if the input text to the grammar is large, the outputs from &quot;trace_terminals&quot;, &quot;show_progress&quot;, and &quot;trace_values&quot;, and the dump of the parse value, can be very lengthy. You want to work with short inputs when possible.</p> <h2>Copyright and License</h2>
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
