---
title: "Log::ger::Output::String(3)"
name: "log-ger-output-string"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-ger-output-string/"
description: "Log::ger::Output::String – Set output to a string"
---

<p>Log::ger::Output::String – Set output to a string</p> <h2>VERSION</h2>
<p>version 0.042</p> <h2>SYNOPSIS</h2>
<pre><code> BEGIN { our $str }
 use Log::ger::Output 'String' =&gt; (
     string =&gt; \$str,
     # append_newline =&gt; 0, # default is true, to mimic Log::ger::Output::Screen
 );
 use Log::ger;
 log_warn "warn ...";
 log_error "debug ...";</code></pre><p>$str will contain "warn ...\n".</p><h2>DESCRIPTION</h2>
<p>For testing only.</p> <h2>CONFIGURATION</h2> <h3>string =&gt; scalarref</h3>
<p>Required.</p> <h3>formatter =&gt; coderef</h3>
<p>Optional.</p> <h3>append_newline =&gt; bool (default: 1)</h3> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2020, 2019, 2018, 2017 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
