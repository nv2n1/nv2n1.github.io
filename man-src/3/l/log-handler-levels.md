---
title: "Log::Handler::Levels(3)"
name: "log-handler-levels"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-levels/"
description: "Log::Handler::Levels – All levels for Log::Handler."
---

<p>Log::Handler::Levels – All levels for Log::Handler.</p> <h2>DESCRIPTION</h2>
<p>Base class for Log::Handler.</p>
<p>Just for internal usage and documentation.</p> <h2>METHODS</h2> <h3>Default log level</h3>
<dl> 
<dt><b></b><b>debug()</b><b></b></dt> 
 
<dt><b></b><b>info()</b><b></b></dt> 
 
<dt><b></b><b>notice()</b><b></b></dt> 
 
<dt><b></b><b>warning()</b><b></b>, <b></b><b>warn()</b><b></b></dt> 
 
<dt><b></b><b>error()</b><b></b>, <b></b><b>err()</b><b></b></dt> 
 
<dt><b></b><b>critical()</b><b></b>, <b></b><b>crit()</b><b></b></dt> 
 
<dt><b></b><b>alert()</b><b></b></dt> 
 
<dt><b></b><b>emergency()</b><b></b>, <b></b><b>emerg()</b><b></b></dt> 

</dl> <h3>Checking for active levels</h3>
<dl> 
<dt><b></b><b>is_debug()</b><b></b></dt> 
 
<dt><b></b><b>is_info()</b><b></b></dt> 
 
<dt><b></b><b>is_notice()</b><b></b></dt> 
 
<dt><b></b><b>is_warning()</b><b></b>, <b></b><b>is_warn()</b><b></b></dt> 
 
<dt><b></b><b>is_error()</b><b></b>, <b></b><b>is_err()</b><b></b></dt> 
 
<dt><b></b><b>is_critical()</b><b></b>, <b></b><b>is_crit()</b><b></b></dt> 
 
<dt><b></b><b>is_alert()</b><b></b></dt> 
 
<dt><b></b><b>is_emergency()</b><b></b>, <b></b><b>is_emerg()</b><b></b></dt> 

</dl> <h3>Special level</h3>
<dl> 
<dt><b></b><b>fatal()</b><b></b></dt> 
<dd>Alternative for the levels &quot;critical&quot; - &quot;emergency&quot;.</dd> 
<dt><b></b><b>is_fatal()</b><b></b></dt> 
<dd>Check if one of the levels &quot;critical&quot; - &quot;emergency&quot; is active.</dd>
</dl> <h3>Special methods</h3>
<dl> 
<dt><b></b><b>trace()</b><b></b></dt> 
<dd>This method is very useful if you want to add a full backtrace to your message. Maybe you want to intercept unexpected errors and want to know who called &quot;die()&quot;.  <pre>    $SIG{__DIE__} = sub { $log-&gt;trace(emergency =&gt; @_) };
    </pre> <p>By default the backtrace is logged as level &quot;debug&quot;.</p>  <pre>    # would log with the level debug
    $log-&gt;trace('who called who');
    </pre> <p>If you want to log with another level then you can pass the level as first argument:</p>  <pre>    $log-&gt;trace(info =&gt; $message);
    </pre> </dd> 
<dt><b></b><b>dump()</b><b></b></dt> 
<dd>If you want to dump something then you can use &quot;dump()&quot;. The default level is &quot;debug&quot;.  <pre>    my %hash = (foo =&gt; 1, bar =&gt; 2);
    $log-&gt;dump(\%hash);
    </pre> <p>If you want to log with another level then you can pass the level as first argument:</p>  <pre>    $log-&gt;dump($level =&gt; \%hash);
    </pre> </dd> 
<dt><b></b><b>die()</b><b></b></dt> 
<dd>This method logs the message to the output and then call &quot;Carp::croak()&quot; with the level &quot;emergency&quot; by default.  <pre>    $log-&gt;die('an emergency error here');
    </pre> <p>If you want to log with another level, then you can pass the level as first argument:</p>  <pre>    $log-&gt;die(fatal =&gt; 'an emergency error here');
    </pre> </dd> 
<dt><b></b><b>log()</b><b></b></dt> 
<dd>With this method it's possible to log messages with the log level as first argument:  <pre>    $log-&gt;log(info =&gt; 'an info message');
    </pre> <p>Is the same like</p>  <pre>    $log-&gt;info('an info message');
    </pre> <p>and</p>  <pre>    $log-&gt;log('an info message');
    </pre> <p>If you log without a level then the default level is &quot;info&quot;.</p> </dd>
</dl> <h2>PREREQUISITES</h2>
<pre>    Carp
    Data::Dumper
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
