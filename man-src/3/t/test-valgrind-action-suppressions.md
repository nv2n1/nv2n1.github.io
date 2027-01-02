---
title: "Test::Valgrind::Action::Suppressions(3)"
name: "test-valgrind-action-suppressions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-action-suppressions/"
description: "Test::Valgrind::Action::Suppressions – Generate suppressions for a given tool."
---

<p>Test::Valgrind::Action::Suppressions – Generate suppressions for a given tool.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This action just writes the contents of the suppressions reports received into the suppression file.</p> <h2>METHODS</h2>
<p>This class inherits Test::Valgrind::Action.</p> <h3>&quot;new&quot;</h3>
<pre>    my $tvas = Test::Valgrind::Action::Suppressions-&gt;new(
     name   =&gt; $name,
     target =&gt; $target,
     %extra_args,
    );
</pre>
<p>Your usual constructor.</p>
<p>You need to specify the suppression prefix as the value of &quot;name&quot;, and the target file as &quot;target&quot;.</p>
<p>Other arguments are passed straight to &quot;Test::Valgrind::Action-&gt;new&quot;.</p> <h3>&quot;name&quot;</h3>
<pre>    my $name = $tvas-&gt;name;
</pre>
<p>Read-only accessor for the &quot;name&quot; option.</p> <h3>&quot;target&quot;</h3>
<pre>    my $target = $tvas-&gt;target;
</pre>
<p>Read-only accessor for the &quot;target&quot; option.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Action.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Action::Suppressions
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
