---
title: "Log::Log4perl::Layout::PatternLayout(3)"
name: "log-log4perl-layout-patternlayout"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-layout-patternlayout/"
description: "Log::Log4perl::Layout::PatternLayout – Pattern Layout"
---

<p>Log::Log4perl::Layout::PatternLayout – Pattern Layout</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Log4perl::Layout::PatternLayout;
  my $layout = Log::Log4perl::Layout::PatternLayout-&gt;new(
                                                   "%d (%F:%L)&gt; %m");</code></pre><h2>DESCRIPTION</h2>
<p>Creates a pattern layout according to http://jakarta.apache.org/log4j/docs/api/org/apache/log4j/PatternLayout.html and a couple of Log::Log4perl-specific extensions.</p>
<p>The &quot;new()&quot; method creates a new PatternLayout, specifying its log format. The format string can contain a number of placeholders which will be replaced by the logging engine when it's time to log the message:</p>

<pre>    %c Category of the logging event.
    %C Fully qualified package (or class) name of the caller
    %d Current date in yyyy/MM/dd hh:mm:ss format
    %d{...} Current date in customized format (see below)
    %F File where the logging event occurred
    %H Hostname (if Sys::Hostname is available)
    %l Fully qualified name of the calling method followed by the
       callers source the file name and line number between 
       parentheses.
    %L Line number within the file where the log statement was issued
    %m The message to be logged
    %m{chomp} Log message, stripped off a trailing newline
    %m{indent} Log message, multi-lines indented so they line up with first
    %m{indent=n} Log message, multi-lines indented by n spaces
    %M Method or function where the logging request was issued
    %n Newline (OS-independent)
    %p Priority/level of the logging event (%p{1} shows the first letter)
    %P pid of the current process
    %r Number of milliseconds elapsed from program start to logging 
       event
    %R Number of milliseconds elapsed from last logging event to
       current logging event 
    %T A stack trace of functions called
    %x The topmost NDC (see below)
    %X{key} The entry 'key' of the MDC (see below)
    %% A literal percent (%) sign
</pre>
<p>NDC and MDC are explained in &quot;Nested Diagnostic Context (NDC)&quot; in Log::Log4perl and &quot;Mapped Diagnostic Context (MDC)&quot; in Log::Log4perl.</p>
<p>The granularity of time values is milliseconds if Time::HiRes is available. If not, only full seconds are used.</p>
<p>Every once in a while, someone uses the &quot;%m%n&quot; pattern and additionally provides an extra newline in the log message (e.g. &quot;-&gt;log(&quot;message\n&quot;)&quot;. To avoid printing an extra newline in this case, the PatternLayout will chomp the message, printing only one newline. This option can be controlled by PatternLayout's &quot;message_chomp_before_newline&quot; option. See &quot;Advanced options&quot; for details.</p> <h3>Quantify placeholders</h3>
<p>All placeholders can be extended with formatting instructions, just like in <i>printf</i>:</p>

<pre>    %20c   Reserve 20 chars for the category, right-justify and fill
           with blanks if it is shorter
    %-20c  Same as %20c, but left-justify and fill the right side 
           with blanks
    %09r   Zero-pad the number of milliseconds to 9 digits
    %.8c   Specify the maximum field with and have the formatter
           cut off the rest of the value
</pre> <h3>Fine-tuning with curlies</h3>
<p>Some placeholders have special functions defined if you add curlies with content after them:</p>

<pre>    %c{1}  Just show the right-most category component, useful in large
           class hierarchies (Foo::Baz::Bar -&gt; Bar)
    %c{2}  Just show the two right most category components
           (Foo::Baz::Bar -&gt; Baz::Bar)
    %F     Display source file including full path
    %F{1}  Just display filename
    %F{2}  Display filename and last path component (dir/test.log)
    %F{3}  Display filename and last two path components (d1/d2/test.log)
    %M     Display fully qualified method/function name
    %M{1}  Just display method name (foo)
    %M{2}  Display method name and last path component (main::foo)
</pre>
<p>In this way, you're able to shrink the displayed category or limit file/path components to save space in your logs.</p> <h3>Fine-tune the date</h3>
<p>If you're not happy with the default %d format for the date which looks like</p>

<pre>    yyyy/MM/DD HH:mm:ss
</pre>
<p>(which is slightly different from Log4j which uses &quot;yyyy-MM-dd HH:mm:ss,SSS&quot;) you're free to fine-tune it in order to display only certain characteristics of a date, according to the SimpleDateFormat in the Java World (http://docs.oracle.com/javase/8/docs/api/java/text/SimpleDateFormat.html):</p>

<pre>    %d{HH:mm}     &quot;23:45&quot; -- Just display hours and minutes
    %d{yy, EEEE}  &quot;02, Monday&quot; -- Just display two-digit year 
                                  and spelled-out weekday
    %d{e}         &quot;1473741760&quot; -- Epoch seconds
    %d{h a}       &quot;12 PM&quot;      -- Hour and am/pm marker
    ... and many more
</pre>
<p>For an exhaustive list of all supported date features, look at Log::Log4perl::DateFormat.</p> <h3>Custom cspecs</h3>
<p>First of all, &quot;cspecs&quot; is short for &quot;conversion specifiers&quot;, which is the log4j and the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) term for what Mike is calling &quot;placeholders.&quot; I suggested &quot;cspecs&quot; for this part of the api before I saw that Mike was using &quot;placeholders&quot; consistently in the log4perl documentation. Ah, the joys of collaboration ;=) --kg</p>
<p>If the existing corpus of placeholders/cspecs isn't good enough for you, you can easily roll your own:</p>

<pre>    #'U' a global user-defined cspec     
    log4j.PatternLayout.cspec.U = sub { return &quot;UID: $&lt; &quot;}
    
    #'K' cspec local to appndr1                 (pid in hex)
    log4j.appender.appndr1.layout.cspec.K = sub { return sprintf &quot;%1x&quot;, $$}
    
    #and now you can use them
    log4j.appender.appndr1.layout.ConversionPattern = %K %U %m%n
</pre>
<p>The benefit of this approach is that you can define and use the cspecs right next to each other in the config file.</p>
<p>If you're an API kind of person, there's also this call:</p>

<pre>    Log::Log4perl::Layout::PatternLayout::
                    add_global_cspec('Z', sub {'zzzzzzzz'}); #snooze?
</pre>
<p>When the log message is being put together, your anonymous sub will be called with these arguments:</p>

<pre>    ($layout, $message, $category, $priority, $caller_level);
    
    layout: the PatternLayout object that called it
    message: the logging message (%m)
    category: e.g. groceries.beverages.adult.beer.schlitz
    priority: e.g. DEBUG|WARN|INFO|ERROR|FATAL
    caller_level: how many levels back up the call stack you have 
        to go to find the caller
</pre>
<p>Please note that the subroutines you're defining in this way are going to be run in the &quot;main&quot; namespace, so be sure to fully qualify functions and variables if they're located in different packages. <i>Also make sure</i> <i>these subroutines aren't using Log4perl, otherwise Log4perl will enter</i> <i>an infinite recursion.</i></p>
<p>With Log4perl 1.20 and better, cspecs can be written with parameters in curly braces. Writing something like</p>

<pre>    log4perl.appender.Screen.layout.ConversionPattern = %U{user} %U{id} %m%n
</pre>
<p>will cause the cspec function defined for %U to be called twice, once with the parameter 'user' and then again with the parameter 'id', and the placeholders in the cspec string will be replaced with the respective return values.</p>
<p>The parameter value is available in the 'curlies' entry of the first parameter passed to the subroutine (the layout object reference). So, if you wanted to map %U{xxx} to entries in the POE session hash, you'd write something like:</p>

<pre>   log4perl.PatternLayout.cspec.U = sub { \
     POE::Kernel-&gt;get_active_session-&gt;get_heap()-&gt;{ $_[0]-&gt;{curlies} } }
</pre>
<p><b>SECURITY NOTE</b></p>
<p>This feature means arbitrary perl code can be embedded in the config file. In the rare case where the people who have access to your config file are different from the people who write your code and shouldn't have execute rights, you might want to set</p>

<pre>    $Log::Log4perl::Config-&gt;allow_code(0);
</pre>
<p>before you call <b>init()</b>. Alternatively you can supply a restricted set of Perl opcodes that can be embedded in the config file as described in &quot;Restricting what Opcodes can be in a Perl Hook&quot; in Log::Log4perl.</p> <h3>Advanced Options</h3>
<p>The constructor of the &quot;Log::Log4perl::Layout::PatternLayout&quot; class takes an optional hash reference as a first argument to specify additional options in order to (ab)use it in creative ways:</p>

<pre>  my $layout = Log::Log4perl::Layout::PatternLayout-&gt;new(
    { time_function       =&gt; \&amp;my_time_func,
    }, 
    &quot;%d (%F:%L)&gt; %m&quot;);
</pre>
<p>Here's a list of parameters:</p>
<dl> 
<dt>time_function</dt> 
<dd>Takes a reference to a function returning the time for the time/date fields, either in seconds since the epoch or as an array, carrying seconds and microseconds, just like &quot;Time::HiRes::gettimeofday&quot; does.</dd> 
<dt>message_chomp_before_newline</dt> 
<dd>If a layout contains the pattern &quot;%m%n&quot; and the message ends with a newline, PatternLayout will chomp the message, to prevent printing two newlines. If this is not desired, and you want two newlines in this case, the feature can be turned off by setting the &quot;message_chomp_before_newline&quot; option to a false value:  <pre>  my $layout = Log::Log4perl::Layout::PatternLayout-&gt;new(
      { message_chomp_before_newline =&gt; 0
      }, 
      &quot;%d (%F:%L)&gt; %m%n&quot;);
    </pre> <p>In a Log4perl configuration file, the feature can be turned off like this:</p>  <pre>    log4perl.appender.App.layout   = PatternLayout
    log4perl.appender.App.layout.ConversionPattern = %d %m%n
      # Yes, I want two newlines
    log4perl.appender.App.layout.message_chomp_before_newline = 0
    </pre> </dd>
</dl> <h3>Getting rid of newlines</h3>
<p>If your code contains logging statements like</p>

<pre>      # WRONG, don't do that!
    $logger-&gt;debug(&quot;Some message\n&quot;);
</pre>
<p>then it's usually best to strip the newlines from these calls. As explained in &quot;Logging newlines&quot; in Log::Log4perl, logging statements should never contain newlines, but rely on appender layouts to add necessary newlines instead.</p>
<p>If changing the code is not an option, use the special PatternLayout placeholder %m{chomp} to refer to the message excluding a trailing newline:</p>

<pre>    log4perl.appender.App.layout.ConversionPattern = %d %m{chomp}%n
</pre>
<p>This will add a single newline to every message, regardless if it complies with the Log4perl newline guidelines or not (thanks to Tim Bunce for this idea).</p> <h3>Multi Lines</h3>
<p>If a log message consists of several lines, like</p>

<pre>    $logger-&gt;debug(&quot;line1\nline2\nline3&quot;);
</pre>
<p>then by default, they get logged like this (assuming the the layout is set to &quot;%d&gt;%m%n&quot;):</p>

<pre>      # layout %d&gt;%m%n
    2014/07/27 12:46:16&gt;line1
    line2
    line3
</pre>
<p>If you'd rather have the messages aligned like</p>

<pre>      # layout %d&gt;%m{indent}%n
    2014/07/27 12:46:16&gt;line1
                        line2
                        line3
</pre>
<p>then use the %m{indent} option for the %m specifier. This option can also take a fixed value, as in %m{indent=2}, which indents subsequent lines by two spaces:</p>

<pre>      # layout %d&gt;%m{indent=2}%n
    2014/07/27 12:46:16&gt;line1
      line2
      line3
</pre>
<p>Note that you can still add the &quot;chomp&quot; option for the %m specifier in this case (see above what it does), simply add it after a separating comma, like in %m{indent=2,chomp}.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
