---
title: "Test::Valgrind::Parser::XML(3)"
name: "test-valgrind-parser-xml"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-parser-xml/"
description: "Test::Valgrind::Parser::XML – Parse valgrind output as an XML stream."
---

<p>Test::Valgrind::Parser::XML – Parse valgrind output as an XML stream.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This is a base class for Test::Valgrind::Parser objects that can parse &quot;valgrind&quot;'s XML output.</p> <h2>METHODS</h2> <h3>&quot;args&quot;</h3>
<pre>    my @args = $tvp-&gt;args($session, $fh);
</pre>
<p>Returns the arguments needed to tell &quot;valgrind&quot; to print in XML to the filehandle $fh.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Parser.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Parser::XML
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
