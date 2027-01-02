---
title: "Test::Valgrind::Command::Perl(3)"
name: "test-valgrind-command-perl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-command-perl/"
description: "Test::Valgrind::Command::Perl – A Test::Valgrind command that invokes perl."
---

<p>Test::Valgrind::Command::Perl – A Test::Valgrind command that invokes perl.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This command is the base for all &quot;perl&quot;-based commands. It handles the suppression generation and sets the main command-line flags.</p> <h2>METHODS</h2>
<p>This class inherits Test::Valgrind::Command.</p> <h3>&quot;new&quot;</h3>
<pre>    my $tvcp = Test::Valgrind::Command::Perl-&gt;new(
     perl       =&gt; $^X,
     inc        =&gt; \@INC,
     taint_mode =&gt; $taint_mode,
     %extra_args,
    );
</pre>
<p>The package constructor, which takes several options :</p>
<ul> <li>The &quot;perl&quot; option specifies which &quot;perl&quot; executable will run the argument list given in &quot;args&quot;. <p>Defaults to $^X.</p> </li> <li>&quot;inc&quot; is a reference to an array of paths that will be passed as &quot;-I&quot; to the invoked command. <p>Defaults to @INC.</p> </li> <li>$taint_mode is a boolean that specifies if the script should be run under taint mode. <p>Defaults to false.</p> </li>
</ul>
<p>Other arguments are passed straight to &quot;Test::Valgrind::Command-&gt;new&quot;.</p> <h3>&quot;perl&quot;</h3>
<pre>    my $perl = $tvcp-&gt;perl;
</pre>
<p>Read-only accessor for the &quot;perl&quot; option.</p> <h3>&quot;inc&quot;</h3>
<pre>    my @inc = $tvcp-&gt;inc;
</pre>
<p>Read-only accessor for the &quot;inc&quot; option.</p> <h3>&quot;taint_mode&quot;</h3>
<pre>    my $taint_mode = $tvcp-&gt;taint_mode;
</pre>
<p>Read-only accessor for the &quot;taint_mode&quot; option.</p> <h3>&quot;env&quot;</h3>
<pre>    my $env = $tvcp-&gt;env($session);
</pre>
<p>Returns an Env::Sanctify object that sets the environment variables &quot;PERL_DESTRUCT_LEVEL&quot; to 3 and &quot;PERL_DL_NONLAZY&quot; to 1 during the run.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Command.</p>
<p>Env::Sanctify.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Command::Perl
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
