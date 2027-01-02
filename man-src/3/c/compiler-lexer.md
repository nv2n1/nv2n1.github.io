---
title: "Compiler::Lexer(3)"
name: "compiler-lexer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compiler-lexer/"
description: "Compiler::Lexer – Lexical Analyzer for Perl5"
---

<p>Compiler::Lexer – Lexical Analyzer for Perl5</p> <h2>SYNOPSIS</h2>
<pre><code>  use Compiler::Lexer;
  use Data::Dumper;
  my $filename = $ARGV[0];
  open my $fh, '&lt;', $filename or die "Cannot open $filename: $!";
  my $script = do { local $/; &lt;$fh&gt; };
  my $lexer = Compiler::Lexer-&gt;new($filename);
  my $tokens = $lexer-&gt;tokenize($script);
  print Dumper $tokens;
  my $modules = $lexer-&gt;get_used_modules($script);
  print Dumper $modules;</code></pre><h2>METHODS</h2>
<dl> 
<dt>my $lexer = Compiler::Lexer-&gt;new($options);</dt> 
<dd>create new instance. You can create object from $options in hash reference. <p><b>options list</b></p> </dd>
</dl> <dl> 
<dt>filename</dt> 
 
<dt>verbose : includes token of Pod, Comment and WhiteSpace</dt> 

</dl> 
<dl> 
<dt>$lexer-&gt;tokenize($script);</dt> 
<dd>get token objects includes parameter of 'name' or 'type' or 'line' and so on. This method requires perl source code in string.</dd> 
<dt>$lexer-&gt;set_library_path(['path1', 'path2' ...])</dt> 
<dd>set libraries path for reading recursively. Default paths are @INC.</dd> 
<dt>$lexer-&gt;recursive_tokenize($script)</dt> 
<dd>get hash reference like { 'module_nameA' =&gt; [], 'module_nameB' =&gt; [] ... }. This method requires per source code in string.</dd> 
<dt>$lexer-&gt;get_used_modules($script);</dt> 
<dd>get names of used module. This method requires perl source code in string.</dd>
</dl> <h2>AUTHOR</h2>
<p>Masaaki Goshima (goccy) &lt;goccy(at)cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>tokuhirom: Tokuhiro Matsuno</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2013, Masaaki Goshima (goccy). All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
