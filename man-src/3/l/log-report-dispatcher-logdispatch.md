---
title: "Log::Report::Dispatcher::LogDispatch(3)"
name: "log-report-dispatcher-logdispatch"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-dispatcher-logdispatch/"
description: "Log::Report::Dispatcher::LogDispatch – send messages to Log::Dispatch back-end"
---

<p>Log::Report::Dispatcher::LogDispatch – send messages to Log::Dispatch back-end</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Dispatcher::LogDispatch
   is a Log::Report::Dispatcher
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch::File;
  dispatcher Log::Dispatch::File =&gt; 'logger', accept =&gt; 'NOTICE-',
    filename =&gt; 'logfile', to_level =&gt; [ 'ALERT-' =&gt; 'err' ];
  # disable default dispatcher
  dispatcher close =&gt; 'logger';</code></pre><h2>DESCRIPTION</h2>
<p>This dispatchers produces output to and &quot;Log::Dispatch&quot; back-end. (which will NOT be automatically installed for you).</p>
<p>The REASON for a message often uses names which are quite similar to the log-levels used by Log::Dispatch. However: they have a different approach. The REASON of Log::Report limits the responsibility of the programmer to indicate the cause of the message: whether it was able to handle a certain situation. The Log::Dispatch levels are there for the user's of the program. However: the programmer does not known anything about the application (in the general case). This is cause of much of the trickery in Perl programs.</p>
<p>The default translation table is list below. You can change the mapping using new(to_level). See example in SYNOPSIS.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Dispatcher.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Dispatcher.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$class-&gt;<b>new</b>($type, $name, %options)</dt> 
<dd>The Log::Dispatch infrastructure has quite a large number of output TYPEs, each extending the Log::Dispatch::Output base-class. You do not create these objects yourself: Log::Report is doing it for you. <p>The Log::Dispatch back-ends are very careful with validating their parameters, so you will need to restrict the options to what is supported for the specific back-end. See their respective manual-pages. The errors produced by the back-ends quite horrible and untranslated, sorry. Improves base, see &quot;Constructors&quot; in Log::Report::Dispatcher</p>  <pre> -Option       --Defined in             --Default
  accept         Log::Report::Dispatcher  depend on mode
  callbacks                               []
  charset        Log::Report::Dispatcher  undef
  format_reason  Log::Report::Dispatcher  'LOWERCASE'
  locale         Log::Report::Dispatcher  &lt;system locale&gt;
  max_level                               undef
  min_level                               debug
  mode           Log::Report::Dispatcher  'NORMAL'
  to_level                                []
    </pre> </dd>
</dl> <dl> 
<dt>accept =&gt; $reasons|\@reasons</dt> 
 
<dt>callbacks =&gt; CODE|\@CODE</dt> 
<dd>See Log::Dispatch::Output.</dd> 
<dt>charset =&gt; CHARSET</dt> 
 
<dt>format_reason =&gt; 'UPPERCASE'|'LOWERCASE'|'UCFIRST'|'IGNORE'|CODE</dt> 
 
<dt>locale =&gt; LOCALE</dt> 
 
<dt>max_level =&gt; $level</dt> 
<dd>Like &quot;min_level&quot;.</dd> 
<dt>min_level =&gt; $level</dt> 
<dd>Restrict the messages which are passed through based on the $level, so after the reason got translated into a Log::Dispatch compatible LEVEL. The default will use Log::Report restrictions only.</dd> 
<dt>mode =&gt; 'NORMAL'|'VERBOSE'|'ASSERT'|'DEBUG'|0..3</dt> 
 
<dt>to_level =&gt; \@PAIRS</dt> 
<dd>See <b>reasonToLevel()</b>.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$obj-&gt;<b>backend</b>()</dt> 
<dd>Returns the Log::Dispatch::Output object which is used for logging.</dd> 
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
<dt>$obj-&gt;<b>reasonToLevel</b>($reason)</dt> 
<dd>Returns a level which is understood by Log::Dispatch, based on a translation table. This can be changed with new(to_level).</dd> 
<dt>$obj-&gt;<b>skipStack</b>()</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$any-&gt;<b>stackTraceLine</b>(%options)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>translate</b>(\%options, $reason, $message)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Log::Report::Dispatcher.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Log::Dispatch level '$level' not understood</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
