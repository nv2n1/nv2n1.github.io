---
title: "CGI::Untaint::integer(3)"
name: "cgi-untaint-integer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-untaint-integer/"
description: "CGI::Untaint::integer – validate an integer"
---

<p>CGI::Untaint::integer – validate an integer</p> <h2>SYNOPSIS</h2>
<pre><code>  my $age = $handler-&gt;extract(-as_integer =&gt; 'age');</code></pre><h2>DESCRIPTION</h2>
<p>This Input Handler verifies that it is dealing with an integer. The integer can be positive or negative, but only in a basic format (i.e. a string of digits). It will not accept exponentials.</p> <h2>AUTHOR</h2>
<p>Tony Bowden, &lt;kasei@tmtm.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Tony Bowden. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
