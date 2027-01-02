---
title: "Dancer2::Session::YAML(3)"
name: "dancer2-session-yaml"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-session-yaml/"
description: "Dancer2::Session::YAML – YAML-file-based session backend for Dancer2"
---

<p>Dancer2::Session::YAML – YAML-file-based session backend for Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This module implements a session engine based on YAML files. Session are stored in a <i>session_dir</i> as YAML files. The idea behind this module was to provide a human-readable session storage for the developer.</p>
<p>This backend is intended to be used in development environments, when digging inside a session can be useful.</p>
<p>This backend can perfectly be used in production environments, but two things should be kept in mind: The content of the session files is in plain text, and the session files should be purged by a CRON job.</p> <h2>CONFIGURATION</h2>
<p>The setting <b>session</b> should be set to &quot;YAML&quot; in order to use this session engine in a Dancer2 application.</p>
<p>Files will be stored to the value of the setting &quot;session_dir&quot;, whose default value is &quot;appdir/sessions&quot;.</p>
<p>Here is an example configuration that use this session engine and stores session files in /tmp/dancer-sessions</p>

<pre>    session: &quot;YAML&quot;
    engines:
      session:
        YAML:
          session_dir: &quot;/tmp/dancer-sessions&quot;
          cookie_duration: 3600    # Default cookie timeout in seconds
</pre> <h2>DEPENDENCY</h2>
<p>This module depends on YAML.</p> <h2>SEE ALSO</h2>
<p>See Dancer2::Core::Session for details about session usage in route handlers.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
