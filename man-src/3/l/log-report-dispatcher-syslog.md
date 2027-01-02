---
title: "Log::Report::Dispatcher::Syslog(3)"
name: "log-report-dispatcher-syslog"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-dispatcher-syslog/"
description: "Log::Report::Dispatcher::Syslog – send messages to syslog"
---

<p>Log::Report::Dispatcher::Syslog – send messages to syslog</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Dispatcher::Syslog
   is a Log::Report::Dispatcher
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # add syslog dispatcher
  dispatcher SYSLOG =&gt; 'syslog', accept =&gt; 'NOTICE-',
    format_reason =&gt; 'IGNORE',
    to_prio =&gt; [ 'ALERT-' =&gt; 'err' ];
  # disable default dispatcher, when daemon
  dispatcher close =&gt; 'default';</code></pre><h2>DESCRIPTION</h2>
<p>This dispatchers produces output to syslog, based on the Sys::Syslog module (which will NOT be automatically installed for you, because some systems have a problem with this dependency).</p>
<p>The REASON for a message often uses names which are quite similar to the log-levels used by syslog. However: they have a different purpose. The REASON is used by the programmer to indicate the cause of the message: whether it was able to handle a certain situation. The syslog levels are there for the user's of the program (with syslog usually the system administrators). It is not unusual to see a &quot;normal&quot; error or mistake as a very serious situation in a production environment. So, you may wish to translate any message above reason MISTAKE into a LOG_CRIT.</p>
<p>The default translation table is list below. You can change the mapping using new(to_prio). See example in SYNOPSIS.</p>

<pre>  TRACE   =&gt; LOG_DEBUG    ERROR   =&gt; LOG_ERR
  ASSERT  =&gt; LOG_DEBUG    FAULT   =&gt; LOG_ERR
  INFO    =&gt; LOG_INFO     ALERT   =&gt; LOG_ALERT
  NOTICE  =&gt; LOG_NOTICE   FAILURE =&gt; LOG_EMERG
  WARNING =&gt; LOG_WARNING  PANIC   =&gt; LOG_CRIT
  MISTAKE =&gt; LOG_WARNING
</pre>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Dispatcher.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Dispatcher.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$class-&gt;<b>new</b>($type, $name, %options)</dt> 
<dd>With syslog, people tend not to include the REASON of the message in the logs, because that is already used to determine the destination of the message. Improves base, see &quot;Constructors&quot; in Log::Report::Dispatcher  <pre> -Option        --Defined in             --Default
  accept          Log::Report::Dispatcher  depend on mode
  charset                                  'utf8'
  facility                                 'user'
  flags                                    'pid,nowait'
  format                                   &lt;unchanged&gt;
  format_reason   Log::Report::Dispatcher  'IGNORE'
  identity                                 &lt;basename C&lt;$0&gt;&gt;
  include_domain                           false
  locale          Log::Report::Dispatcher  &lt;system locale&gt;
  logsocket                                undef
  mode            Log::Report::Dispatcher  'NORMAL'
  to_prio                                  []
    </pre> </dd>
</dl> <dl> 
<dt>accept =&gt; $reasons|\@reasons</dt> 
 
<dt>charset =&gt; $charset</dt> 
<dd>Translate the text-strings into the specified $charset, otherwise the sysadmin may get unreadable text.</dd> 
<dt>facility =&gt; $facility</dt> 
<dd>The possible values for this depend (a little) on the system. POSIX only defines &quot;user&quot;, and &quot;local0&quot; up to &quot;local7&quot;.</dd> 
<dt>flags =&gt; $flags</dt> 
<dd>Any combination of $flags as defined by Sys::Syslog, as comma-separated string. Examples for flags are: &quot;pid&quot;, &quot;ndelay&quot;, and &quot;nowait&quot;.</dd> 
<dt>format =&gt; CODE</dt> 
<dd>[1.10] With a CODE reference you get your hands on the text before it gets sent to syslog. The three parameters are: the (translated) text, the related text domain object, and the message object. You may want to use context information from the latter. <p>[1.19] After the three positional parameters, there may be a list of pairs (named parameters) with additional info. This may contain a &quot;location&quot; with an ARRAY of information produced by <b>caller()</b> about the origin of the exception.</p> </dd> 
<dt>format_reason =&gt; 'UPPERCASE'|'LOWERCASE'|'UCFIRST'|'IGNORE'|CODE</dt> 
 
<dt>identity =&gt; $program</dt> 
 
<dt>include_domain =&gt; BOOLEAN</dt> 
<dd>[1.00] Include the text-domain of the message in each logged message.</dd> 
<dt>locale =&gt; LOCALE</dt> 
 
<dt>logsocket =&gt; 'unix'|'inet'|'stream'|HASH</dt> 
<dd>If specified, the log socket type will be initialized to this before openlog() is called. If not specified, the system default is used.</dd> 
<dt>mode =&gt; 'NORMAL'|'VERBOSE'|'ASSERT'|'DEBUG'|0..3</dt> 
 
<dt>to_prio =&gt; \@PAIRS</dt> 
<dd>See <b>reasonToPrio()</b>.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$obj-&gt;<b>format</b>( [CODE] )</dt> 
<dd>Returns the &quot;CODE&quot; ref which formats the syslog line.</dd> 
<dt>$obj-&gt;<b>isDisabled</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd> 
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
<dt>$obj-&gt;<b>reasonToPrio</b>($reason)</dt> 
<dd>Returns a level which is understood by <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), based on a translation table. This can be changed with new(to_prio).</dd> 
<dt>$obj-&gt;<b>skipStack</b>()</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$any-&gt;<b>stackTraceLine</b>(%options)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>translate</b>(\%options, $reason, $message)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Log::Report::Dispatcher.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: max one active syslog dispatcher, attempt for $new have $old</dt> 
<dd>Cast by new()</dd> 
<dt>Error: syslog level '$level' not understood</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
