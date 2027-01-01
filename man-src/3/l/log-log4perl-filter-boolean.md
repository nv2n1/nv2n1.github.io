---
title: "Log::Log4perl::Filter::Boolean(3)"
name: "log-log4perl-filter-boolean"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-filter-boolean/"
description: "Log::Log4perl::Filter::Boolean – Special filter to combine the results of others"
---

<p>Log::Log4perl::Filter::Boolean – Special filter to combine the results of others</p> <h2>SYNOPSIS</h2>
<pre><code>    log4perl.logger = WARN, AppWarn, AppError
    log4perl.filter.Match1       = sub { /let this through/ }
    log4perl.filter.Match2       = sub { /and that, too/ }
    log4perl.filter.MyBoolean       = Log::Log4perl::Filter::Boolean
    log4perl.filter.MyBoolean.logic = Match1 || Match2
    log4perl.appender.Screen        = Log::Dispatch::Screen
    log4perl.appender.Screen.Filter = MyBoolean
    log4perl.appender.Screen.layout = Log::Log4perl::Layout::SimpleLayout</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes, it's useful to combine the output of various filters to arrive at a log/no log decision. While Log4j, Log4perl's mother ship, chose to implement this feature as a filter chain, similar to Linux' IP chains, Log4perl tries a different approach.</p>
<p>Typically, filter results will not need to be passed along in chains but combined in a programmatic manner using boolean logic. &quot;Log if this filter says 'yes' and that filter says 'no'&quot; is a fairly common requirement but hard to implement as a chain.</p>
<p>&quot;Log::Log4perl::Filter::Boolean&quot; is a special predefined custom filter for Log4perl which combines the results of other custom filters in arbitrary ways, using boolean expressions:</p>

<pre>    log4perl.logger = WARN, AppWarn, AppError
    log4perl.filter.Match1       = sub { /let this through/ }
    log4perl.filter.Match2       = sub { /and that, too/ }
    log4perl.filter.MyBoolean       = Log::Log4perl::Filter::Boolean
    log4perl.filter.MyBoolean.logic = Match1 || Match2
    log4perl.appender.Screen        = Log::Dispatch::Screen
    log4perl.appender.Screen.Filter = MyBoolean
    log4perl.appender.Screen.layout = Log::Log4perl::Layout::SimpleLayout
</pre>
<p>&quot;Log::Log4perl::Filter::Boolean&quot;'s boolean expressions allow for combining different appenders by name using AND (&amp;&amp; or &amp;), OR (|| or |) and NOT (!) as logical expressions. Parentheses are used for grouping. Precedence follows standard Perl. Here's a bunch of examples:</p>

<pre>    Match1 &amp;&amp; !Match2            # Match1 and not Match2
    !(Match1 || Match2)          # Neither Match1 nor Match2
    (Match1 &amp;&amp; Match2) || Match3 # Both Match1 and Match2 or Match3
</pre> <h2>SEE ALSO</h2>
<p>Log::Log4perl::Filter, Log::Log4perl::Filter::LevelMatch, Log::Log4perl::Filter::LevelRange, Log::Log4perl::Filter::MDC, Log::Log4perl::Filter::StringRange</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
