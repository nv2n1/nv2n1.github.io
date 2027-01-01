---
title: "Log::Log4perl::Util::Semaphore(3)"
name: "log-log4perl-util-semaphore"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-util-semaphore/"
description: "Log::Log4perl::Util::Semaphore – Easy to use semaphores"
---

<p>Log::Log4perl::Util::Semaphore – Easy to use semaphores</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl::Util::Semaphore;
    my $sem = Log::Log4perl::Util::Semaphore-&gt;new( key =&gt; "abc" );
    $sem-&gt;semlock();
      # ... critical section 
    $sem-&gt;semunlock();
    $sem-&gt;semset( uid  =&gt; (getpwnam("hugo"))[2], 
                  gid  =&gt; 102,
                  mode =&gt; 0644
                );</code></pre><h2>DESCRIPTION</h2>
<p>Log::Log4perl::Util::Semaphore provides the synchronisation mechanism for the Synchronized.pm appender in Log4perl, but can be used independently of Log4perl.</p>
<p>As a convenience, the &quot;uid&quot; field accepts user names as well, which it translates into the corresponding uid by running &quot;getpwnam&quot;.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
