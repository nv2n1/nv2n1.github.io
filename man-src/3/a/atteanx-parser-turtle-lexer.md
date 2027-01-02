---
title: "AtteanX::Parser::Turtle::Lexer(3)"
name: "atteanx-parser-turtle-lexer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-turtle-lexer/"
description: "AtteanX::Parser::Turtle::Lexer – Tokenizer for parsing Turtle, TriG, and N-Triples"
---

<p>AtteanX::Parser::Turtle::Lexer – Tokenizer for parsing Turtle, TriG, and N-Triples</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::Turtle::Lexer version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use AtteanX::Parser::Turtle::Lexer;
 my $l = AtteanX::Parser::Turtle::Lexer-&gt;new( file =&gt; $fh );
 while (my $t = $l-&gt;get_token) {
   ...
 }</code></pre><h2>METHODS</h2>
<dl> 
<dt>&quot;new_token ( $type, $start_line, $start_column, @values )&quot;</dt> 
<dd>Returns a new token with the given type and optional values, capturing the current line and column of the input data.</dd> 
<dt>&quot;get_token&quot;</dt> 
<dd>Returns the next token present in the input.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
