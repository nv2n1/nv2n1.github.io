---
title: "Plack::Middleware::LogDispatch(3)"
name: "plack-middleware-logdispatch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-logdispatch/"
description: "Plack::Middleware::LogDispatch – Uses Log::Dispatch to configure logger"
---

<p>Plack::Middleware::LogDispatch – Uses Log::Dispatch to configure logger</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $logger = Log::Dispatch-&gt;new;
  $logger-&gt;add( Log::Dispatch::File-&gt;new(...) );
  $logger-&gt;add( Log::Dispatch::DesktopNotification-&gt;new(...) );
  builder {
      enable "LogDispatch", logger =&gt; $logger;
      $app;
  }
  # use with Log::Dispatch::Config
  use Log::Dispatch::Config;
  Log::Dispatch::Config-&gt;configure('/path/to/log.conf');
  builder {
      enable "LogDispatch", logger =&gt; Log::Dispatch::Config-&gt;instance;
      ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>LogDispatch is a Plack::Middleware component that allows you to use Log::Dispatch to configure the logging object, &quot;psgix.logger&quot;.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>logger</dt> 
<dd>Log::Dispatch object to send logs to. Required.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Log::Dispatch</p>
<p>Plack::Middleware::Log4perl</p>
