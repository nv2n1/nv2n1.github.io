---
title: "Log::Any::Adapter::Null(3)"
name: "log-any-adapter-null"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-adapter-null/"
description: "Log::Any::Adapter::Null – Discards all log messages"
---

<p>Log::Any::Adapter::Null – Discards all log messages</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<pre><code>    Log::Any::Adapter-&gt;set('Null');</code></pre><h2>DESCRIPTION</h2>
<p>This Log::Any adapter discards all log messages and returns false for all detection methods (e.g. is_debug). This is the default adapter when Log::Any is loaded.</p> <h2>SEE ALSO</h2>
<p>Log::Any, Log::Any::Adapter</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
