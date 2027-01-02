---
title: "Signal::Mask(3)"
name: "signal-mask"
section: "3"
letter: "s"
url: "/docs/linux/man/3-signal-mask/"
description: "Signal::Mask – Signal masks made easy"
---

<p>Signal::Mask – Signal masks made easy</p> <h2>VERSION</h2>
<p>version 0.009</p> <h2>SYNOPSIS</h2>
<pre><code> use Signal::Mask;
 
 {
     local $Signal::Mask{INT} = 1;
     do_something();
 }
 #signal delivery gets postponed until now</code></pre><h2>DESCRIPTION</h2>
<p>Signal::Mask is an abstraction around your process or thread signal mask. It is used to fetch and/or change the signal mask of the calling process or thread. The signal mask is the set of signals whose delivery is currently blocked for the caller. It is available as the global hash %Signal::Mask.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
