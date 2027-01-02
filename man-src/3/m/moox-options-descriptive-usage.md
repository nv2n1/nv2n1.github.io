---
title: "MooX::Options::Descriptive::Usage(3)"
name: "moox-options-descriptive-usage"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-options-descriptive-usage/"
description: "MooX::Options::Descriptive::Usage – Usage class"
---

<p>MooX::Options::Descriptive::Usage – Usage class</p> <h2>DESCRIPTION</h2>
<p>Usage class to display the error message.</p>
<p>This class use the full size of your terminal</p> <h2>ATTRIBUTES</h2>
<p>Following attributes are present and behave as GLD::Usage describe them.</p> <h3>leader_text</h3>
<p>Text that appear on top of your message</p> <h3>options</h3>
<p>The options spec of your message</p> <h2>METHODS</h2> <h3>sub_commands_text</h3>
<p>Return the list of sub commands if available.</p> <h3>text</h3>
<p>Return a compact help message.</p> <h3>option_help</h3>
<p>Return the help message for your options</p> <h3>option_pod</h3>
<p>Return the usage message in pod format</p> <h3>option_short_usage</h3>
<p>All options message without help</p> <h3>warn</h3>
<p>Warn your options help message</p> <h3>die</h3>
<p>Croak your options help message</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MooX::Options
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooX-Options&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MooX-Options&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MooX-Options&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MooX-Options/&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>celogeek &lt;me@celogeek.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by celogeek &lt;me@celogeek.com&gt;.</p>
<p>This software is copyright (c) 2017 by Jens Rehsack.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
