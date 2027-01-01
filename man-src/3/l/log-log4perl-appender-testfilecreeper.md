---
title: "Log::Log4perl::Appender::TestFileCreeper(3)"
name: "log-log4perl-appender-testfilecreeper"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-testfilecreeper/"
description: "Log::Log4perl::Appender::TestFileCreeper – Intentionally slow test appender"
---

<p>Log::Log4perl::Appender::TestFileCreeper – Intentionally slow test appender</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl::Appender::TestFileCreeper;
    my $app = Log::Log4perl::Appender::TestFileCreeper-&gt;new(
      filename  =&gt; 'file.log',
      mode      =&gt; 'append',
    );
    $file-&gt;log(message =&gt; "Log me\n");</code></pre><h2>DESCRIPTION</h2>
<p>This is a test appender, and it is intentionally slow. It writes out one byte at a time to provoke sync errors. Don't use it, unless for testing.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
