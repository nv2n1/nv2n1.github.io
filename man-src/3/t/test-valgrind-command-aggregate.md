---
title: "Test::Valgrind::Command::Aggregate(3)"
name: "test-valgrind-command-aggregate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-command-aggregate/"
description: "Test::Valgrind::Command::Aggregate – A Test::Valgrind command that aggregates several other commands."
---

<p>Test::Valgrind::Command::Aggregate – A Test::Valgrind command that aggregates several other commands.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This command groups several commands together, which the session will run under the same action.</p> <h2>METHODS</h2>
<p>This class inherits Test::Valgrind::Command.</p> <h3>&quot;new&quot;</h3>
<pre>    my $tvca = Test::Valgrind::Command::Aggregate-&gt;new(
     commands =&gt; \@commands,
     %extra_args,
    );
</pre> <h3>&quot;commands&quot;</h3>
<pre>    my @commands = $tvca-&gt;commands;
</pre>
<p>Read-only accessor for the &quot;commands&quot; option.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Command.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Command::Aggregate
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
