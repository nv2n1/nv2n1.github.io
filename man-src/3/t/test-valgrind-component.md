---
title: "Test::Valgrind::Component(3)"
name: "test-valgrind-component"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-component/"
description: "Test::Valgrind::Component – Base class for Test::Valgrind components."
---

<p>Test::Valgrind::Component – Base class for Test::Valgrind components.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This class is the base for all others that act as components that can be started and stopped.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre>    my $tvc = Test::Valgrind::Component-&gt;new;
</pre>
<p>Basic constructor.</p> <h3>&quot;started&quot;</h3>
<pre>    $tvc-&gt;started($bool);
</pre>
<p>Specifies whether the component is running (1), stopped (0) or was never started (&quot;undef&quot;).</p> <h3>&quot;start&quot;</h3>
<pre>    $tvc-&gt;start;
</pre>
<p>Marks the component as started, and throws an exception if it was already. Returns its self object.</p> <h3>&quot;finish&quot;</h3>
<pre>    $tvc-&gt;finish;
</pre>
<p>Marks the component as stopped, and throws an exception if it wasn't started. Returns its self object.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Component
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
