---
title: "Log::Report::Dispatcher::Try(3)"
name: "log-report-dispatcher-try"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-dispatcher-try/"
description: "Log::Report::Dispatcher::Try – capture all reports as exceptions"
---

<p>Log::Report::Dispatcher::Try – capture all reports as exceptions</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Dispatcher::Try
   is a Log::Report::Dispatcher
</pre> <h2>SYNOPSIS</h2>
<pre><code>  try { ... };       # mind the ';' !!
  if($@) {           # signals something went wrong
  if(try {...}) {    # block ended normally
  my $x = try { read_temperature() };
  my @x = try { read_lines_from_file() };
  try { ... }        # no comma!!
     mode =&gt; 'DEBUG', accept =&gt; 'ERROR-';
  try sub { ... },   # with comma
     mode =&gt; 'DEBUG', accept =&gt; 'ALL';
  try \&amp;myhandler, accept =&gt; 'ERROR-';
  try { ... } hide =&gt; 'TRACE';
  print ref $@;      # Log::Report::Dispatcher::Try
  $@-&gt;reportFatal;   # re-dispatch result of try block
  $@-&gt;reportAll;     # ... also warnings etc
  if($@) {...}       # if errors
  if($@-&gt;failed) {   # same       # }
  if($@-&gt;success) {  # no errors  # }
  try { # something causes an error report, which is caught
        failure 'no network';
      };
  $@-&gt;reportFatal(to =&gt; 'syslog');  # overrule destination
  print $@-&gt;exceptions; # no re-cast, just print</code></pre><h2>DESCRIPTION</h2>
<p>The <b>try</b> works like Perl's build-in eval(), but implements real exception handling which Perl core lacks.</p>
<p>The <b>Log::Report::try()</b> function creates this &quot;::Try&quot; dispatcher object with name 'try'. After the try() is over, you can find the object in $@. The $@ as &quot;::Try&quot; object behaves exactly as the $@ produced by &quot;eval&quot;, but has many added features.</p>
<p>The try() function catches fatal errors happening inside the BLOCK (CODE reference which is just following the function name) into the &quot;::Try&quot; object $@. The errors are not automatically progressed to active dispatchers. However, non-fatal exceptions (like info or notice) are also collected (unless not accepted, see new(accept), but also immediately passed to the active dispatchers (unless the reason is hidden, see new(hide))</p>
<p>After the try() has run, you can introspect the collected exceptions. Typically, you use <b>wasFatal()</b> to get the exception which terminated the run of the BLOCK.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Dispatcher.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringify</dt> 
<dd>When $@ is used the traditional way, it is checked to have a string content. In this case, stringify into the fatal error or nothing.</dd> 
<dt>overload: <b>bool</b> boolean</dt> 
<dd>Returns &quot;true&quot; if the previous try block did produce a terminal error. This &quot;try&quot; object is assigned to $@, and the usual perl syntax is &quot;if($@) {...error-handler...}&quot;.</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Dispatcher.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$class-&gt;<b>new</b>($type, $name, %options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Log::Report::Dispatcher  <pre> -Option       --Defined in             --Default
  accept         Log::Report::Dispatcher  depend on mode
  charset        Log::Report::Dispatcher  undef
  died                                    undef
  exceptions                              []
  format_reason  Log::Report::Dispatcher  'LOWERCASE'
  hide                                    'NONE'
  locale         Log::Report::Dispatcher  &lt;system locale&gt;
  mode           Log::Report::Dispatcher  'NORMAL'
  on_die                                  'ERROR'
    </pre> </dd>
</dl> <dl> 
<dt>accept =&gt; $reasons|\@reasons</dt> 
 
<dt>charset =&gt; CHARSET</dt> 
 
<dt>died =&gt; $text</dt> 
<dd>The exit string or object ($@) of the eval'ed block, in its unprocessed state.</dd> 
<dt>exceptions =&gt; \@objects</dt> 
<dd>ARRAY of Log::Report::Exception objects.</dd> 
<dt>format_reason =&gt; 'UPPERCASE'|'LOWERCASE'|'UCFIRST'|'IGNORE'|CODE</dt> 
 
<dt>hide =&gt; $reasons|\@reasons|'ALL'|'NONE'</dt> 
<dd>[1.09] see <b>hide()</b></dd> 
<dt>locale =&gt; LOCALE</dt> 
 
<dt>mode =&gt; 'NORMAL'|'VERBOSE'|'ASSERT'|'DEBUG'|0..3</dt> 
 
<dt>on_die =&gt; 'ERROR'|'PANIC'</dt> 
<dd>When code which runs in this block exits with a <b>die()</b>, it will get translated into a Log::Report::Exception using <b>Log::Report::Die::die_decode()</b>. How serious are we about these errors?</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$obj-&gt;<b>die2reason</b>()</dt> 
<dd>Returns the value of new(on_die).</dd> 
<dt>$obj-&gt;<b>died</b>( [$text] )</dt> 
<dd>The exit $text or object ($@) of the eval'ed block, in its unprocessed state. They will always return &quot;true&quot; when they where deadly, and it always stringifies into something useful.</dd> 
<dt>$obj-&gt;<b>exceptions</b>()</dt> 
<dd>Returns all collected Log::Report::Exception objects. The last of them may be a fatal one. The other are non-fatal.</dd> 
<dt>$obj-&gt;<b>hide</b>(@reasons)</dt> 
<dd>[1.09] By default, the try will only catch messages which stop the execution of the block (errors etc, internally a 'die'). Other messages are passed to the parent dispatchers. <p>This option gives the opportunity to stop, for instance, trace messages. Those messages are still collected inside the try object (unless excluded by new(accept)), so may get passed-on later via <b>reportAll()</b> if you like.</p> <p>Be warned: Using this method will reset the whole 'hide' configuration: it's a <i>set</i> not an <i>add</i>.</p> <p>» example: change the setting of the running block</p>  <pre>  my $parent_try = dispatcher 'active-try';
  $parent_try-&gt;hide('ALL');
    </pre> </dd> 
<dt>$obj-&gt;<b>hides</b>($reason)</dt> 
<dd>Check whether the try stops message which were produced for $reason.</dd> 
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
<dt>$obj-&gt;<b>log</b>($opts, $reason, $message)</dt> 
<dd>Other dispatchers translate the message here, and make it leave the program. However, messages in a &quot;try&quot; block are only captured in an intermediate layer: they may never be presented to an end-users. And for sure, we do not know the language yet. <p>The $message is either a STRING or a Log::Report::Message. Improves base, see &quot;Logging&quot; in Log::Report::Dispatcher</p> </dd> 
<dt>$obj-&gt;<b>reportAll</b>(%options)</dt> 
<dd>Re-cast the messages in all collect exceptions into the defined dispatchers, which were disabled during the try block. The %options will end-up as HASH of %options to <b>Log::Report::report()</b>; see <b>Log::Report::Exception::throw()</b> which does the job.</dd> 
<dt>$obj-&gt;<b>reportFatal</b>(%options)</dt> 
<dd>Re-cast only the fatal message to the defined dispatchers. If the block was left without problems, then nothing will be done. The %options will end-up as HASH of %options to <b>Log::Report::report()</b>; see <b>Log::Report::Exception::throw()</b> which does the job.</dd> 
<dt>$obj-&gt;<b>skipStack</b>()</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$any-&gt;<b>stackTraceLine</b>(%options)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>translate</b>(\%options, $reason, $message)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd>
</dl> <h3>Status</h3>
<dl> 
<dt>$obj-&gt;<b>failed</b>()</dt> 
<dd>Returns &quot;true&quot; if the block was left with an fatal message.</dd> 
<dt>$obj-&gt;<b>showStatus</b>()</dt> 
<dd>If this object is kept in $@, and someone uses this as string, we want to show the fatal error message. <p>The message is not very informative for the good cause: we do not want people to simply print the $@, but wish for a re-cast of the message using <b>reportAll()</b> or <b>reportFatal()</b>.</p> </dd> 
<dt>$obj-&gt;<b>success</b>()</dt> 
<dd>Returns &quot;true&quot; if the block exited normally.</dd> 
<dt>$obj-&gt;<b>wasFatal</b>(%options)</dt> 
<dd>Returns the Log::Report::Exception which caused the &quot;try&quot; block to die, otherwise an empty LIST (&quot;undef&quot;).  <pre> -Option--Default
  class   undef
  tag     undef
    </pre> </dd>
</dl> <dl> 
<dt>class =&gt; $class|REGEX</dt> 
<dd>Deprecated alternative for &quot;tag&quot;.</dd> 
<dt>tag =&gt; $tag|REGEX</dt> 
<dd>[1.44] Only return the exception if it was fatal, and in the same time in the specified $tag (as string) or matches the REGEX. See <b>Log::Report::Message::taggedWith()</b></dd>
</dl>  <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Log::Report::Dispatcher.</p> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
