---
title: "Log::Report::Exception(3)"
name: "log-report-exception"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-exception/"
description: "Log::Report::Exception – a single generated event"
---

<p>Log::Report::Exception – a single generated event</p> <h2>SYNOPSIS</h2>
<pre><code>  # created within a try block
  try { error "help!" };
  my $exception = $@-&gt;wasFatal;
  $exception-&gt;throw if $exception;
  $@-&gt;reportFatal;  # combination of above two lines
  my $message = $exception-&gt;message;   # the Log::Report::Message
  if($message-&gt;taggedWith('die')) ...
  if($exception-&gt;taggedWith('die')) ...   # same
  if($@-&gt;wasFatal(tag =&gt; 'die')) ... # same</code></pre><h2>DESCRIPTION</h2>
<p>In Log::Report, exceptions are not as extended as available in languages as Java: you do not create classes for them. The only thing an exception object does, is capture some information about an (untranslated) report.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>Produces &quot;reason: message&quot; via <b>toString()</b>.</dd> 
<dt>overload: <b>bool</b> boolean condition</dt> 
<dd>Always returns &quot;true&quot;: the exception object exists.</dd>
</dl> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a new exception object, which is basically a &quot;message&quot; which was produced for a &quot;reason&quot;.  <pre> -Option     --Default
  message      &lt;required&gt;
  reason       &lt;required&gt;
  report_opts  +{ }
    </pre> </dd>
</dl> <dl> 
<dt>message =&gt; Log::Report::Message</dt> 
 
<dt>reason =&gt; $reason</dt> 
 
<dt>report_opts =&gt; \%opts</dt> 

</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>isFatal</b>()</dt> 
<dd>Returns whether this exception has a severity which makes it fatal when thrown. [1.34] This can have been overruled with the &quot;is_fatal&quot; attribute. See <b>Log::Report::Util::is_fatal()</b>. <p>» example:</p>  <pre>  if($ex-&gt;isFatal) { $ex-&gt;throw(reason =&gt; 'ALERT') }
  else { $ex-&gt;throw }
    </pre> </dd> 
<dt>$obj-&gt;<b>message</b>( [$message] )</dt> 
<dd>Change the $message of the exception, must be a Log::Report::Message object. <p>When you use a &quot;Log::Report::Message&quot; object, you will get a new one returned. Therefore, if you want to modify the message in an exception, you have to re-assign the result of the modification.</p> <p>» example:</p>  <pre>  $e-&gt;message-&gt;concat('!!')); # will not work!
  $e-&gt;message($e-&gt;message-&gt;concat('!!'));
  $e-&gt;message(__x&quot;some message {xyz}&quot;, xyz =&gt; $xyz);
    </pre> </dd> 
<dt>$obj-&gt;<b>reason</b>( [$reason] )</dt> 
 
<dt>$obj-&gt;<b>report_opts</b>()</dt> 

</dl> <h3>Processing</h3>
<dl> 
<dt>$obj-&gt;<b>inClass</b>($tag|Regexp)</dt> 
<dd>Deprecated name for <b>taggedWith()</b>.</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>The default filehandle is STDOUT. <p>» example:</p>  <pre>  print $exception;  # via overloading
  $exception-&gt;print; # OO style
    </pre> </dd> 
<dt>$obj-&gt;<b>taggedWith</b>($tag|Regexp)</dt> 
<dd>[1.44] Check whether any of the classes listed in the message match $tag (string) or the Regexp. This uses <b>Log::Report::Message::taggedWith()</b>.</dd> 
<dt>$obj-&gt;<b>throw</b>(%options)</dt> 
<dd>Insert the message contained in the exception into the currently defined dispatchers. The &quot;throw&quot; as method name is commonly known exception related terminology for &quot;report&quot;. <p>The %options overrule the captured options to <b>Log::Report::report()</b>. This can be used to overrule a destination. Also, the reason can be changed.</p> <p>Returned is the LIST of dispatchers which have accepted the forwarded exception.</p> <p>» example: overrule defaults to report</p>  <pre>  try { report {to =&gt; 'default'}, ERROR =&gt; 'oops!' };
  $@-&gt;reportFatal(to =&gt; 'syslog');
  my ($syslog) = $exception-&gt;throw(to =&gt; 'syslog');
  my @disps = $@-&gt;wasFatal-&gt;throw(reason =&gt; 'WARNING');
    </pre> </dd> 
<dt>$obj-&gt;<b>toHTML</b>( [$locale] )</dt> 
<dd>[1.11] Calls <b>toString()</b> and then escapes HTML volatile characters.</dd> 
<dt>$obj-&gt;<b>toString</b>( [$locale] )</dt> 
<dd>Prints the reason and the message. Differently from <b>throw()</b>, this only represents the textual content: it does not re-cast the exceptions to higher levels. <p>» example: printing exceptions</p>  <pre>  print $_-&gt;toString for $@-&gt;exceptions;
  print $_ for $@-&gt;exceptions;   # via overloading
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: <b>message()</b> of exception expects Log::Report::Message, got $what.</dt> 
<dd>Cast by message()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
