---
title: "TOML::Tiny::Grammar(3)"
name: "toml-tiny-grammar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toml-tiny-grammar/"
description: "TOML::Tiny::Grammar – exports regex definitions used to parse TOML source"
---

<p>TOML::Tiny::Grammar – exports regex definitions used to parse TOML source</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  use TOML::Tiny::Grammar;
  if ($src =~ /$MultiLineString/) {
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>Exports various regexex for parsing TOML source.</p> <h2>PATTERNS</h2> <h3>White space and ignorables</h3>
<p><i>$WS</i><i></i></p>
<p><i>$CRLF</i><i></i></p>
<p><i>$EOL</i><i></i></p>
<p><i>$Comment</i><i></i></p> <h3>Keys</h3>
<p><i>$BareKey</i><i></i></p>
<p><i>$QuotedKey</i><i></i></p>
<p><i>$SimpleKey</i><i></i></p>
<p><i>$DottedKey</i><i></i></p>
<p><i>$Key</i><i></i></p> <h3>Values</h3>
<p><i>$Boolean</i><i></i></p>
<p><i>$Escape</i><i></i></p>
<p><i>$StringLiteral</i><i></i></p>
<p><i>$MultiLineStringLiteral</i><i></i></p>
<p><i>$BasicString</i><i></i></p>
<p><i>$MultiLineString</i><i></i></p>
<p><i>$String</i><i></i></p>
<p><i>$Date</i><i></i></p>
<p><i>$Time</i><i></i></p>
<p><i>$DateTime</i><i></i></p>
<p><i>$Hex</i><i></i></p>
<p><i>$Oct</i><i></i></p>
<p><i>$Bin</i><i></i></p>
<p><i>$Dec</i><i></i></p>
<p><i>$Integer</i><i></i></p>
<p><i>$Float</i><i></i></p> <h3>$SpecialFloat</h3> <h2>AUTHOR</h2>
<p>Jeff Ober &lt;sysread@fastmail.fm&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Jeff Ober.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
