---
title: "AtteanX::API::Lexer(3)"
name: "atteanx-api-lexer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-api-lexer/"
description: "AtteanX::API::Lexer – Role defining common functionality for lexers."
---

<p>AtteanX::API::Lexer – Role defining common functionality for lexers.</p> <h2>VERSION</h2>
<p>This document describes AtteanX::API::Lexer version 0.035</p> <h2>DESCRIPTION</h2>
<p>The AtteanX::API::Lexer role provides a common interface and implementation for lexer implementations, allowing line-based buffer filling, and consuming of characters, constant strings, and fixed-length buffers.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;file&quot;</dt> 
 
<dt>&quot;linebuffer&quot;</dt> 
 
<dt>&quot;line&quot;</dt> 
 
<dt>&quot;column&quot;</dt> 
 
<dt>&quot;buffer&quot;</dt> 
 
<dt>&quot;start_column&quot;</dt> 
 
<dt>&quot;start_line&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;fill_buffer&quot;</dt> 
<dd>Fills the buffer with a new line from the underlying filehandle.</dd> 
<dt>&quot;check_for_bom&quot;</dt> 
<dd>Remove a BOM character if one appears at the start of the buffer.</dd> 
<dt>get_char_safe( $char )</dt> 
<dd>Consume the single character $char from the buffer. Throw an error if $char is not at the start of the buffer.</dd> 
<dt>get_char( $char )</dt> 
<dd>Consume and return a single character from the buffer.</dd> 
<dt>peek_char( $char )</dt> 
<dd>Return a single character from the start of the buffer.</dd> 
<dt>read_word( $word )</dt> 
<dd>Consume the string $word from the start of the buffer. Throw an error if $word is not at the start of the buffer.</dd> 
<dt>read_length( $length )</dt> 
<dd>Consume and return $length characters from the start of the buffer.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
