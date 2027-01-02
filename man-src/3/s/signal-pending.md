---
title: "Signal::Pending(3)"
name: "signal-pending"
section: "3"
letter: "s"
url: "/docs/linux/man/3-signal-pending/"
description: "Signal::Pending – Signal pending status made easy"
---

<p>Signal::Pending – Signal pending status made easy</p> <h2>VERSION</h2>
<p>version 0.009</p> <h2>SYNOPSIS</h2>
<pre><code> use Signal::Mask;
 use Signal::Pending;
 
 {
     local $Signal::Mask{INT} = 1;
     do {
                 something();
     } while (not $Signal::Pending{INT})
 }
 #signal delivery gets postponed until now</code></pre><h2>DESCRIPTION</h2>
<p>Signal::Pending is an abstraction around your process'/thread's pending signals. It can be used in combination with signal masks to handle signals in a controlled manner. The set of pending signals is available as the global hash %Signal::Pending.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
