---
title: "Log::ger::Format(3)"
name: "log-ger-format"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-ger-format/"
description: "Log::ger::Format – Use a format plugin"
---

<p>Log::ger::Format – Use a format plugin</p> <h2>VERSION</h2>
<p>version 0.042</p> <h2>SYNOPSIS</h2>
<p>To set for current package only:</p><pre><code> use Log::ger::Format 'Block';</code></pre><p>or:</p><pre><code> use Log::ger::Format;
 Log::ger::Format-&gt;set_for_current_package('Block');</code></pre><p>To set globally:</p><pre><code> use Log::ger::Format;
 Log::ger::Format-&gt;set('Block');</code></pre><h2>DESCRIPTION</h2>
<p>Note: Since format plugins affect log-producing code, the import syntax defaults to setting for current package instead of globally.</p> <h2>SEE ALSO</h2>
<p>Log::ger::Layout</p>
<p>Log::ger::Output</p>
<p>Log::ger::Plugin</p>
<p>Log::ger::Filter</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2020, 2019, 2018, 2017 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
