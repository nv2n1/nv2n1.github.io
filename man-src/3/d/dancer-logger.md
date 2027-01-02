---
title: "Dancer::Logger(3)"
name: "dancer-logger"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-logger/"
description: "Dancer::Logger – common interface for logging in Dancer"
---

<p>Dancer::Logger – common interface for logging in Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This module is the wrapper that provides support for different logger engines.</p> <h2>USAGE</h2> <h3>Default engine</h3>
<p>The setting <b>logger</b> defines which logger engine to use. If this setting is not set, logging will not be available in the application code.</p>
<p>Dancer comes with the logger engines Dancer::Logger::File and Dancer::Logger::Console, but more are available on the CPAN.</p> <h3>Configuration</h3>
<p>The <b>logger</b> configuration variable tells Dancer which engine to use.</p>
<p>You can change it either in your config.yml file:</p>

<pre>    # logging to console
    logger: &quot;console&quot;
</pre>
<p>Or in the application code:</p>

<pre>    # logging to file 
    set logger =&gt; 'file';
</pre>
<p>The log format can also be configured, please see &quot;logger_format&quot; in Dancer::Logger::Abstract for details.</p> <h3>Auto-serializing</h3>
<p>The loggers allow auto-serializing of all inputs:</p>

<pre>    debug( 'User credentials: ', \%creds );
</pre>
<p>Will provide you with an output in a single log message of the string and the reference dump.</p> <h2>AUTHORS</h2>
<p>This module has been written by Alexis Sukrieh. See the AUTHORS file that comes with this distribution for details.</p> <h2>LICENSE</h2>
<p>This module is free software and is released under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>See Dancer for details about the complete framework.</p>
<p>You can also search the CPAN for existing engines in the Dancer::Logger namespace : &lt;http://search.cpan.org/search?query=Dancer%3A%3ALogger&gt;.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
