---
title: "Test::Valgrind::Version(3)"
name: "test-valgrind-version"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-version/"
description: "Test::Valgrind::Version – Object class for valgrind versions."
---

<p>Test::Valgrind::Version – Object class for valgrind versions.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This class is used to parse, store and compare &quot;valgrind&quot; versions.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre>    my $vg_version = Test::Valgrind::Version-&gt;new(
     command_output =&gt; qx{valgrind --version},
    );
    my $vg_version = Test::Valgrind::Version-&gt;new(
     string =&gt; '1.2.3',
    );
</pre>
<p>Creates a new Test::Valgrind::Version object representing a &quot;valgrind&quot; version from one of these two sources :</p>
<ul> <li>if the &quot;command_output&quot; option is specified, then &quot;new&quot; will try to parse it as the output of &quot;valgrind --version&quot;.</li> <li>otherwise the &quot;string&quot; option must be passed, and its value will be parsed as a 'dotted-integer' version number.</li>
</ul>
<p>An exception is raised if the version number cannot be inferred from the supplied data.</p> <h2>OVERLOADING</h2>
<p>This class overloads numeric comparison operators (&quot;&lt;=&gt;&quot;, &quot;&lt;&quot;, &quot;&lt;=&quot;, &quot; == &quot;, &quot;=&gt;&quot; and &quot;&gt;&quot;), as well as stringification.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Component
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
