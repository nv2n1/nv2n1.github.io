---
title: "MooX::Options::Role(3)"
name: "moox-options-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-options-role/"
description: "MooX::Options::Role – role that is apply to your object"
---

<p>MooX::Options::Role – role that is apply to your object</p> <h2>USAGE</h2>
<p>Don't use MooX::Options::Role directly. It is used by MooX::Options to upgrade your module. But it is useless alone.</p> <h2>METHODS</h2>
<p>These methods will be composed into your class</p> <h3>new_with_options</h3>
<p>Same as new but parse ARGV with Getopt::Long::Descriptive</p>
<p>Check full doc MooX::Options for more details.</p> <h3>parse_options</h3>
<p>Parse your options, call Getopt::Long::Descriptive and convert the result for the &quot;new&quot; method.</p>
<p>It is use by &quot;new_with_options&quot;.</p> <h3>options_usage</h3>
<p>Display help message.</p>
<p>Check full doc MooX::Options for more details.</p> <h3>options_help</h3>
<p>Display long usage message</p> <h3>options_short_usage</h3>
<p>Display quick usage message, with only the list of options</p> <h3>options_man</h3>
<p>Display a pod like a manual</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MooX::ConfigFromFile
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooX-ConfigFromFile&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MooX-ConfigFromFile&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MooX-ConfigFromFile&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MooX-ConfigFromFile/&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>celogeek &lt;me@celogeek.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by celogeek &lt;me@celogeek.com&gt;.</p>
<p>This software is copyright (c) 2017 by Jens Rehsack.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
