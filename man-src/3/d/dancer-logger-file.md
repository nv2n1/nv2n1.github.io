---
title: "Dancer::Logger::File(3)"
name: "dancer-logger-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-logger-file/"
description: "Dancer::Logger::File – file-based logging engine for Dancer"
---

<p>Dancer::Logger::File – file-based logging engine for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p>  <h2>DESCRIPTION</h2>
<p>This is a file-based logging engine that allows you to save your logs to files on disk.</p> <h2>METHODS</h2> <h3>init</h3>
<p>This method is called when &quot;-&gt;new()&quot; is called. It initializes the log directory, creates if it doesn't already exist and opens the designated log file.</p> <h3>logdir</h3>
<p>Returns the log directory, decided by &quot;logs&quot; either in &quot;appdir&quot; setting. It's also possible to specify a logs directory with the log_path option.</p>

<pre>  setting log_path =&gt; $dir;
</pre> <h3>_log</h3>
<p>Writes the log message to the file.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
