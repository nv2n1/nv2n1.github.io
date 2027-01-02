---
title: "AtteanX::Parser::Turtle::Token(3)"
name: "atteanx-parser-turtle-token"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-turtle-token/"
description: "AtteanX::Parser::Turtle::Token – Token objects used for parsing of Turtle"
---

<p>AtteanX::Parser::Turtle::Token – Token objects used for parsing of Turtle</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::Turtle::Token version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $term = Attean::Blank-&gt;new('b1');
  $term-&gt;ntriples_string; # _:b1</code></pre><h2>DESCRIPTION</h2>
<p>The AtteanX::Parser::Turtle::Token class represents tokens produced and used during parsing of Turtle.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;type&quot;</dt> 
<dd>An integer indicating the token type, defined in AtteanX::Parser::Turtle::Constants</dd> 
<dt>&quot;start_line&quot;</dt> 
<dd>The line number in the source text that this token begins on.</dd> 
<dt>&quot;start_column&quot;</dt> 
<dd>The column number in the source text that this token begins on.</dd> 
<dt>&quot;line&quot;</dt> 
<dd>The line number in the source text that this token ends on.</dd> 
<dt>&quot;column&quot;</dt> 
<dd>The column number in the source text that this token ends on.</dd> 
<dt>&quot;args&quot;</dt> 
<dd>An array of values associated with the token (e.g. the integer value of an INT token).</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;value&quot;</dt> 
<dd>Returns the token value.</dd> 
<dt>&quot;fast_constructor ( $type, $start_line, $start_col, $line, $col, \@args )&quot;</dt> 
<dd>Returns a new token object.</dd> 
<dt>token_as_string()</dt> 
<dd>Returns a string version of the token (without escaping).</dd> 
<dt>is_string()</dt> 
<dd>Returns true if the token is one of the quoted string types (STRING1D, STRING3D, STRING1S, or STRING3S), false otherwise.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a string description of the token including the token type and any associated values.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
