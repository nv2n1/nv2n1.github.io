---
title: "Log::Dispatch::Syslog(3)"
name: "log-dispatch-syslog"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-syslog/"
description: "Log::Dispatch::Syslog – Object for logging to system log."
---

<p>Log::Dispatch::Syslog – Object for logging to system log.</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $log = Log::Dispatch-&gt;new(
      outputs =&gt; [
          [
              'Syslog',
              min_level =&gt; 'info',
              ident     =&gt; 'Yadda yadda'
          ]
      ]
  );
  $log-&gt;emerg("Time to die.");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple object for sending messages to the system log (via UNIX syslog calls).</p>
<p>Note that logging may fail if you try to pass UTF-8 characters in the log message. If logging fails and warnings are enabled, the error message will be output using Perl's &quot;warn&quot;.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor takes the following parameters in addition to the standard parameters documented in Log::Dispatch::Output:</p>
<ul> <li>ident ($) <p>This string will be prepended to all messages in the system log. Defaults to $0.</p> </li> <li>logopt ($) <p>A string containing the log options (separated by any separator you like). See the <b><a href="/docs/linux/man/3-openlog/">openlog</a></b>(3) and Sys::Syslog docs for more details. Defaults to ''.</p> </li> <li>facility ($) <p>Specifies what type of program is doing the logging to the system log. Valid options are 'auth', 'authpriv', 'cron', 'daemon', 'kern', 'local0' through 'local7', 'mail, 'news', 'syslog', 'user', 'uucp'. Defaults to 'user'</p> </li> <li>socket ($, \@, or \%) <p>Tells what type of socket to use for sending syslog messages. Valid options are listed in &quot;Sys::Syslog&quot;.</p> <p>If you don't provide this, then we let &quot;Sys::Syslog&quot; simply pick one that works, which is the preferred option, as it makes your code more portable.</p> <p>If you pass an array reference, it is dereferenced and passed to &quot;Sys::Syslog::setlogsock()&quot;.</p> <p>If you pass a hash reference, it is passed to &quot;Sys::Syslog::setlogsock()&quot; as is.</p> </li> <li>lock ($) <p>If this is set to a true value, then the calls to &quot;setlogsock()&quot;, &quot;openlog()&quot;, &quot;syslog()&quot;, and &quot;closelog()&quot; will all be guarded by a thread-locked variable.</p> <p>This is only relevant when running you are using Perl threads in your application. Setting this to a true value will cause the threads and threads::shared modules to be loaded.</p> <p>This defaults to false.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
