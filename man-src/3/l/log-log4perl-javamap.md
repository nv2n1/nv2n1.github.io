---
title: "Log::Log4perl::JavaMap(3)"
name: "log-log4perl-javamap"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-javamap/"
description: "Log::Log4perl::JavaMap – maps java log4j appenders to Log::Dispatch classes"
---

<p>Log::Log4perl::JavaMap – maps java log4j appenders to Log::Dispatch classes</p> <h2>SYNOPSIS</h2>
<pre><code>     ###############################
     log4j.appender.FileAppndr1        = org.apache.log4j.FileAppender
     log4j.appender.FileAppndr1.File   = /var/log/onetime.log
     log4j.appender.FileAppndr1.Append = false
     log4j.appender.FileAppndr1.layout = org.apache.log4j.PatternLayout
     log4j.appender.FileAppndr1.layout.ConversionPattern=%d %4r [%t] %-5p %c %x - %m%n
     ###############################</code></pre><h2>DESCRIPTION</h2>
<p>If somebody wants to create an appender called &quot;org.apache.log4j.ConsoleAppender&quot;, we want to translate it to Log::Dispatch::Screen, and then translate the log4j options into Log::Dispatch parameters..</p> <h3>What's Implemented</h3>
<p>(Note that you can always use the Log::Dispatch::* module. By 'implemented' I mean having a translation class that translates log4j options into the Log::Dispatch options so you can use log4j rather than log4perl syntax in your config file.)</p>
<p>Here's the list of appenders I see on the current (6/2002) log4j site.</p>
<p>These are implemented</p>

<pre>    ConsoleAppender     - Log::Dispatch::Screen
    FileAppender        - Log::Dispatch::File
    RollingFileAppender - Log::Dispatch::FileRotate (by Mark Pfeiffer)
    JDBCAppender        - Log::Log4perl::Appender::DBI
    SyslogAppender      - Log::Dispatch::Syslog
    NTEventLogAppender  - Log::Dispatch::Win32EventLog
</pre>
<p>These should/will/might be implemented</p>

<pre>    DailyRollingFileAppender - 
    SMTPAppender     - Log::Dispatch::Email::MailSender
</pre>
<p>These might be implemented but they don't have corresponding classes in Log::Dispatch (yet):</p>

<pre>    NullAppender
    TelnetAppender
</pre>
<p>These might be simulated</p>

<pre>    LF5Appender - use Tk?
    ExternallyRolledFileAppender - catch a HUP instead?
</pre>
<p>These will probably not be implemented</p>

<pre>    AsyncAppender
    JMSAppender
    SocketAppender - (ships a serialized LoggingEvent to the server side)
    SocketHubAppender
</pre> <h2>ROLL YOUR OWN</h2>
<p>Let's say you've in a mixed Java/Perl environment and you've come up with some custom Java appender with behavior you want to use in both worlds, &quot;myorg.customAppender&quot;. You write a Perl appender with the same behavior &quot;Myorg::CustomAppender&quot;. You want to use one config file across both applications, so the config file will have to say 'myorg.customAppender'. But the mapping from &quot;myorg.customAppender&quot; to &quot;Myorg::CustomAppender&quot; isn't in this JavaMap class, so what do you do?</p>
<p>In your Perl code, before you call <b>Log::Log4perl::init()</b>, do this:</p>

<pre>    $Log::Log4perl::JavaMap::user_defined{'myorg.customAppender'} = 
        'Myorg::CustomAppender';
</pre>
<p>and you can use 'myorg.customAppender' in your config file with impunity.</p> <h2>SEE ALSO</h2>
<p>http://jakarta.apache.org/log4j/docs/</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
