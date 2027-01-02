---
title: "Test::Valgrind::Command::PerlScript(3)"
name: "test-valgrind-command-perlscript"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-command-perlscript/"
description: "Test::Valgrind::Command::PerlScript – A Test::Valgrind command that invokes a perl script."
---

<p>Test::Valgrind::Command::PerlScript – A Test::Valgrind command that invokes a perl script.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This command is meant to abstract the argument list handling of a &quot;perl&quot; script.</p> <h2>METHODS</h2>
<p>This class inherits Test::Valgrind::Command::Perl.</p> <h3>&quot;new&quot;</h3>
<pre>    my $tvcps = Test::Valgrind::Command::PerlScript-&gt;new(
     file       =&gt; $file,
     taint_mode =&gt; $taint_mode,
     %extra_args,
    );
</pre>
<p>The package constructor, which takes several options :</p>
<ul> <li>$file is the path to the &quot;perl&quot; script you want to run. <p>This option is mandatory.</p> </li> <li>$taint_mode is actually handled by the parent class Test::Valgrind::Command::Perl, but it gets special handling in this subclass : if &quot;undef&quot; is passed (which is the default), the constructor will try to infer its right value from the shebang line of the script.</li>
</ul>
<p>Other arguments are passed straight to &quot;Test::Valgrind::Command::Perl-&gt;new&quot;.</p> <h3>&quot;file&quot;</h3>
<pre>    my $file = $tvcps-&gt;file;
</pre>
<p>Read-only accessor for the &quot;file&quot; option.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Command::Perl.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Command::PerlScript
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
