---
title: "Log::Report::Dispatcher::Callback(3)"
name: "log-report-dispatcher-callback"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-dispatcher-callback/"
description: "Log::Report::Dispatcher::Callback – call a code-ref for each log-line"
---

<p>Log::Report::Dispatcher::Callback – call a code-ref for each log-line</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Dispatcher::Callback
   is a Log::Report::Dispatcher
</pre> <h2>SYNOPSIS</h2>
<pre><code>  sub cb($$$)
  {   my ($disp, $options, $reason, $message) = @_;
      ...
  }
  dispatcher Log::Report::Dispatcher::Callback =&gt; 'cb',
        callback =&gt; \&amp;cb;
  dispatcher CALLBACK =&gt; 'cb',   # same
        callback =&gt; \&amp;cb;</code></pre><h2>DESCRIPTION</h2>
<p>This basic file logger accepts a callback, which is called for each message which is to be logged. When you need complex things, you may best make your own extension to Log::Report::Dispatcher, but for simple things this will do.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Dispatcher.</p>
<p>» Example</p>

<pre>  sub send_mail($$$)
  {   my ($disp, $options, $reason, $message) = @_;
      my $msg = Mail::Send-&gt;new(Subject =&gt; $reason, To =&gt; 'admin@localhost');
      my $fh  = $msg-&gt;open('sendmail');
      print $fh $disp-&gt;translate($reason, $message);
      close $fh;
  }
  dispatcher CALLBACK =&gt; 'mail', callback =&gt; \&amp;send_mail;
</pre> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Dispatcher.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$class-&gt;<b>new</b>($type, $name, %options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Log::Report::Dispatcher  <pre> -Option       --Defined in             --Default
  accept         Log::Report::Dispatcher  depend on mode
  callback                                &lt;required&gt;
  charset        Log::Report::Dispatcher  undef
  format_reason  Log::Report::Dispatcher  'LOWERCASE'
  locale         Log::Report::Dispatcher  &lt;system locale&gt;
  mode           Log::Report::Dispatcher  'NORMAL'
    </pre> </dd>
</dl> <dl> 
<dt>accept =&gt; $reasons|\@reasons</dt> 
 
<dt>callback =&gt; CODE</dt> 
<dd>Your &quot;callback&quot; is called with five parameters: this dispatcher object, the options, a reason and a message. The &quot;options&quot; are the first parameter of <b>Log::Report::report()</b> (read over there). The &quot;reason&quot; is a capitized string like &quot;ERROR&quot;. Then, the &quot;message&quot; (is a Log::Report::Message). Finally the text-domain of the message.</dd> 
<dt>charset =&gt; CHARSET</dt> 
 
<dt>format_reason =&gt; 'UPPERCASE'|'LOWERCASE'|'UCFIRST'|'IGNORE'|CODE</dt> 
 
<dt>locale =&gt; LOCALE</dt> 
 
<dt>mode =&gt; 'NORMAL'|'VERBOSE'|'ASSERT'|'DEBUG'|0..3</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$obj-&gt;<b>callback</b>()</dt> 
<dd>Returns the code reference which will handle each logged message.</dd> 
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
<dt>$obj-&gt;<b>skipStack</b>()</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$any-&gt;<b>stackTraceLine</b>(%options)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>translate</b>(\%options, $reason, $message)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Log::Report::Dispatcher.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: dispatcher $name needs a 'callback'</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
