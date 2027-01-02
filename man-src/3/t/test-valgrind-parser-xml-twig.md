---
title: "Test::Valgrind::Parser::XML::Twig(3)"
name: "test-valgrind-parser-xml-twig"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-parser-xml-twig/"
description: "Test::Valgrind::Parser::XML::Twig – Parse valgrind XML output with XML::Twig."
---

<p>Test::Valgrind::Parser::XML::Twig – Parse valgrind XML output with XML::Twig.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This subclass of XML::Twig and Test::Valgrind::Parser::XML encapsulates an XML::Twig parser inside the Test::Valgrind::Parser framework. It is able to parse the XML output from &quot;valgrind&quot; up to protocol version 4 and to generate the appropriate reports accordingly.</p> <h2>METHODS</h2> <h3>&quot;protocol_version&quot;</h3>
<p>The version of the protocol that the current stream is conforming to. It is reset before and after the parsing phase, so it's effectively only available from inside &quot;parse&quot;.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Parser, Test::Valgrind::Parser::XML.</p>
<p>XML::Twig.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Parser::XML::Twig
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
