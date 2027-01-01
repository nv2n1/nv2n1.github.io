---
title: "Log::Log4perl::Appender::Screen(3)"
name: "log-log4perl-appender-screen"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-screen/"
description: "Log::Log4perl::Appender::Screen – Log to STDOUT/STDERR"
---

<p>Log::Log4perl::Appender::Screen – Log to STDOUT/STDERR</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl::Appender::Screen;
    my $app = Log::Log4perl::Appender::Screen-&gt;new(
      autoflush =&gt; 1,
      stderr    =&gt; 0,
      utf8      =&gt; 1,
    );
    $file-&gt;log(message =&gt; "Log me\n");</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple appender for writing to STDOUT or STDERR.</p>
<p>The constructor &quot;new()&quot; takes an optional parameter &quot;stderr&quot;:</p>
<ul> <li>If set to a false value, it will log all levels to STDOUT (or, more accurately, whichever file handle is selected via &quot;select()&quot;, STDOUT by default).</li> <li>If set to a hash, then any &quot;log4p_level&quot; with a truthy value will dynamically use STDERR, or STDOUT otherwise.</li> <li>Otherwise, if a true value (the default setting is 1), messages will be logged to STDERR.</li>
</ul>

<pre>    # All messages/levels to STDERR
    my $app = Log::Log4perl::Appender::Screen-&gt;new(
        stderr  =&gt; 1,
    );
    # Only ERROR and FATAL to STDERR (case-sensitive)
    my $app = Log::Log4perl::Appender::Screen-&gt;new(
        stderr  =&gt; { ERROR =&gt; 1, FATAL =&gt; 1},
    );
</pre>
<p>Design and implementation of this module has been greatly inspired by Dave Rolsky's &quot;Log::Dispatch&quot; appender framework.</p>
<p>To enable printing wide utf8 characters, set the utf8 option to a true value:</p>

<pre>    my $app = Log::Log4perl::Appender::Screen-&gt;new(
      stderr    =&gt; 1,
      utf8      =&gt; 1,
    );
</pre>
<p>This will issue the necessary binmode command to the selected output channel (stderr/stdout).</p>
<p>To enable autoflush, set the &quot;autoflush&quot; option to a true value:</p>

<pre>    my $app = Log::Log4perl::Appender::Screen-&gt;new(
      autoflush =&gt; 1,
    );
</pre>
<p>This will issue the necessary autoflush command to the selected output channel (stderr/stdout).</p>
<p>This is required in containers, especially when the log volume is low, to not buffer the log messages and cause a significant delay.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
