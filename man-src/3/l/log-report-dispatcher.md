---
title: "Log::Report::Dispatcher(3)"
name: "log-report-dispatcher"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-dispatcher/"
description: "Log::Report::Dispatcher – manage message dispatching, display or logging"
---

<p>Log::Report::Dispatcher – manage message dispatching, display or logging</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Dispatcher is extended by
   Log::Report::Dispatcher::Callback
   Log::Report::Dispatcher::File
   Log::Report::Dispatcher::Log4perl
   Log::Report::Dispatcher::LogDispatch
   Log::Report::Dispatcher::Perl
   Log::Report::Dispatcher::Syslog
   Log::Report::Dispatcher::Try
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Report;
  # The following will be created for you automatically
  dispatcher 'PERL', 'default', accept =&gt; 'NOTICE-';
  dispatcher close =&gt; 'default';  # after deamonize
  dispatcher 'FILE', 'log',
    mode =&gt; 'DEBUG', to =&gt; '/var/log/mydir/myfile';
  # Full package name is used, same as 'FILE'
  dispatcher Log::Report::Dispatch::File =&gt; 'stderr',
    to =&gt; \*STDERR, accept =&gt; 'NOTICE-';</code></pre><h2>DESCRIPTION</h2>
<p>In Log::Report, dispatchers are used to handle (exception) messages which are created somewhere else. Those message were produced (thrown) by <b>Log::Report::error()</b> and friends.</p>
<p>This base-class handles the creation of dispatchers, plus the common filtering rules. See the &quot;DETAILS&quot; section, below.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>($type, $name, %options)</dt> 
<dd>Create a dispatcher. The $type of back-end to start is required, and listed in the &quot;DESCRIPTION&quot; part of this manual-page. For various external back-ends, special wrappers are created. <p>The $name must be uniquely identifying this dispatcher. When a second dispatcher is created (via <b>Log::Report::dispatcher()</b>) with the name of an existing dispatcher, the existing one will get replaced.</p> <p>All %options which are not consumed by this base constructor are passed to the wrapped back-end. Some of them will check whether all %options are understood, other ignore unknown %options.</p>  <pre> -Option       --Default
  accept         depend on mode
  charset        undef
  format_reason  'LOWERCASE'
  locale         &lt;system locale&gt;
  mode           'NORMAL'
    </pre> </dd>
</dl> <dl> 
<dt>accept =&gt; $reasons|\@reasons</dt> 
<dd>See <b>Log::Report::Util::expand_reasons()</b> for possible values. If the initial mode for this dispatcher does not need verbose or debug information, then those levels will not be accepted. <p>When the mode equals &quot;NORMAL&quot; (the default) then &quot;accept&quot;'s default is &quot;NOTICE- &quot;. In case of &quot;VERBOSE&quot; it will be &quot;INFO- &quot;, &quot;ASSERT&quot; results in &quot;ASSERT- &quot;, and &quot;DEBUG&quot; in &quot;ALL&quot;.</p> </dd> 
<dt>charset =&gt; CHARSET</dt> 
<dd>Convert the messages in the specified character-set (codeset). By default, no conversion will take place, because the right choice cannot be determined automatically.</dd> 
<dt>format_reason =&gt; 'UPPERCASE'|'LOWERCASE'|'UCFIRST'|'IGNORE'|CODE</dt> 
<dd>How to show the reason text which is printed before the message. When a CODE is specified, it will be called with a translated text and the returned text is used.</dd> 
<dt>locale =&gt; LOCALE</dt> 
<dd>Overrules the global locale setting. Can be overruled itself by Log::Report::report(locale).</dd> 
<dt>mode =&gt; 'NORMAL'|'VERBOSE'|'ASSERT'|'DEBUG'|0..3</dt> 
<dd>Possible values are &quot;NORMAL&quot; (or 0 or &quot;undef&quot;), which will not show &quot;INFO&quot; or debug messages, &quot;VERBOSE&quot; (1; shows &quot;INFO&quot; not debug), &quot;ASSERT&quot; (2; only ignores &quot;TRACE&quot; messages), or &quot;DEBUG&quot; (3) which shows everything. See section &quot;Run modes&quot; in Log::Report. <p>You are advised to use the symbolic mode names when the mode is changed within your program: the numerical values are available for smooth Getopt::Long integration.</p> </dd>
</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>isDisabled</b>()</dt> 
 
<dt>$obj-&gt;<b>mode</b>()</dt> 
<dd>Returns the mode in use for the dispatcher as number. See new(mode) and &quot;Run modes&quot; in Log::Report.</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Returns the unique name of this dispatcher.</dd> 
<dt>$obj-&gt;<b>needs</b>( [$reason] )</dt> 
<dd>Returns the list with all REASONS which are needed to fulfill this dispatcher's needs. When disabled, the list is empty, but not forgotten. <p>[0.999] when only one $reason is specified, it is returned if in the list.</p> </dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>The dispatcher type, which is usually the same as the class of this object, but not in case of wrappers like for Log::Dispatch.</dd>
</dl> <h3>Logging</h3>
<dl> 
<dt>$any-&gt;<b>addSkipStack</b>(@CODE)</dt> 
<dd>[1.13] Add one or more &quot;CODE&quot; blocks of caller lines which should not be collected for stack-traces or location display. A &quot;CODE&quot; gets called with an ARRAY of caller information, and returns &quot;true&quot; when that line should get skipped. <p><b>Warning:</b> this logic is applied globally: on all dispatchers.</p> <p>» example:</p> <p>By default, all lines in the Log::Report packages are skipped from display, with a simple &quot;CODE&quot; as this:</p>  <pre>  sub in_lr { $_[0][0] =~ m/^Log\:\:Report(?:\:\:|$)/ }
  Log::Report::Dispatcher-&gt;addSkipStack(\&amp;in_lr);
    </pre> <p>The only parameter to in_lr is the return of <b>caller()</b>. The first element of that ARRAY is the package name of a stack line.</p> </dd> 
<dt>$obj-&gt;<b>close</b>()</dt> 
<dd>Terminate this dispatcher activities. The dispatcher gets disabled, to avoid the case it accidentally gets used. Returns &quot;undef&quot; (&quot;false&quot;) if the dispatcher was already closed.</dd> 
<dt>$any-&gt;<b>collectLocation</b>()</dt> 
<dd>Collect the information to be displayed as line where the error occurred.</dd> 
<dt>$any-&gt;<b>collectStack</b>( [$maxdepth] )</dt> 
<dd>Returns an ARRAY of ARRAYs with text, filename, line-number.</dd> 
<dt>$obj-&gt;<b>log</b>(\%options, $reason, $message, $domain)</dt> 
<dd>This method is called by <b>Log::Report::report()</b> and should not be called directly. Internally, it will call <b>translate()</b>, which does most of the work.</dd> 
<dt>$obj-&gt;<b>skipStack</b>()</dt> 
<dd>[1.13] Returns the number of nestings in the stack which should be skipped to get outside the Log::Report (and related) modules. The end-user does not want to see those internals in stack-traces.</dd> 
<dt>$any-&gt;<b>stackTraceLine</b>(%options)</dt> 
<dd>   <pre> -Option    --Default
  abstract    1
  call        &lt;required&gt;
  filename    &lt;required&gt;
  linenr      &lt;required&gt;
  max_line    undef
  max_params  8
  package     &lt;required&gt;
  params      &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>abstract =&gt; INTEGER</dt> 
<dd>The higher the abstraction value, the less details are given about the caller. The minimum abstraction is specified, and then increased internally to make the line fit within the &quot;max_line&quot; margin.</dd> 
<dt>call =&gt; STRING</dt> 
 
<dt>filename =&gt; STRING</dt> 
 
<dt>linenr =&gt; INTEGER</dt> 
 
<dt>max_line =&gt; INTEGER</dt> 
 
<dt>max_params =&gt; INTEGER</dt> 
 
<dt>package =&gt; CLASS</dt> 
 
<dt>params =&gt; ARRAY</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>translate</b>(\%options, $reason, $message)</dt> 
<dd>See &quot;Processing the message&quot;, which describes the actions taken by this method. A string is returned, which ends on a new-line, and may be multi-line (in case a stack trace is produced).</dd>
</dl> <h2>DETAILS</h2> <h3>Available back-ends</h3>
<p>When a dispatcher is created (via <b>new()</b> or <b>Log::Report::dispatcher()</b>), you must specify the TYPE of the dispatcher. This can either be a class name, which extends a Log::Report::Dispatcher, or a pre-defined abbreviation of a class name.</p>
<p>Implemented are:</p>
<dl> 
<dt>Log::Report::Dispatcher::Perl (abbreviation 'PERL')</dt> 
<dd>Use Perl's own print(), warn() and die() to ventilate reports. This is the default dispatcher.</dd> 
<dt>Log::Report::Dispatcher::File (abbreviation 'FILE')</dt> 
<dd>Logs the message into a file, which can either be opened by the class or be opened before the dispatcher is created.</dd> 
<dt>Log::Report::Dispatcher::Syslog (abbreviation 'SYSLOG')</dt> 
<dd>Send messages into the system's syslog infrastructure, using Sys::Syslog.</dd> 
<dt>Log::Report::Dispatcher::Callback (abbreviation 'CALLBACK')</dt> 
<dd>Calls any CODE reference on receipt of each selected message, for instance to send important message as email or SMS.</dd> 
<dt>&quot;Log::Dispatch::*&quot;</dt> 
<dd>All of the Log::Dispatch::Output extensions can be used directly. The Log::Report::Dispatcher::LogDispatch will wrap around that back-end.</dd> 
<dt>&quot;Log::Log4perl&quot;</dt> 
<dd>Use the Log::Log4perl main object to write to dispatchers. This infrastructure uses a configuration file.</dd> 
<dt>Log::Report::Dispatcher::Try (abbreviation 'TRY')</dt> 
<dd>Used by function <b>Log::Report::try()</b>. It collects the exceptions and can produce them on request.</dd>
</dl> <h3>Processing the message</h3>
<p><i>Addition information</i></p>
<p>The modules which use &quot;Log::Report&quot; will only specify the base of the message string. The base dispatcher and the back-ends will extend this message with additional information:</p>
<dl> 
<dt>. the reason</dt> 
 
<dt>. the filename/line-number where the problem appeared</dt> 
 
<dt>. the filename/line-number where it problem was reported</dt> 
 
<dt>. the error text in $!</dt> 
 
<dt>. a stack-trace</dt> 
 
<dt>. a trailing new-line</dt> 

</dl>
<p>When the message is a translatable object (Log::Report::Message, for instance created with Log::Report::__()), then the added components will get translated as well. Otherwise, all will be in English.</p>
<p>Exactly what will be added depends on the actual mode of the dispatcher (change it with <b>mode()</b>, initiate it with new(mode)).</p>

<pre>                         mode mode mode mode
  REASON   SOURCE   TE!  NORM VERB ASSE DEBUG
  trace    program  ...                 S
  assert   program  ...            SL   SL
  info     program  T..       S    S    S
  notice   program  T..  S    S    S    S
  mistake  user     T..  S    S    S    SL
  warning  program  T..  S    S    SL   SL
  error    user     TE.  S    S    SL   SC
  fault    system   TE!  S    S    SL   SC
  alert    system   T.!  SL   SL   SC   SC
  failure  system   TE!  SL   SL   SC   SC
  panic    program  .E.  SC   SC   SC   SC
  T - usually translated
  E - exception (execution interrupted)
  ! - will include $! text at display
  L - include filename and linenumber
  S - show/print when accepted
  C - stack trace (like Carp::confess())
</pre>
<p><i>Filters</i></p>
<p>With a filter, you can block or modify specific messages before translation. There may be a wish to change the REASON of a report or its content. It is not possible to avoid the exit which is related to the original message, because a module's flow depends on it to happen.</p>
<p>When there are filters defined, they will be called in order of definition. For each of the dispatchers which are called for a certain REASON (which &quot;accept&quot; that REASON), it is checked whether its name is listed for the filter (when no names where specified, then the filter is applied to all dispatchers).</p>
<p>When selected, the filter's CODE reference is called with four arguments: the dispatcher object (a Log::Report::Dispatcher), the HASH-of-OPTIONS passed as optional first argument to <b>Log::Report::report()</b>, the REASON, and the MESSAGE. Returned is the new REASON and MESSAGE. When the returned REASON is &quot;undef&quot;, then the message will be ignored for that dispatcher.</p>
<p>Be warned about processing the MESSAGE: it is a Log::Report::Message object which may have a &quot;prepend&quot; string and &quot;append&quot; string or object. When the call to <b>Log::Report::report()</b> contained multiple comma-separated components, these will already have been joined together using concatenation (see <b>Log::Report::Message::concat()</b>.</p>
<p>» Example: a filter on syslog</p>

<pre>  dispatcher filter =&gt; \&amp;myfilter, 'syslog';
  # ignore all translatable and non-translatable messages containing
  # the word &quot;skip&quot;
  sub myfilter($$$$)
  {   my ($disp, $opts, $reason, $message) = @_;
      return () if $message-&gt;untranslated =~ m/\bskip\b/;
      ($reason, $message);
  }
</pre>
<p>» Example: take all mistakes and warnings serious</p>

<pre>  dispatch filter =&gt; \&amp;take_warns_seriously;
  sub take_warns_seriously($$$$)
  {   my ($disp, $opts, $reason, $message) = @_;
        $reason eq 'MISTAKE' ? (ERROR   =&gt; $message)
      : $reason eq 'WARNING' ? (FAULT   =&gt; $message)
      :                        ($reason =&gt; $message);
  }
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Perl does not support charset $cs</dt> 
<dd>Cast by new()</dd> 
<dt>Alert: cannot use class $backend:\n$@: $!</dt> 
<dd>Cast by new()</dd> 
<dt>Error: illegal format_reason '$format' for dispatcher</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
