---
title: "CQL::Lexer(3)"
name: "cql-lexer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-lexer/"
description: "CQL::Lexer – a lexical analyzer for CQL"
---

<p>CQL::Lexer – a lexical analyzer for CQL</p> <h2>SYNOPSIS</h2>
<pre><code>    my $lexer = CQL::Lexer-&gt;new();
    $lexer-&gt;tokenize( 'foo and bar' );
    my @tokens = $lexer-&gt;getTokens();</code></pre><h2>DESCRIPTION</h2>
<p>CQL::Lexer is lexical analyzer for a string of CQL. Once you've got a CQL::Lexer object you can tokenize a CQL string into CQL::Token objects. Ordinarily you'll never want to do this yourself since CQL::Parser calls CQL::Lexer for you.</p>
<p>CQL::Lexer uses Stevan Little's lovely String::Tokenizer in the background, and does a bit of analysis afterwards to handle some peculiarities of CQL: double quoted strings, &lt;, &lt;=, etc.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor.</p> <h3><b>tokenize()</b></h3>
<p>Pass in a string of CQL to tokenize. This initializes the lexer with data so that you can retrieve tokens.</p> <h3><b>getTokens()</b></h3>
<p>Returns a list of all the tokens.</p> <h3><b>token()</b></h3>
<p>Returns the current token.</p> <h3><b>nextToken()</b></h3>
<p>Returns the next token, or undef if there are more tokens to retrieve from the lexer.</p> <h3><b>prevToken()</b></h3>
<p>Returns the previous token, or undef if there are no tokens prior to the current token.</p> <h3><b>reset()</b></h3>
<p>Resets the iterator to start reading tokens from the beginning.</p>
