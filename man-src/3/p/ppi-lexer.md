---
title: "PPI::Lexer(3)"
name: "ppi-lexer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-lexer/"
description: "PPI::Lexer – The PPI Lexer"
---

<p>PPI::Lexer – The PPI Lexer</p> <h2>SYNOPSIS</h2>
<pre><code>  use PPI;
  
  # Create a new Lexer
  my $Lexer = PPI::Lexer-&gt;new;
  
  # Build a PPI::Document object from a Token stream
  my $Tokenizer = PPI::Tokenizer-&gt;load('My/Module.pm');
  my $Document = $Lexer-&gt;lex_tokenizer($Tokenizer);
  
  # Build a PPI::Document object for some raw source
  my $source = "print 'Hello World!'; kill(Humans-&gt;all);";
  $Document = $Lexer-&gt;lex_source($source);
  
  # Build a PPI::Document object for a particular file name
  $Document = $Lexer-&gt;lex_file('My/Module.pm');</code></pre><h2>DESCRIPTION</h2>
<p>The is the PPI Lexer. In the larger scheme of things, its job is to take token streams, in a variety of forms, and &quot;lex&quot; them into nested structures.</p>
<p>Pretty much everything in this module happens behind the scenes at this point. In fact, at the moment you don't really need to instantiate the lexer at all, the three main methods will auto-instantiate themselves a &quot;PPI::Lexer&quot; object as needed.</p>
<p>All methods do a one-shot &quot;lex this and give me a PPI::Document object&quot;.</p>
<p>In fact, if you are reading this, what you <b>probably</b> want to do is to just &quot;load a document&quot;, in which case you can do this in a much more direct and concise manner with one of the following.</p>

<pre>  use PPI;
  
  $Document = PPI::Document-&gt;load( $filename );
  $Document = PPI::Document-&gt;new( $string );
</pre>
<p>See PPI::Document for more details.</p>
<p>For more unusual tasks, by all means forge onwards.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The &quot;new&quot; constructor creates a new &quot;PPI::Lexer&quot; object. The object itself is merely used to hold various buffers and state data during the lexing process, and holds no significant data between -&gt;lex_xxxxx calls.</p>
<p>Returns a new &quot;PPI::Lexer&quot; object</p> <h3>lex_file $filename</h3>
<p>The &quot;lex_file&quot; method takes a filename as argument. It then loads the file, creates a PPI::Tokenizer for the content and lexes the token stream produced by the tokenizer. Basically, a sort of all-in-one method for getting a PPI::Document object from a file name.</p>
<p>Additional arguments are passed to the tokenizer as a hash.</p>
<p>Returns a PPI::Document object, or &quot;undef&quot; on error.</p> <h3>lex_source $string</h3>
<p>The &quot;lex_source&quot; method takes a normal scalar string as argument. It creates a PPI::Tokenizer object for the string, and then lexes the resulting token stream.</p>
<p>Additional arguments are passed to the tokenizer as a hash.</p>
<p>Returns a PPI::Document object, or &quot;undef&quot; on error.</p> <h3>lex_tokenizer $Tokenizer</h3>
<p>The &quot;lex_tokenizer&quot; takes as argument a PPI::Tokenizer object. It lexes the token stream from the tokenizer into a PPI::Document object.</p>
<p>Additional arguments are set on the PPI::Document produced.</p>
<p>Returns a PPI::Document object, or &quot;undef&quot; on error.</p> <h3>errstr</h3>
<p>For any error that occurs, you can use the &quot;errstr&quot;, as either a static or object method, to access the error message.</p>
<p>If no error occurs for any particular action, &quot;errstr&quot; will return false.</p> <h2>TO DO</h2>
<p>- Add optional support for some of the more common source filters</p>
<p>- Some additional checks for blessing things into various Statement and Structure subclasses.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
