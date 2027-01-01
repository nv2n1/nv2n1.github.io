---
title: "Log::Any::Adapter::File(3)"
name: "log-any-adapter-file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-adapter-file/"
description: "Log::Any::Adapter::File – Simple adapter for logging to files"
---

<p>Log::Any::Adapter::File – Simple adapter for logging to files</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Any::Adapter ('File', '/path/to/file.log');
    # or
    use Log::Any::Adapter;
    ...
    Log::Any::Adapter-&gt;set('File', '/path/to/file.log');
    # with minimum level 'warn'
    use Log::Any::Adapter (
        'File', '/path/to/file.log', log_level =&gt; 'warn',
    );</code></pre><h2>DESCRIPTION</h2>
<p>This simple built-in Log::Any adapter logs each message to the specified file, with a datestamp prefix and newline appended. The file is opened for append with autoflush on. If &quot;flock&quot; is available, the handle will be locked when writing.</p>
<p>The &quot;log_level&quot; attribute may be set to define a minimum level to log.</p>
<p>The &quot;binmode&quot; attribute may be set to define a PerlIO layer string to use when opening the file. The default is &quot;:utf8&quot;.</p>
<p>Category is ignored.</p> <h2>SEE ALSO</h2>
<p>Log::Any, Log::Any::Adapter</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
