---
title: "Log::Any::Adapter::Stderr(3)"
name: "log-any-adapter-stderr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-adapter-stderr/"
description: "Log::Any::Adapter::Stderr – Simple adapter for logging to STDERR"
---

<p>Log::Any::Adapter::Stderr – Simple adapter for logging to STDERR</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Any::Adapter ('Stderr');
    # or
    use Log::Any::Adapter;
    ...
    Log::Any::Adapter-&gt;set('Stderr');
    # with minimum level 'warn'
    use Log::Any::Adapter ('Stderr', log_level =&gt; 'warn' );</code></pre><h2>DESCRIPTION</h2>
<p>This simple built-in Log::Any adapter logs each message to STDERR with a newline appended. Category is ignored.</p>
<p>The &quot;log_level&quot; attribute may be set to define a minimum level to log.</p> <h2>SEE ALSO</h2>
<p>Log::Any, Log::Any::Adapter</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
