---
title: "Dancer::Session::YAML(3)"
name: "dancer-session-yaml"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-session-yaml/"
description: "Dancer::Session::YAML – YAML-file-based session backend for Dancer"
---

<p>Dancer::Session::YAML – YAML-file-based session backend for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This module implements a session engine based on YAML files. Session are stored in a <i>session_dir</i> as YAML files. The idea behind this module was to provide a transparent session storage for the developer.</p>
<p>This backend is intended to be used in development environments, when looking inside a session can be useful.</p>
<p>It's not recommended to use this session engine in production environments.</p> <h2>CONFIGURATION</h2>
<p>The setting <b>session</b> should be set to &quot;YAML&quot; in order to use this session engine in a Dancer application.</p>
<p>Files will be stored to the value of the setting &quot;session_dir&quot;, whose default value is &quot;appdir/sessions&quot;.</p>
<p>Here is an example configuration that use this session engine and stores session files in /tmp/dancer-sessions</p>

<pre>    session: &quot;YAML&quot;
    session_dir: &quot;/tmp/dancer-sessions&quot;
</pre> <h2>METHODS</h2> <h3>reset</h3>
<p>To avoid checking if the sessions directory exists every time a new session is created, this module maintains a cache of session directories it has already created. &quot;reset&quot; wipes this cache out, forcing a test for existence of the sessions directory next time a session is created. It takes no argument.</p>
<p>This is particularly useful if you want to remove the sessions directory on the system where your app is running, but you want this session engine to continue to work without having to restart your application.</p> <h2>DEPENDENCY</h2>
<p>This module depends on YAML.</p> <h2>AUTHOR</h2>
<p>This module has been written by Alexis Sukrieh, see the AUTHORS file for details.</p> <h2>SEE ALSO</h2>
<p>See Dancer::Session for details about session usage in route handlers.</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2009 Alexis Sukrieh &lt;sukria@sukria.net&gt;</p> <h2>LICENSE</h2>
<p>This module is free software and is released under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
