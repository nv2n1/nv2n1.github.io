---
title: "Log::Log4perl::Config::PropertyConfigurator(3)"
name: "log-log4perl-config-propertyconfigurator"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-config-propertyconfigurator/"
description: "Log::Log4perl::Config::PropertyConfigurator – reads properties file"
---

<p>Log::Log4perl::Config::PropertyConfigurator – reads properties file</p> <h2>SYNOPSIS</h2>
<pre><code>    # This class is used internally by Log::Log4perl
    use Log::Log4perl::Config::PropertyConfigurator;
    my $conf = Log::Log4perl::Config::PropertyConfigurator-&gt;new();
    $conf-&gt;file("l4p.conf");
    $conf-&gt;parse(); # will die() on error
    my $value = $conf-&gt;value("log4perl.appender.LOGFILE.filename");
   
    if(defined $value) {
        printf("The appender's file name is $value\n");
    } else {
        printf("The appender's file name is not defined.\n");
    }</code></pre><h2>DESCRIPTION</h2>
<p>Initializes log4perl from a properties file, stuff like</p>

<pre>    log4j.category.a.b.c.d = WARN, A1
    log4j.category.a.b = INFO, A1
</pre>
<p>It also understands variable substitution, the following configuration is equivalent to the previous one:</p>

<pre>    settings = WARN, A1
    log4j.category.a.b.c.d = ${settings}
    log4j.category.a.b = INFO, A1
</pre> <h2>SEE ALSO</h2>
<p>Log::Log4perl::Config</p>
<p>Log::Log4perl::Config::BaseConfigurator</p>
<p>Log::Log4perl::Config::DOMConfigurator</p>
<p>Log::Log4perl::Config::LDAPConfigurator (tbd!)</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
