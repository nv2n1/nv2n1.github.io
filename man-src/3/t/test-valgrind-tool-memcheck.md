---
title: "Test::Valgrind::Tool::memcheck(3)"
name: "test-valgrind-tool-memcheck"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-tool-memcheck/"
description: "Test::Valgrind::Tool::memcheck – Run an analysis through the memcheck tool."
---

<p>Test::Valgrind::Tool::memcheck – Run an analysis through the memcheck tool.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This class contains the information required by the session for running the &quot;memcheck&quot; tool.</p> <h2>METHODS</h2>
<p>This class inherits Test::Valgrind::Tool.</p> <h3>&quot;requires_version&quot;</h3>
<pre>    my $required_version = $tvt-&gt;requires_version;
</pre>
<p>This tool requires &quot;valgrind&quot; 3.1.0.</p> <h3>&quot;new&quot;</h3>
<pre>    my $tvtm = Test::Valgrind::Tool::memcheck-&gt;new(
     callers =&gt; $callers,
     %extra_args,
    );
</pre>
<p>Your usual constructor.</p>
<p>$callers specifies the number of stack frames to inspect for errors : the bigger you set it, the more granular the analysis is.</p>
<p>Other arguments are passed straight to &quot;Test::Valgrind::Tool-&gt;new&quot;.</p> <h3>&quot;callers&quot;</h3>
<pre>    my $callers = $tvtm-&gt;callers;
</pre>
<p>Read-only accessor for the &quot;callers&quot; option.</p> <h3>&quot;parser_class&quot;</h3>
<pre>    my $parser_class = $tvtm-&gt;parser_class($session);
</pre>
<p>This tool uses a Test::Valgrind::Parser::XML::Twig parser in analysis mode, and a Test::Valgrind::Parser::Suppressions::Text parser in suppressions mode.</p> <h3>&quot;report_class&quot;</h3>
<pre>    my $report_class = $tvtm-&gt;report_class($session);
</pre>
<p>This tool emits &quot;Test::Valgrind::Tool::memcheck::Report&quot; object reports in analysis mode, and &quot;Test::Valgrind::Report::Suppressions&quot; object reports in suppressions mode.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Tool.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Tool::memcheck
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
