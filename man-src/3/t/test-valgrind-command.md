---
title: "Test::Valgrind::Command(3)"
name: "test-valgrind-command"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-command/"
description: "Test::Valgrind::Command – Base class for Test::Valgrind commands."
---

<p>Test::Valgrind::Command – Base class for Test::Valgrind commands.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This class is the base for Test::Valgrind commands.</p>
<p>Commands gather information about the target of the analysis. They should also provide a default setup for generating suppressions.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre>    my $tvc = Test::Valgrind::Command-&gt;new(
     command =&gt; $command,
     args    =&gt; \@args,
    );
</pre>
<p>Creates a new command object of type $command by requiring and redispatching the method call to the module named $command if it contains '::' or to &quot;Test::Valgrind::Command::$command&quot; otherwise. The class represented by $command must inherit this class.</p>
<p>The &quot;args&quot; key is used to initialize the &quot;args&quot; accessor.</p> <h3>&quot;new_trainer&quot;</h3>
<p>Creates a new command object suitable for generating suppressions.</p>
<p>Defaults to return &quot;undef&quot;, which skips suppression generation.</p> <h3>&quot;args&quot;</h3>
<pre>    my @args = $tvc-&gt;args($session);
</pre>
<p>Returns the list of command-specific arguments that are to be passed to &quot;valgrind&quot;.</p>
<p>Defaults to return the contents of the &quot;args&quot; option.</p> <h3>&quot;env&quot;</h3>
<pre>    my $env = $tvc-&gt;env($session);
</pre>
<p>This event is called in scalar context before the command is ran, and the returned value goes out of scope when the analysis ends. It's useful for e.g. setting up %ENV for the child process by returning an Env::Sanctify object, hence the name.</p>
<p>Defaults to void.</p> <h3>&quot;suppressions_tag&quot;</h3>
<pre>    my $tag = $tvc-&gt;suppressions_tag($session);
</pre>
<p>Returns a identifier that will be used to pick up the right suppressions for running the command, or &quot;undef&quot; to indicate that no special suppressions are needed.</p>
<p>This method must be implemented when subclassing.</p> <h3>&quot;check_suppressions_file&quot;</h3>
<pre>    my $supp_ok = $tvc-&gt;check_suppressions_file($file);
</pre>
<p>Returns a boolean indicating whether the suppressions contained in $file are compatible with the command.</p>
<p>Defaults to true.</p> <h3>&quot;filter&quot;</h3>
<pre>    my $filtered_report = $tvc-&gt;filter($session, $report);
</pre>
<p>The $session calls this method after receiving a report from the tool and before forwarding it to the action. You can either return a mangled $report (which does not need to be a clone of the original) or &quot;undef&quot; if you want the action to ignore it completely.</p>
<p>Defaults to the identity function.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Session.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Command
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
