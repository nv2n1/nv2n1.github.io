---
title: "Log::Report::Dispatcher::Log4perl(3)"
name: "log-report-dispatcher-log4perl"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-dispatcher-log4perl/"
description: "Log::Report::Dispatcher::Log4perl – send messages to Log::Log4perl back-end"
---

<p>Log::Report::Dispatcher::Log4perl – send messages to Log::Log4perl back-end</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Dispatcher::Log4perl
   is a Log::Report::Dispatcher
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # start using log4perl via a config file
  # The name of the dispatcher is the name of the default category.
  dispatcher LOG4PERL =&gt; 'logger',
    accept =&gt; 'NOTICE-',
    config =&gt; "$ENV{HOME}/.log.conf";
  # disable default dispatcher
  dispatcher close =&gt; 'logger';
  # configuration inline, not in file: adapted from the Log4perl manpage
  my $name    = 'logger';
  my $outfile = '/tmp/a.log';
  my $config  = &lt;&lt;__CONFIG;
  log4perl.category.$name            = INFO, Logfile
  log4perl.logger.Logfile          = Log::Log4perl::Appender::File
  log4perl.logger.Logfile.filename = $outfn
  log4perl.logger.Logfile.layout   = Log::Log4perl::Layout::PatternLayout
  log4perl.logger.Logfile.layout.ConversionPattern = %d %F{1} %L&gt; %m
  __CONFIG
  dispatcher LOG4PERL =&gt; $name, config =&gt; \$config;</code></pre><h2>DESCRIPTION</h2>
<p>This dispatchers produces output tot syslog, based on the &quot;Sys::Log4perl&quot; module (which will not be automatically installed for you).</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Dispatcher.</p> <h3>Reasons &lt;--&gt; Levels</h3>
<p>The REASONs for a message in Log::Report are names quite similar to the log levels used by Log::Log4perl. The default mapping is list below. You can change the mapping using new(to_level).</p>

<pre>  TRACE   =&gt; $DEBUG    ERROR   =&gt; $ERROR
  ASSERT  =&gt; $DEBUG    FAULT   =&gt; $ERROR
  INFO    =&gt; $INFO     ALERT   =&gt; $FATAL
  NOTICE  =&gt; $INFO     FAILURE =&gt; $FATAL
  WARNING =&gt; $WARN     PANIC   =&gt; $FATAL
  MISTAKE =&gt; $WARN
</pre> <h3>Categories</h3>
<p>&quot;Log::Report&quot; uses text-domains for translation tables. These are also used as categories for the Log4perl infrastructure. So, typically every module start with:</p>

<pre>  use Log::Report 'my-text-domain', %more_options;
</pre>
<p>Now, if there is a logger inside the log4perl configuration which is named 'my-text-domain', that will be used. Otherwise, the name of the dispatcher is used to select the logger.</p>
<p><i>Limitiations</i></p>
<p>The global $caller_depth concept of Log::Log4perl is broken. That variable is used to find the filename and line number of the logged messages. But these messages may have been caught, rerouted, eval'ed, and otherwise followed a unpredictable multi-leveled path before it reached the Log::Log4perl dispatcher. This means that layout patterns %F and %L are not useful in the generic case, maybe in your specific case.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Dispatcher.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$class-&gt;<b>new</b>($type, $name, %options)</dt> 
<dd>The Log::Log4perl infrastructure has all settings in a configuration file. In that file, you should find a category with the $name. Improves base, see &quot;Constructors&quot; in Log::Report::Dispatcher  <pre> -Option       --Defined in             --Default
  accept         Log::Report::Dispatcher  'ALL'
  charset        Log::Report::Dispatcher  undef
  config                                  &lt;C&lt;undef&gt;&gt;
  format_reason  Log::Report::Dispatcher  'LOWERCASE'
  locale         Log::Report::Dispatcher  &lt;system locale&gt;
  mode           Log::Report::Dispatcher  'NORMAL'
  to_level                                []
    </pre> </dd>
</dl> <dl> 
<dt>accept =&gt; $reasons|\@reasons</dt> 
 
<dt>charset =&gt; CHARSET</dt> 
 
<dt>config =&gt; FILENAME|SCALAR</dt> 
<dd>When a SCALAR reference is passed in, that must refer to a string which contains the configuration text. Otherwise, specify an existing FILENAME. <p>By default, it is expected that Log::Log4perl has been initialized externally. That module uses global variables to communicate, which should be present before any logging is attempted.</p> </dd> 
<dt>format_reason =&gt; 'UPPERCASE'|'LOWERCASE'|'UCFIRST'|'IGNORE'|CODE</dt> 
 
<dt>locale =&gt; LOCALE</dt> 
 
<dt>mode =&gt; 'NORMAL'|'VERBOSE'|'ASSERT'|'DEBUG'|0..3</dt> 
 
<dt>to_level =&gt; ARRAY-of-PAIRS</dt> 
<dd>See <b>reasonToLevel()</b>.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$obj-&gt;<b>isDisabled</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>logger</b>( [$domain] )</dt> 
<dd>Returns the Log::Log4perl::Logger object which is used for logging. When there is no specific logger for this $domain (logger with the exact name of the $domain) the default logger is being used, with the name of this dispatcher.</dd> 
<dt>$obj-&gt;<b>mode</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>needs</b>( [$reason] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd>
</dl> <h3>Logging</h3>
<p>Extends &quot;Logging&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$any-&gt;<b>addSkipStack</b>(@CODE)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>close</b>()</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$any-&gt;<b>collectLocation</b>()</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$any-&gt;<b>collectStack</b>( [$maxdepth] )</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>log</b>(\%options, $reason, $message, $domain)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>reasonToLevel</b>($reason)</dt> 
<dd>Returns a level which is understood by Log::Dispatch, based on a translation table. This can be changed with new(to_level). <p>» example:</p>  <pre>  use Log::Log4perl     qw/:levels/;
  # by default, ALERTs are output as $FATAL
  dispatcher Log::Log4perl =&gt; 'logger',
    to_level =&gt; [ ALERT =&gt; $ERROR, ],
    ...;
    </pre> </dd> 
<dt>$obj-&gt;<b>skipStack</b>()</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$any-&gt;<b>stackTraceLine</b>(%options)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>translate</b>(\%options, $reason, $message)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Log::Report::Dispatcher.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Log4perl level '$level' must be in 0-5</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
