---
title: "Log::ger::Output(3)"
name: "log-ger-output"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-ger-output/"
description: "Log::ger::Output – Set logging output"
---

<p>Log::ger::Output – Set logging output</p> <h2>VERSION</h2>
<p>version 0.042</p> <h2>SYNOPSIS</h2>
<p>To set globally:</p><pre><code> use Log::ger::Output;
 Log::ger::Output-&gt;set(Screen =&gt; (
     use_color =&gt; 1,
     ...
 );</code></pre><p>or:</p><pre><code> use Log::ger::Output 'Screen', (
     use_color=&gt;1,
     ...
 );</code></pre><p>To set for current package only:</p><pre><code> use Log::ger::Output;
 Log::ger::Output-&gt;set_for_current_package(Screen =&gt; (
     use_color =&gt; 1,
     ...
 );</code></pre><h2>SEE ALSO</h2>
<p>Log::ger::Format</p>
<p>Log::ger::Layout</p>
<p>Log::ger::Plugin</p>
<p>Log::ger::Filter</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2020, 2019, 2018, 2017 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
