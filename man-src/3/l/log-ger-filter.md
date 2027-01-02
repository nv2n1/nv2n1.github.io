---
title: "Log::ger::Filter(3)"
name: "log-ger-filter"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-ger-filter/"
description: "Log::ger::Filter – Use a filter plugin"
---

<p>Log::ger::Filter – Use a filter plugin</p> <h2>VERSION</h2>
<p>version 0.042</p> <h2>SYNOPSIS</h2>
<p>To set globally:</p><pre><code> use Log::ger::Filter;
 Log::ger::Filter-&gt;set('Code', code =&gt; sub{ ... });</code></pre><p>or:</p><pre><code> use Log::ger::Filter 'Code', (code =&gt; sub { ... });</code></pre><p>To set for current package only:</p><pre><code> use Log::ger::Filter;
 Log::ger::Filter-&gt;set_for_current_package('Code', code =&gt; sub { ... });</code></pre><h2>SEE ALSO</h2>
<p>Log::ger::Output</p>
<p>Log::ger::Plugin</p>
<p>Log::ger::Format</p>
<p>Log::ger::Layout</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2020, 2019, 2018, 2017 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
