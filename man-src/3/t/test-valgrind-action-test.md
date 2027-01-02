---
title: "Test::Valgrind::Action::Test(3)"
name: "test-valgrind-action-test"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-action-test/"
description: "Test::Valgrind::Action::Test – Test that an analysis didn't generate any error report."
---

<p>Test::Valgrind::Action::Test – Test that an analysis didn't generate any error report.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This action uses &quot;Test::Builder&quot; to plan and pass or fail tests according to the reports received.</p> <h2>METHODS</h2>
<p>This class inherits Test::Valgrind::Action and Test::Valgrind::Action::Captor.</p> <h3>&quot;new&quot;</h3>
<pre>    my $tvat = Test::Valgrind::Action::Test-&gt;new(
     diag        =&gt; $diag,
     extra_tests =&gt; $extra_tests,
     %extra_args,
    );
</pre>
<p>Your usual constructor.</p>
<p>When $diag is true, the original output of the command and the error reports are intermixed as diagnostics.</p>
<p>$extra_tests specifies how many extraneous tests you want to plan in addition to the default ones.</p>
<p>Other arguments are passed straight to &quot;Test::Valgrind::Action-&gt;new&quot;.</p> <h3>&quot;diag&quot;</h3>
<pre>    my $diag = $tvat-&gt;diag;
</pre>
<p>Read-only accessor for the &quot;diag&quot; option.</p> <h3>&quot;kinds&quot;</h3>
<pre>    my @kinds = $tvat-&gt;kinds;
</pre>
<p>Returns the list of all the monitored report kinds.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Action.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Action::Test
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
