---
title: "Log::Log4perl::Filter(3)"
name: "log-log4perl-filter"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-filter/"
description: "Log::Log4perl::Filter – Log4perl Custom Filter Base Class"
---

<p>Log::Log4perl::Filter – Log4perl Custom Filter Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Log4perl;
  Log::Log4perl-&gt;init(\ &lt;&lt;'EOT');
    log4perl.logger = INFO, Screen
    log4perl.filter.MyFilter        = sub { /let this through/ }
    log4perl.appender.Screen        = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen.Filter = MyFilter
    log4perl.appender.Screen.layout = Log::Log4perl::Layout::SimpleLayout
  EOT
      # Define a logger
  my $logger = Log::Log4perl-&gt;get_logger("Some");
      # Let this through
  $logger-&gt;info("Here's the info, let this through!");
      # Suppress this
  $logger-&gt;info("Here's the info, suppress this!");
  #################################################################
  # StringMatch Filter:
  #################################################################
  log4perl.filter.M1               = Log::Log4perl::Filter::StringMatch
  log4perl.filter.M1.StringToMatch = let this through
  log4perl.filter.M1.AcceptOnMatch = true
  #################################################################
  # LevelMatch Filter:
  #################################################################
  log4perl.filter.M1               = Log::Log4perl::Filter::LevelMatch
  log4perl.filter.M1.LevelToMatch  = INFO
  log4perl.filter.M1.AcceptOnMatch = true</code></pre><h2>DESCRIPTION</h2>
<p>Log4perl allows the use of customized filters in its appenders to control the output of messages. These filters might grep for certain text chunks in a message, verify that its priority matches or exceeds a certain level or that this is the 10th time the same message has been submitted -- and come to a log/no log decision based upon these circumstantial facts.</p>
<p>Filters have names and can be specified in two different ways in the Log4perl configuration file: As subroutines or as filter classes. Here's a simple filter named &quot;MyFilter&quot; which just verifies that the oncoming message matches the regular expression &quot;/let this through/i&quot;:</p>

<pre>    log4perl.filter.MyFilter        = sub { /let this through/i }
</pre>
<p>It exploits the fact that when the subroutine defined above is called on a message, Perl's special $_ variable will be set to the message text (prerendered, i.e. concatenated but not layouted) to be logged. The subroutine is expected to return a true value if it wants the message to be logged or a false value if doesn't.</p>
<p>Also, Log::Log4perl will pass a hash to the subroutine, containing all key/value pairs that it would pass to the corresponding appender, as specified in Log::Log4perl::Appender. Here's an example of a filter checking the priority of the oncoming message:</p>

<pre>  log4perl.filter.MyFilter        = sub {    \
       my %p = @_;                           \
       if($p{log4p_level} eq &quot;WARN&quot; or       \
          $p{log4p_level} eq &quot;INFO&quot;) {       \
           return 1;                         \
       }                                     \
       return 0;                             \
  }
</pre>
<p>If the message priority equals &quot;WARN&quot; or &quot;INFO&quot;, it returns a true value, causing the message to be logged.</p> <h3>Predefined Filters</h3>
<p>For common tasks like verifying that the message priority matches a certain priority, there's already a set of predefined filters available. To perform an exact level match, it's much cleaner to use Log4perl's &quot;LevelMatch&quot; filter instead:</p>

<pre>  log4perl.filter.M1               = Log::Log4perl::Filter::LevelMatch
  log4perl.filter.M1.LevelToMatch  = INFO
  log4perl.filter.M1.AcceptOnMatch = true
</pre>
<p>This will let the message through if its priority is INFO and suppress it otherwise. The statement can be negated by saying</p>

<pre>  log4perl.filter.M1.AcceptOnMatch = false
</pre>
<p>instead. This way, the message will be logged if its priority is anything but INFO.</p>
<p>On a similar note, Log4perl's &quot;StringMatch&quot; filter will check the oncoming message for strings or regular expressions:</p>

<pre>  log4perl.filter.M1               = Log::Log4perl::Filter::StringMatch
  log4perl.filter.M1.StringToMatch = bl.. bl..
  log4perl.filter.M1.AcceptOnMatch = true
</pre>
<p>This will open the gate for messages like &quot;blah blah&quot; because the regular expression in the &quot;StringToMatch&quot; matches them. Again, the setting of &quot;AcceptOnMatch&quot; determines if the filter is defined in a positive or negative way.</p>
<p>All class filter entries in the configuration file have to adhere to the following rule: Only after a filter has been defined by name and class/subroutine, its attribute values can be assigned, just like the &quot;true&quot; value above gets assigned to the &quot;AcceptOnMatch&quot; attribute <i>after</i> the filter &quot;M1&quot; has been defined.</p> <h3>Attaching a filter to an appender</h3>
<p>Attaching a filter to an appender is as easy as assigning its name to the appender's &quot;Filter&quot; attribute:</p>

<pre>    log4perl.appender.MyAppender.Filter = MyFilter
</pre>
<p>This will cause &quot;Log::Log4perl&quot; to call the filter subroutine/method every time a message is supposed to be passed to the appender. Depending on the filter's return value, &quot;Log::Log4perl&quot; will either continue as planned or withdraw immediately.</p> <h3>Combining filters with Log::Log4perl::Filter::Boolean</h3>
<p>Sometimes, it's useful to combine the output of various filters to arrive at a log/no log decision. While Log4j, Log4perl's mother ship, has chosen to implement this feature as a filter chain, similar to Linux' IP chains, Log4perl tries a different approach.</p>
<p>Typically, filter results will not need to be bumped along chains but combined in a programmatic manner using boolean logic. &quot;Log if this filter says 'yes' and that filter says 'no'&quot; is a fairly common requirement, but hard to implement as a chain.</p>
<p>&quot;Log::Log4perl::Filter::Boolean&quot; is a specially predefined custom filter for Log4perl. It combines the results of other custom filters in arbitrary ways, using boolean expressions:</p>

<pre>    log4perl.logger = WARN, AppWarn, AppError
    log4perl.filter.Match1       = sub { /let this through/ }
    log4perl.filter.Match2       = sub { /and that, too/ }
    log4perl.filter.MyBoolean       = Log::Log4perl::Filter::Boolean
    log4perl.filter.MyBoolean.logic = Match1 || Match2
    log4perl.appender.Screen        = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen.Filter = MyBoolean
    log4perl.appender.Screen.layout = Log::Log4perl::Layout::SimpleLayout
</pre>
<p>&quot;Log::Log4perl::Filter::Boolean&quot;'s boolean expressions allow for combining different appenders by name using AND (&amp;&amp; or &amp;), OR (|| or |) and NOT (!) as logical expressions. Also, parentheses can be used for defining precedences. Operator precedence follows standard Perl conventions. Here's a bunch of examples:</p>

<pre>    Match1 &amp;&amp; !Match2            # Match1 and not Match2
    !(Match1 || Match2)          # Neither Match1 nor Match2
    (Match1 &amp;&amp; Match2) || Match3 # Both Match1 and Match2 or Match3
</pre> <h3>Writing your own filter classes</h3>
<p>If none of Log::Log4perl's predefined filter classes fits your needs, you can easily roll your own: Just define a new class, derive it from the baseclass &quot;Log::Log4perl::Filter&quot;, and define its &quot;new&quot; and &quot;ok&quot; methods like this:</p>

<pre>    package Log::Log4perl::Filter::MyFilter;
    use base Log::Log4perl::Filter;
    sub new {
        my ($class, %options) = @_;
        my $self = { %options,
                   };
     
        bless $self, $class;
        return $self;
    }
    sub ok {
         my ($self, %p) = @_;
         # ... decide and return 1 or 0
    }
    1;
</pre>
<p>Log4perl will call the <b>ok()</b> method to determine if the filter should let the message pass or not. A true return value indicates the message will be logged by the appender, a false value blocks it.</p>
<p>Values you've defined for its attributes in Log4perl's configuration file, will be received through its &quot;new&quot; method:</p>

<pre>    log4perl.filter.MyFilter       = Log::Log4perl::Filter::MyFilter
    log4perl.filter.MyFilter.color = red
</pre>
<p>will cause &quot;Log::Log4perl::Filter::MyFilter&quot;'s constructor to be called like this:</p>

<pre>    Log::Log4perl::Filter::MyFilter-&gt;new( name  =&gt; &quot;MyFilter&quot;,
                                          color =&gt; &quot;red&quot; );
</pre>
<p>The custom filter class should use this to set the object's attributes, to have them available later to base log/nolog decisions on it.</p>
<p>&quot;ok()&quot; is the filter's method to tell if it agrees or disagrees with logging the message. It will be called by Log::Log4perl whenever it needs the filter to decide. A false value returned by &quot;ok()&quot; will block messages, a true value will let them through.</p> <h3>A Practical Example: Level Matching</h3>
<p>See Log::Log4perl::FAQ for this.</p> <h2>SEE ALSO</h2>
<p>Log::Log4perl::Filter::LevelMatch, Log::Log4perl::Filter::LevelRange, Log::Log4perl::Filter::StringRange, Log::Log4perl::Filter::Boolean</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
