---
title: "Log::Log4perl::JavaMap::SyslogAppender(3)"
name: "log-log4perl-javamap-syslogappender"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-javamap-syslogappender/"
description: "Log::Log4perl::JavaMap::SysLogAppender – wraps Log::Dispatch::Syslog"
---

<p>Log::Log4perl::JavaMap::SysLogAppender – wraps Log::Dispatch::Syslog</p> <h2>DESCRIPTION</h2>
<p>This maps log4j's SyslogAppender to Log::Dispatch::Syslog</p>
<p>Possible config properties for log4j SyslogAppender are</p>

<pre>    SyslogHost (Log::Dispatch::Syslog only accepts 'localhost')
    Facility
</pre>
<p>Possible config properties for Log::Dispatch::Syslog are</p>

<pre>    min_level (debug)
    max_level
    ident    (defaults to $0)
    logopt
    facility 
    socket   (defaults to 'inet')
</pre> <h2>SEE ALSO</h2>
<p>http://jakarta.apache.org/log4j/docs/</p>
<p>Log::Log4perl::Javamap</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
