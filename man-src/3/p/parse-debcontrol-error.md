---
title: "Parse::DebControl::Error(3)"
name: "parse-debcontrol-error"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-debcontrol-error/"
description: "Parse::DebControl::Error"
---

<h2>NAME Parse::DebControl::Error - Exception classes for Parse::DebControl</h2> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::DebControl::Error;
    throw Parse::DebControl::Error();
    throw Parse::DebControl::Error::Parse( "reason for exception" );
    throw Parse::DebControl::Error::Parse( "reason for exception", $line_number_of_data );
    throw Parse::DebControl::Error::Parse( "reason for exception", $line_number_of_data, $context_line );
    throw Parse::DebControl::Error::IO( "information regarding the error" );</code></pre><h2>COPYRIGHT</h2>
<p>Parse::DebControl is copyright 2003,2004 Jay Bonci &lt;jaybonci@cpan.org&gt;.</p>
<p>Parse::DebControl::Error is copyright 2009 Carl Fürstenberg &lt;azatoth@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
