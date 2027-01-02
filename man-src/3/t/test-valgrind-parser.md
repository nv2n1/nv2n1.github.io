---
title: "Test::Valgrind::Parser(3)"
name: "test-valgrind-parser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-parser/"
description: "Test::Valgrind::Parser – Base class for Test::Valgrind parsers."
---

<p>Test::Valgrind::Parser – Base class for Test::Valgrind parsers.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This class is the base for Test::Valgrind parsers.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre>    my $tvp = Test::Valgrind::Parser-&gt;new;
</pre>
<p>The parser constructor, called without arguments.</p>
<p>Defaults to &quot;new&quot; in Test::Valgrind::Component.</p> <h3>&quot;start&quot;</h3>
<pre>    $tvp-&gt;start($session);
</pre>
<p>Called when the $session starts.</p>
<p>Defaults to set &quot;started&quot; in Test::Valgrind::Component.</p> <h3>&quot;args&quot;</h3>
<pre>    my @args = $tvp-&gt;args($session, $fh);
</pre>
<p>Returns the list of parser-specific arguments that are to be passed to the &quot;valgrind&quot; process spawned by the session $session and whose output will be captured by the filehandle $fh.</p>
<p>Defaults to the empty list.</p> <h3>&quot;parse&quot;</h3>
<pre>    my $aborted = $tvp-&gt;parse($session, $fh);
</pre>
<p>Parses the output of the &quot;valgrind&quot; process attached to the session $session received through the filehandle $fh. Returns true when the output indicates that &quot;valgrind&quot; has aborted.</p>
<p>This method must be implemented when subclassing.</p> <h3>&quot;finish&quot;</h3>
<pre>    $tvp-&gt;finish($session);
</pre>
<p>Called when the $session finishes.</p>
<p>Defaults to clear &quot;started&quot; in Test::Valgrind::Component.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Component, Test::Valgrind::Session.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Parser
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
