---
title: "Plack::Middleware::Log4perl(3)"
name: "plack-middleware-log4perl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-log4perl/"
description: "Plack::Middleware::Log4perl – Uses Log::Log4perl to configure logger"
---

<p>Plack::Middleware::Log4perl – Uses Log::Log4perl to configure logger</p> <h2>SYNOPSIS</h2>
<pre><code>  my $app = sub {
      my $env =  shift;
      $env-&gt;{'psgix.logger'}({ level =&gt; 'error', message =&gt; 'Hi' });
      return [
          '200',
          [ 'Content-Type' =&gt; 'text/plain' ],
          [ "Hello World" ],
      ];
  };
  # Use your own Log4perl configuration
  use Log::Log4perl;
  Log::Log4perl::init('/path/to/log4perl.conf');
  builder {
      # tell the logger to log with 'plack' category
      enable "Log4perl", category =&gt; "plack";
      $app;
  }
  # Configure with Log4perl middleware options
  builder {
      enable "Log4perl", category =&gt; "plack", conf =&gt; '/path/to/log4perl.conf';
      $app;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Log4perl is a Plack::Middleware component that allows you to use Log::Log4perl to configure the logging object &quot;psgix.logger&quot; for a given category.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>category</dt> 
<dd>The &quot;log4perl&quot; category to send logs to. Defaults to '' which means it send to the root logger.</dd> 
<dt>conf</dt> 
<dd>The configuration file path (or a scalar ref containing the config string) for Log::Log4perl to automatically configure.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Log::Log4perl</p>
<p>Plack::Middleware::LogDispatch</p>
