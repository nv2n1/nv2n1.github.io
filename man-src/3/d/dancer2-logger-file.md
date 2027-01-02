---
title: "Dancer2::Logger::File(3)"
name: "dancer2-logger-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-logger-file/"
description: "Dancer2::Logger::File – file-based logging engine for Dancer2"
---

<p>Dancer2::Logger::File – file-based logging engine for Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This is a logging engine that allows you to save your logs to files on disk.</p>
<p>Logs are not automatically rotated. Use a log rotation tool like &quot;logrotate&quot; in &quot;copytruncate&quot; mode.</p> <h2>METHODS</h2> <h3>log($level, $message)</h3>
<p>Writes the log message to the file.</p> <h2>CONFIGURATION</h2>
<p>The setting &quot;logger&quot; should be set to &quot;File&quot; in order to use this logging engine in a Dancer2 application.</p>
<p>The follow attributes are supported:</p>
<ul> <li>&quot;log_dir&quot; <p>Directory path to hold log files.</p> <p>Defaults to <i>logs</i> in the application directory</p> </li> <li>&quot;file_name&quot; <p>The name of the log file.</p> <p>Defaults to the environment name with a <i>.log</i> suffix</p> </li>
</ul>
<p>Here is an example configuration that use this logger and stores logs in <i>/var/log/myapp</i>:</p>

<pre>  logger: &quot;File&quot;
  engines:
    logger:
      File:
        log_dir: &quot;/var/log/myapp&quot;
        file_name: &quot;myapp.log&quot;
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
