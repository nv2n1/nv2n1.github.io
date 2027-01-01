---
title: "Log::Log4perl::Layout::PatternLayout::Multiline(3)"
name: "log-log4perl-layout-patternlayout-multiline"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-layout-patternlayout-multiline/"
description: "Log::Log4perl::Layout::PatternLayout::Multiline – Multiline Pattern Layout"
---

<p>Log::Log4perl::Layout::PatternLayout::Multiline – Multiline Pattern Layout</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl::Layout::PatternLayout::Multiline;
    my $layout = Log::Log4perl::Layout::PatternLayout::Multiline-&gt;new(
        "%d (%F:%L)&gt; %m");</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Log::Log4perl::Layout::PatternLayout::Multiline&quot; is a subclass of Log4perl's PatternLayout and is helpful if you send multiline messages to your appenders which appear as</p>

<pre>    2007/04/04 23:59:01 This is
    a message with
    multiple lines
</pre>
<p>and you want them to appear as</p>

<pre>    2007/04/04 23:59:01 This is
    2007/04/04 23:59:01 a message with
    2007/04/04 23:59:01 multiple lines
</pre>
<p>instead. This layout class simply splits up the incoming message into several chunks split by line breaks and renders them with PatternLayout just as if it had arrived in separate chunks in the first place.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
