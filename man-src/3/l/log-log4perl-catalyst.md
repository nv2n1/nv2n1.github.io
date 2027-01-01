---
title: "Log::Log4perl::Catalyst(3)"
name: "log-log4perl-catalyst"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-catalyst/"
description: "Log::Log4perl::Catalyst – Log::Log4perl Catalyst Module"
---

<p>Log::Log4perl::Catalyst – Log::Log4perl Catalyst Module</p> <h2>SYNOPSIS</h2>
<p>In your main Catalyst application module:</p><pre><code>  use Log::Log4perl::Catalyst;
    # Either make Log4perl act like the Catalyst default logger:
  __PACKAGE__-&gt;log(Log::Log4perl::Catalyst-&gt;new());
    # or use a Log4perl configuration file, utilizing the full 
    # functionality of Log4perl
  __PACKAGE__-&gt;log(Log::Log4perl::Catalyst-&gt;new('l4p.conf'));</code></pre><p>... and then sprinkle logging statements all over any code executed by Catalyst:</p><pre><code>    $c-&gt;log-&gt;debug("This is using log4perl!");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Log4perl functions to Catalyst applications. It was inspired by Catalyst::Log::Log4perl on CPAN, but has been completely rewritten and uses a different approach to unite Catalyst and Log4perl.</p>
<p>Log4perl provides loggers, usually associated with the current package, which can then be remote-controlled by a central configuration. This means that if you have a controller function like</p>

<pre>    package MyApp::Controller::User;
    sub add : Chained('base'): PathPart('add'): Args(0) {
        my ( $self, $c ) = @_;
        $c-&gt;log-&gt;info(&quot;Adding a user&quot;);
        # ...
    }
</pre>
<p>Level-based control is available via the following methods:</p>

<pre>   $c-&gt;log-&gt;debug(&quot;Reading configuration&quot;);
   $c-&gt;log-&gt;info(&quot;Adding a user&quot;);
   $c-&gt;log-&gt;warn(&quot;Can't read configuration ($!)&quot;);
   $c-&gt;log-&gt;error(&quot;Can't add user &quot;, $user);
   $c-&gt;log-&gt;fatal(&quot;Database down, aborting request&quot;);
</pre>
<p>But that's not all, Log4perl is much more powerful.</p>
<p>The logging statement can be suppressed or activated based on a Log4perl file that looks like</p>

<pre>      # All MyApp loggers opened up for DEBUG and above
    log4perl.logger.MyApp = DEBUG, Screen
    # ...
</pre>
<p>or</p>

<pre>      # All loggers block messages below INFO
    log4perl.logger=INFO, Screen
    # ...
</pre>
<p>respectively. See the Log4perl manpage on how to perform fine-grained log-level and location filtering, and how to forward messages not only to the screen or to log files, but also to databases, email appenders, and much more.</p>
<p>Also, you can change the message layout. For example if you want to know where a particular statement was logged, turn on file names and line numbers:</p>

<pre>    # Log4perl configuration file
    # ...
    log4perl.appender.Screen.layout.ConversionPattern = \
          %F{1}-%L: %p %m%n
</pre>
<p>Messages will then look like</p>

<pre>    MyApp.pm-1869: INFO Saving user profile for user &quot;wonko&quot;
</pre>
<p>Or want to log a request's IP address with every log statement? No problem with Log4perl, just call</p>

<pre>    Log::Log4perl::MDC-&gt;put( &quot;ip&quot;, $c-&gt;req-&gt;address() );
</pre>
<p>at the beginning of the request cycle and use</p>

<pre>    # Log4perl configuration file
    # ...
    log4perl.appender.Screen.layout.ConversionPattern = \
          [%d]-%X{ip} %F{1}-%L: %p %m%n
</pre>
<p>as a Log4perl layout. Messages will look like</p>

<pre>    [2010/02/22 23:25:55]-123.122.108.10 MyApp.pm-1953: INFO Reading profile for user &quot;wonko&quot;
</pre>
<p>Again, check the Log4perl manual page, there's a plethora of configuration options.</p> <h2>METHODS</h2>
<dl> 
<dt>new($config, [%options])</dt> 
<dd>If called without parameters, <b>new()</b> initializes Log4perl in a way so that messages are logged similarly to Catalyst's default logging mechanism. If you provide a configuration, either the name of a configuration file or a reference to a scalar string containing the configuration, it will call Log4perl with these parameters. <p>The second (optional) parameter is a list of key/value pairs:</p>  <pre>  'autoflush'   =&gt;  1   # Log without buffering ('abort' not supported)
  'watch_delay' =&gt; 30   # If set, use L&lt;Log::Log4perl&gt;'s init_and_watch
    </pre> </dd> 
<dt><b>_flush()</b></dt> 
<dd>Flushes the cache.</dd> 
<dt>abort($abort)</dt> 
<dd>Clears the logging system's internal buffers without logging anything.</dd>
</dl> <h3>Using :easy Macros with Catalyst</h3>
<p>If you're tired of typing</p>

<pre>    $c-&gt;log-&gt;debug(&quot;...&quot;);
</pre>
<p>and would prefer to use Log4perl's convenient :easy mode macros like</p>

<pre>    DEBUG &quot;...&quot;;
</pre>
<p>then just pull those macros in via Log::Log4perl's :easy mode and start cranking:</p>

<pre>    use Log::Log4perl qw(:easy);
      # ... use macros later on
    sub base :Chained('/') :PathPart('apples') :CaptureArgs(0) {
        my ( $self, $c ) = @_;
        DEBUG &quot;Handling apples&quot;;
    }
</pre>
<p>Note the difference between Log4perl's initialization in Catalyst, which uses the Catalyst-specific Log::Log4perl::Catalyst module (top of this page), and making use of Log4perl's loggers with the standard Log::Log4perl loggers and macros. While initialization requires Log4perl to perform dark magic to conform to Catalyst's different logging strategy, obtaining Log4perl's logger objects or calling its macros are unchanged.</p>
<p>Instead of using Catalyst's way of referencing the &quot;context&quot; object $c to obtain logger references via its <b>log()</b> method, you can just as well use Log4perl's <b>get_logger()</b> or macros to access Log4perl's logger singletons. The result is the same.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
