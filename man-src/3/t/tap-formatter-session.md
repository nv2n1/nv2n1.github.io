---
title: "TAP::Formatter::Session(3)"
name: "tap-formatter-session"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-formatter-session/"
description: "TAP::Formatter::Session – Abstract base class for harness output delegate"
---

<p>TAP::Formatter::Session – Abstract base class for harness output delegate</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre> my %args = (
    formatter =&gt; $self,
 )
 my $harness = TAP::Formatter::Console::Session-&gt;new( \%args );
</pre>
<p>The constructor returns a new &quot;TAP::Formatter::Console::Session&quot; object.</p>
<ul> <li>&quot;formatter&quot;</li> <li>&quot;parser&quot;</li> <li>&quot;name&quot;</li> <li>&quot;show_count&quot;</li>
</ul>
<p><i>&quot;header&quot;</i><i></i></p>
<p>Output test preamble</p>
<p><i>&quot;result&quot;</i><i></i></p>
<p>Called by the harness for each line of TAP it receives.</p>
<p><i>&quot;close_test&quot;</i><i></i></p>
<p>Called to close a test session.</p>
<p><i>&quot;clear_for_close&quot;</i><i></i></p>
<p>Called by &quot;close_test&quot; to clear the line showing test progress, or the parallel test ruler, prior to printing the final test result.</p>
<p><i>&quot;time_report&quot;</i><i></i></p>
<p>Return a formatted string about the elapsed (wall-clock) time and about the consumed CPU time.</p>
