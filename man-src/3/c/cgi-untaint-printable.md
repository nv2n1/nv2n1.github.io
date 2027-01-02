---
title: "CGI::Untaint::printable(3)"
name: "cgi-untaint-printable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-untaint-printable/"
description: "CGI::Untaint::printable – validate as a printable value"
---

<p>CGI::Untaint::printable – validate as a printable value</p> <h2>SYNOPSIS</h2>
<pre><code>  my $name = $handler-&gt;extract(-as_printable =&gt; 'name');</code></pre><h2>DESCRIPTION</h2>
<p>This Input Handler verifies that it is dealing with an 'printable' string i.e. characters in the range \040-\377 (plus \r and \n).</p>
<p>The empty string is taken to be printable.</p>
<p>This is occasionally a useful 'fallback' pattern, but in general you will want to write your own patterns to be stricter.</p>
