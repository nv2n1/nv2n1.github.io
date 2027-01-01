---
title: "Log::Log4perl::Filter::MDC(3)"
name: "log-log4perl-filter-mdc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-filter-mdc/"
description: "Log::Log4perl::Filter::MDC – Filter to match on values of a MDC key"
---

<p>Log::Log4perl::Filter::MDC – Filter to match on values of a MDC key</p> <h2>SYNOPSIS</h2>
<pre><code>    log4perl.filter.Match1               = Log::Log4perl::Filter::MDC
    log4perl.filter.Match1.KeyToMatch    = foo
    log4perl.filter.Match1.RegexToMatch  = bar</code></pre><h2>DESCRIPTION</h2>
<p>This Log4perl filter checks if a predefined MDC key, as set in &quot;KeyToMatch&quot;, of the currently submitted message matches a predefined regex, as set in &quot;RegexToMatch&quot;.</p> <h2>SEE ALSO</h2>
<p>Log::Log4perl::Filter, Log::Log4perl::Filter::Boolean, Log::Log4perl::Filter::LevelMatch, Log::Log4perl::Filter::LevelRange, Log::Log4perl::Filter::MDC, Log::Log4perl::Filter::StringMatch</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
