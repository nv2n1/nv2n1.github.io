---
title: "Log::Log4perl::Appender::ScreenColoredLevels(3)"
name: "log-log4perl-appender-screencoloredlevels"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-screencoloredlevels/"
description: "Log::Log4perl::Appender::ScreenColoredLevels – Colorize messages according to level"
---

<p>Log::Log4perl::Appender::ScreenColoredLevels – Colorize messages according to level</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;init(\ &lt;&lt;'EOT');
      log4perl.category = DEBUG, Screen
      log4perl.appender.Screen = \
          Log::Log4perl::Appender::ScreenColoredLevels
      log4perl.appender.Screen.layout = \
          Log::Log4perl::Layout::PatternLayout
      log4perl.appender.Screen.layout.ConversionPattern = \
          %d %F{1} %L&gt; %m %n
    EOT
      # Appears black
    DEBUG "Debug Message";
      # Appears green
    INFO  "Info Message";
      # Appears blue
    WARN  "Warn Message";
      # Appears magenta
    ERROR "Error Message";
      # Appears red
    FATAL "Fatal Message";</code></pre><h2>DESCRIPTION</h2>
<p>This appender acts like Log::Log4perl::Appender::Screen, except that it colorizes its output, based on the priority of the message sent.</p>
<p>You can configure the colors and attributes used for the different levels, by specifying them in your configuration:</p>

<pre>    log4perl.appender.Screen.color.TRACE=cyan
    log4perl.appender.Screen.color.DEBUG=bold blue
</pre>
<p>You can also specify nothing, to indicate that level should not have coloring applied, which means the text will be whatever the default color for your terminal is. This is the default for debug messages.</p>

<pre>    log4perl.appender.Screen.color.DEBUG=
</pre>
<p>You can use any attribute supported by Term::ANSIColor as a configuration option.</p>

<pre>    log4perl.appender.Screen.color.FATAL=\
        bold underline blink red on_white
</pre>
<p>The commonly used colors and attributes are:</p>
<dl> 
<dt>attributes</dt> 
<dd>BOLD, DARK, UNDERLINE, UNDERSCORE, BLINK</dd> 
<dt>colors</dt> 
<dd>BLACK, RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, WHITE</dd> 
<dt>background colors</dt> 
<dd>ON_BLACK, ON_RED, ON_GREEN, ON_YELLOW, ON_BLUE, ON_MAGENTA, ON_CYAN, ON_WHITE</dd>
</dl>
<p>See Term::ANSIColor for a complete list, and information on which are supported by various common terminal emulators.</p>
<p>The default values for these options are:</p>
<dl> 
<dt>Trace</dt> 
<dd>Yellow</dd> 
<dt>Debug</dt> 
<dd>None (whatever the terminal default is)</dd> 
<dt>Info</dt> 
<dd>Green</dd> 
<dt>Warn</dt> 
<dd>Blue</dd> 
<dt>Error</dt> 
<dd>Magenta</dd> 
<dt>Fatal</dt> 
<dd>Red</dd>
</dl>
<p>The constructor &quot;new()&quot; takes an optional parameter &quot;stderr&quot;, if set to a true value, the appender will log all levels to STDERR. If &quot;stderr&quot; is set to a false value, it will log all levels to STDOUT. Otherwise, &quot;stderr&quot; may be set to a hash, with a key for each &quot;log4p_level&quot; and a truthy value to dynamically use stderr. The default setting for &quot;stderr&quot; is 1, so all messages will be logged to STDERR by default.</p>

<pre>    # All messages/levels to STDERR
    my $app = Log::Log4perl::Appender::Screen-&gt;new(
        stderr  =&gt; 1,
    );
    # Only ERROR and FATAL to STDERR (case-sensitive)
    my $app = Log::Log4perl::Appender::Screen-&gt;new(
        stderr  =&gt; { ERROR =&gt; 1, FATAL =&gt; 1},
    );
</pre>
<p>The constructor can also take an optional parameter &quot;color&quot;, whose value is a hashref of color configuration options, any levels that are not included in the hashref will be set to their default values.</p> <h3>Using ScreenColoredLevels on Windows</h3>
<p>Note that if you're using this appender on Windows, you need to fetch Win32::Console::ANSI from CPAN and add</p>

<pre>    use Win32::Console::ANSI;
</pre>
<p>to your script.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
