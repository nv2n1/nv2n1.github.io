---
title: "Log::ger::Layout(3)"
name: "log-ger-layout"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-ger-layout/"
description: "Log::ger::Layout – Use a layout plugin"
---

<p>Log::ger::Layout – Use a layout plugin</p> <h2>VERSION</h2>
<p>version 0.042</p> <h2>SYNOPSIS</h2>
<p>To set globally:</p><pre><code> use Log::ger::Layout;
 Log::ger::Layout-&gt;set('Pattern');</code></pre><p>or:</p><pre><code> use Log::ger::Layout 'Pattern';</code></pre><p>To set for current package only:</p><pre><code> use Log::ger::Layout;
 Log::ger::Layout-&gt;set_for_current_package('Pattern');</code></pre><h2>SEE ALSO</h2>
<p>Log::ger::Output</p>
<p>Log::ger::Plugin</p>
<p>Log::ger::Format</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2020, 2019, 2018, 2017 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
