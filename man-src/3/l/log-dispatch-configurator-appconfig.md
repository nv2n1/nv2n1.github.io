---
title: "Log::Dispatch::Configurator::AppConfig(3)"
name: "log-dispatch-configurator-appconfig"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-configurator-appconfig/"
description: "Log::Dispatch::Configurator::AppConfig – Configurator implementation with AppConfig"
---

<p>Log::Dispatch::Configurator::AppConfig – Configurator implementation with AppConfig</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch::Config;
  use Log::Dispatch::Configurator::AppConfig;
  my $config = Log::Dispatch::Configurator::AppConfig-&gt;new('log.cfg');
  Log::Dispatch::Config-&gt;configure($config);
  # nearby piece of code
  my $log = Log::Dispatch::Config-&gt;instance;</code></pre><h2>DESCRIPTION</h2>
<p>Log::Dispatch::Configurator::AppConfig is an implementation of Log::Dispatch::Configurator using AppConfig format. Here is a sample of config file.</p>

<pre>  dispatchers = file screen
  file.class = Log::Dispatch::File
  file.min_level = debug
  file.filename = /path/to/log
  file.mode = append
  file.format = [%d] [%p] %m at %F line %L%n
  screen.class = Log::Dispatch::Screen
  screen.min_level = info
  screen.stderr = 1
  screen.format = %m
</pre>
<p>You can use ini style grouping.</p>

<pre>  [file]
  class = Log::Dispatch::File
  min_level = debug
  [screen]
  class = Log::Dispatch::Screen
  min_level = info
</pre>
<p>If you use _ (underscore) in dispatcher name, something very <b>bad</b> may happen. It is safe when you avoid doing so.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Log::Dispatch::Config, AppConfig</p>
