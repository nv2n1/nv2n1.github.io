---
title: "Log::Contextual::Easy::Package(3)"
name: "log-contextual-easy-package"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-contextual-easy-package/"
description: "Log::Contextual::Easy::Package – Import all logging methods with WarnLogger as default package logger"
---

<p>Log::Contextual::Easy::Package – Import all logging methods with WarnLogger as default package logger</p> <h2>VERSION</h2>
<p>version 0.009001</p> <h2>SYNOPSIS</h2>
<p>In your module:</p><pre><code>  package My::Module;
  use Log::Contextual::Easy::Package;
  log_debug { "your message" };
  Dlog_trace { $_ } @vars;</code></pre><p>In your program:</p><pre><code>  use My::Module;
  # enable warnings
  $ENV{MY_MODULE_UPTO}="TRACE";
  # or use a specific logger with set_logger / with_logger</code></pre><h2>DESCRIPTION</h2>
<p>By default, this module enables a Log::Contextual::WarnLogger with &quot;env_prefix&quot; based on the module's name that uses Log::Contextual::Easy. The logging levels are set to &quot;trace&quot; &quot;debug&quot;, &quot;info&quot;, &quot;warn&quot;, &quot;error&quot;, and &quot;fatal&quot; (in this order) and all logging functions (log_..., &quot;logS_...&quot;, &quot;Dlog_...&quot;, and &quot;Dlog...&quot;) are exported.</p>
<p>For what &quot;::Package&quot; implies, see &quot;-package_logger&quot; in Log::Contextual.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Log::Contextual::Easy::Default</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/haarg/Log-Contextual/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
