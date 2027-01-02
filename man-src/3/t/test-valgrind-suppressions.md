---
title: "Test::Valgrind::Suppressions(3)"
name: "test-valgrind-suppressions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-suppressions/"
description: "Test::Valgrind::Suppressions – Generate suppressions for given tool and command."
---

<p>Test::Valgrind::Suppressions – Generate suppressions for given tool and command.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This module is an helper for generating suppressions.</p> <h2>METHODS</h2> <h3>&quot;generate&quot;</h3>
<pre>    Test::Valgrind::Suppressions-&gt;generate(
     tool    =&gt; $tool,
     command =&gt; $command,
     target  =&gt; $target,
    );
</pre>
<p>Generates suppressions for the command &quot;$command-&gt;new_trainer&quot; and the tool &quot;$tool-&gt;new_trainer&quot;, and writes them in the file specified by $target. The action used behind the scenes is Test::Valgrind::Action::Suppressions.</p>
<p>Returns the status code.</p> <h3>&quot;maybe_generalize&quot;</h3>
<pre>    my $mangled_suppression = Test::Valgrind::Suppressions-&gt;maybe_generalize(
     $session,
     $suppression,
    );
</pre>
<p>Removes all wildcard frames at the end of the suppression. It also replaces sequences of wildcard frames by '...' when &quot;valgrind&quot; 3.4.0 or higher is used. Returns the mangled suppression.</p> <h3>&quot;maybe_z_demangle&quot;</h3>
<pre>    my $demangled_symbol = Test::Valgrind::Suppressions-&gt;maybe_z_demangle(
     $symbol,
    );
</pre>
<p>If $symbol is Z-encoded as described in &quot;valgrind&quot;'s <i>include/pub_tool_redir.h</i>, extract and decode its function name part. Otherwise, $symbol is returned as is.</p>
<p>This routine follows &quot;valgrind&quot;'s <i>coregrind/m_demangle/demangle.c:maybe_Z_demangle</i>.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Command, Test::Valgrind::Tool, Test::Valgrind::Action::Suppressions.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind-suppressions at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Suppressions
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008,2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
