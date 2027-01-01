---
title: "Log::Log4perl::Filter::StringMatch(3)"
name: "log-log4perl-filter-stringmatch"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-filter-stringmatch/"
description: "Log::Log4perl::Filter::StringMatch – Filter on log message string"
---

<p>Log::Log4perl::Filter::StringMatch – Filter on log message string</p> <h2>SYNOPSIS</h2>
<pre><code>    log4perl.filter.Match1               = Log::Log4perl::Filter::StringMatch
    log4perl.filter.Match1.StringToMatch = blah blah
    log4perl.filter.Match1.AcceptOnMatch = true</code></pre><h2>DESCRIPTION</h2>
<p>This Log4perl custom filter checks if the currently submitted message matches a predefined regular expression, as set in the &quot;StringToMatch&quot; parameter. It uses common Perl 5 regexes.</p>
<p>The additional parameter &quot;AcceptOnMatch&quot; defines if the filter is supposed to pass or block the message on a match (&quot;true&quot; or &quot;false&quot;).</p> <h2>SEE ALSO</h2>
<p>Log::Log4perl::Filter, Log::Log4perl::Filter::Boolean, Log::Log4perl::Filter::LevelMatch, Log::Log4perl::Filter::LevelRange, Log::Log4perl::Filter::MDC</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
