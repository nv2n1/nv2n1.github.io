---
title: "Compiler::Lexer::Token(3)"
name: "compiler-lexer-token"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compiler-lexer-token/"
description: "Compiler::Lexer::Token – Token object for Compiler::Lexer"
---

<p>Compiler::Lexer::Token – Token object for Compiler::Lexer</p> <h2>SYNOPSIS</h2>
<p>Compiler::Lexer::Token includes the following members.</p><dl> 
<dt>stype</dt> 
<dd>constant of Compiler::Lexer::SyntaxType</dd> 
<dt>type</dt> 
<dd>constant of Compiler::Lexer::TokenType</dd> 
<dt>kind</dt> 
<dd>constant of Compiler::Lexer::Kind</dd> 
<dt>name</dt> 
<dd>name of Compiler::Lexer::TokenType</dd> 
<dt>data</dt> 
<dd>raw data</dd> 
<dt>has_warnings</dt> 
<dd>flag of whether unknown keyword or not</dd>
</dl><h2>METHODS</h2>
<p>support simple get/set accessors like Class::Accessor::Fast</p>
<p>example:</p>

<pre>  my $type = $token-&gt;type;                            # get accessor
  $token-&gt;type(Compiler::Lexer::TokenType::T_RegExp); # set accessor
</pre> <h2>AUTHOR</h2>
<p>Masaaki Goshima (goccy) &lt;goccy(at)cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2013, Masaaki Goshima (goccy). All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
