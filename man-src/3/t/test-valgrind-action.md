---
title: "Test::Valgrind::Action(3)"
name: "test-valgrind-action"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-action/"
description: "Test::Valgrind::Action – Base class for Test::Valgrind actions."
---

<p>Test::Valgrind::Action – Base class for Test::Valgrind actions.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This class is the base for Test::Valgrind actions.</p>
<p>Actions are called each time a tool encounter an error and decide what to do with it (for example passing or failing tests).</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre>    my $tva = Test::Valgrind::Action-&gt;new(action =&gt; $action);
</pre>
<p>Creates a new action object of type $action by requiring and redispatching the method call to the module named $action if it contains '::' or to &quot;Test::Valgrind::Action::$action&quot; otherwise. The class represented by $action must inherit this class.</p> <h3>&quot;do_suppressions&quot;</h3>
<p>Indicates if the action wants &quot;valgrind&quot; to run in suppression-generating mode or in analysis mode.</p> <h3>&quot;start&quot;</h3>
<pre>    $tva-&gt;start($session);
</pre>
<p>Called when the $session starts.</p>
<p>Defaults to set &quot;started&quot; in Test::Valgrind::Component.</p> <h3>&quot;report&quot;</h3>
<pre>    $tva-&gt;report($session, $report);
</pre>
<p>Invoked each time the &quot;valgrind&quot; process attached to the $session spots an error. $report is a Test::Valgrind::Report object describing the error.</p>
<p>Defaults to check &quot;started&quot; in Test::Valgrind::Component.</p> <h3>&quot;abort&quot;</h3>
<pre>    $tva-&gt;abort($session, $msg);
</pre>
<p>Triggered when the $session has to interrupt the action.</p>
<p>Defaults to croak.</p> <h3>&quot;finish&quot;</h3>
<pre>    $tva-&gt;finish($session);
</pre>
<p>Called when the $session finishes.</p>
<p>Defaults to clear &quot;started&quot; in Test::Valgrind::Component.</p> <h3>&quot;status&quot;</h3>
<pre>    $tva-&gt;status($session);
</pre>
<p>Returns the status code corresponding to the last run of the action.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Component, Test::Valgrind::Session.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Action
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
