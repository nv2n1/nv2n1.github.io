---
title: "Log::Log4perl::Config(3)"
name: "log-log4perl-config"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-config/"
description: "Log::Log4perl::Config – Log4perl configuration file syntax"
---

<p>Log::Log4perl::Config – Log4perl configuration file syntax</p> <h2>DESCRIPTION</h2>
<p>In &quot;Log::Log4perl&quot;, configuration files are used to describe how the system's loggers ought to behave.</p>
<p>The format is the same as the one as used for &quot;log4j&quot;, just with a few perl-specific extensions, like enabling the &quot;Bar::Twix&quot; syntax instead of insisting on the Java-specific &quot;Bar.Twix&quot;.</p>
<p>Comment lines and blank lines (all whitespace or empty) are ignored.</p>
<p>Comment lines may start with arbitrary whitespace followed by one of:</p>
<dl> 
<dt># - Common comment delimiter</dt> 
 
<dt>! - Java .properties file comment delimiter accepted by log4j</dt> 
 
<dt>; - Common .ini file comment delimiter</dt> 

</dl>
<p>Comments at the end of a line are not supported. So if you write</p>

<pre>    log4perl.appender.A1.filename=error.log #in current dir
</pre>
<p>you will find your messages in a file called &quot;error.log #in current dir&quot;.</p>
<p>Also, blanks between syntactical entities are ignored, it doesn't matter if you write</p>

<pre>    log4perl.logger.Bar.Twix=WARN,Screen
</pre>
<p>or</p>

<pre>    log4perl.logger.Bar.Twix = WARN, Screen
</pre>
<p>&quot;Log::Log4perl&quot; will strip the blanks while parsing your input.</p>
<p>Assignments need to be on a single line. However, you can break the line if you want to by using a continuation character at the end of the line. Instead of writing</p>

<pre>    log4perl.appender.A1.layout=Log::Log4perl::Layout::SimpleLayout
</pre>
<p>you can break the line at any point by putting a backslash at the very (!) end of the line to be continued:</p>

<pre>    log4perl.appender.A1.layout=\
        Log::Log4perl::Layout::SimpleLayout
</pre>
<p>Watch out for trailing blanks after the backslash, which would prevent the line from being properly concatenated.</p> <h3>Loggers</h3>
<p>Loggers are addressed by category:</p>

<pre>    log4perl.logger.Bar.Twix      = WARN, Screen
</pre>
<p>This sets all loggers under the &quot;Bar::Twix&quot; hierarchy on priority &quot;WARN&quot; and attaches a later-to-be-defined &quot;Screen&quot; appender to them. Settings for the root appender (which doesn't have a name) can be accomplished by simply omitting the name:</p>

<pre>    log4perl.logger = FATAL, Database, Mailer
</pre>
<p>This sets the root appender's level to &quot;FATAL&quot; and also attaches the later-to-be-defined appenders &quot;Database&quot; and &quot;Mailer&quot; to it. Alternatively, the root logger can be addressed as &quot;rootLogger&quot;:</p>

<pre>    log4perl.rootLogger = FATAL, Database, Mailer
</pre>
<p>The additivity flag of a logger is set or cleared via the &quot;additivity&quot; keyword:</p>

<pre>    log4perl.additivity.Bar.Twix = 0|1
</pre>
<p>(Note the reversed order of keyword and logger name, resulting from the dilemma that a logger name could end in &quot;.additivity&quot; according to the log4j documentation).</p> <h3>Appenders and Layouts</h3>
<p>Appender names used in Log4perl configuration file lines need to be resolved later on, in order to define the appender's properties and its layout. To specify properties of an appender, just use the &quot;appender&quot; keyword after the &quot;log4perl&quot; intro and the appender's name:</p>

<pre>        # The Bar::Twix logger and its appender
    log4perl.logger.Bar.Twix = DEBUG, A1
    log4perl.appender.A1=Log::Log4perl::Appender::File
    log4perl.appender.A1.filename=test.log
    log4perl.appender.A1.mode=append
    log4perl.appender.A1.layout=Log::Log4perl::Layout::SimpleLayout
</pre>
<p>This sets a priority of &quot;DEBUG&quot; for loggers in the &quot;Bar::Twix&quot; hierarchy and assigns the &quot;A1&quot; appender to it, which is later on resolved to be an appender of type &quot;Log::Log4perl::Appender::File&quot;, simply appending to a log file. According to the &quot;Log::Log4perl::Appender::File&quot; manpage, the &quot;filename&quot; parameter specifies the name of the log file and the &quot;mode&quot; parameter can be set to &quot;append&quot; or &quot;write&quot; (the former will append to the logfile if one with the specified name already exists while the latter would clobber and overwrite it).</p>
<p>The order of the entries in the configuration file is not important, &quot;Log::Log4perl&quot; will read in the entire file first and try to make sense of the lines after it knows the entire context.</p>
<p>You can very well define all loggers first and then their appenders (you could even define your appenders first and then your loggers, but let's not go there):</p>

<pre>    log4perl.logger.Bar.Twix = DEBUG, A1
    log4perl.logger.Bar.Snickers = FATAL, A2
    log4perl.appender.A1=Log::Log4perl::Appender::File
    log4perl.appender.A1.filename=test.log
    log4perl.appender.A1.mode=append
    log4perl.appender.A1.layout=Log::Log4perl::Layout::SimpleLayout
    log4perl.appender.A2=Log::Log4perl::Appender::Screen
    log4perl.appender.A2.stderr=0
    log4perl.appender.A2.layout=Log::Log4perl::Layout::PatternLayout
    log4perl.appender.A2.layout.ConversionPattern = %d %m %n
</pre>
<p>Note that you have to specify the full path to the layout class and that &quot;ConversionPattern&quot; is the keyword to specify the printf-style formatting instructions.</p> <h2>Configuration File Cookbook</h2>
<p>Here's some examples of often-used Log4perl configuration files:</p> <h3>Append to STDERR</h3>
<pre>    log4perl.category.Bar.Twix      = WARN, Screen
    log4perl.appender.Screen        = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen.layout = \
        Log::Log4perl::Layout::PatternLayout
    log4perl.appender.Screen.layout.ConversionPattern = %d %m %n
</pre> <h3>Append to STDOUT</h3>
<pre>    log4perl.category.Bar.Twix      = WARN, Screen
    log4perl.appender.Screen        = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen.stderr = 0
    log4perl.appender.Screen.layout = \
        Log::Log4perl::Layout::PatternLayout
    log4perl.appender.Screen.layout.ConversionPattern = %d %m %n
</pre> <h3>Append to a log file</h3>
<pre>    log4perl.logger.Bar.Twix = DEBUG, A1
    log4perl.appender.A1=Log::Log4perl::Appender::File
    log4perl.appender.A1.filename=test.log
    log4perl.appender.A1.mode=append
    log4perl.appender.A1.layout = \
        Log::Log4perl::Layout::PatternLayout
    log4perl.appender.A1.layout.ConversionPattern = %d %m %n
</pre>
<p>Note that you could even leave out</p>

<pre>    log4perl.appender.A1.mode=append
</pre>
<p>and still have the logger append to the logfile by default, although the &quot;Log::Log4perl::Appender::File&quot; module does exactly the opposite. This is due to some nasty trickery &quot;Log::Log4perl&quot; performs behind the scenes to make sure that beginner's CGI applications don't clobber the log file every time they're called.</p> <h3>Write a log file from scratch</h3>
<p>If you loathe the Log::Log4perl's append-by-default strategy, you can certainly override it:</p>

<pre>    log4perl.logger.Bar.Twix = DEBUG, A1
    log4perl.appender.A1=Log::Log4perl::Appender::File
    log4perl.appender.A1.filename=test.log
    log4perl.appender.A1.mode=write
    log4perl.appender.A1.layout=Log::Log4perl::Layout::SimpleLayout
</pre>
<p>&quot;write&quot; is the &quot;mode&quot; that has &quot;Log::Log4perl::Appender::File&quot; explicitly clobber the log file if it exists.</p> <h3>Configuration files encoded in utf-8</h3>
<p>If your configuration file is encoded in utf-8 (which matters if you e.g. specify utf8-encoded appender filenames in it), then you need to tell Log4perl before running <b>init()</b>:</p>

<pre>    use Log::Log4perl::Config;
    Log::Log4perl::Config-&gt;utf( 1 );
    Log::Log4perl-&gt;init( ... );
</pre>
<p>This makes sure Log4perl interprets utf8-encoded config files correctly. This setting might become the default at some point.</p> <h2>SEE ALSO</h2>
<p>Log::Log4perl::Config::PropertyConfigurator</p>
<p>Log::Log4perl::Config::DOMConfigurator</p>
<p>Log::Log4perl::Config::LDAPConfigurator (coming soon!)</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
