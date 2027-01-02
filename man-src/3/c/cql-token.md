---
title: "CQL::Token(3)"
name: "cql-token"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-token/"
description: "CQL::Token – class for token objects returned by CQL::Lexer"
---

<p>CQL::Token – class for token objects returned by CQL::Lexer</p> <h2>SYNOPSIS</h2>
<pre><code>    my $token = $lexer-&gt;nextToken();
    
    if ( $token-&gt;type() == CQL_WORD ) { 
        print "the token is a word with value=", $token-&gt;string(), "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Ordinarily you won't really care about the tokens returned by the CQL::Lexer since the lexer is used behind the scenes by CQL::Parser.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>    my $token = CQL::Token-&gt;new( '=' );
</pre> <h3><b>new()</b></h3> <h3><b>getType()</b></h3>
<p>Returns the token type which will be available as one of the constants that CQL::Token exports. See internals for a list of available constants.</p> <h3><b>getString()</b></h3>
<p>Retruns the string equivalent of the token. Particularly useful when you only know it's a CQL_WORD.</p>
