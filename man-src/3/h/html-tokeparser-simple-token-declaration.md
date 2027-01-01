---
title: "HTML::TokeParser::Simple::Token::Declaration(3)"
name: "html-tokeparser-simple-token-declaration"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tokeparser-simple-token-declaration/"
description: "HTML::TokeParser::Simple::Token::Declaration – Token.pm declaration class."
---

<p>HTML::TokeParser::Simple::Token::Declaration – Token.pm declaration class.</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::TokeParser::Simple;
 my $p = HTML::TokeParser::Simple-&gt;new( $somefile );
 while ( my $token = $p-&gt;get_token ) {
     # This prints all text in an HTML doc (i.e., it strips the HTML)
     next unless $token-&gt;is_text;
     print $token-&gt;as_is;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is the declaration class for tokens.</p> <h2>OVERRIDDEN METHODS</h2> <h3>is_declaration</h3>
<p>&quot;is_declaration()&quot; will return true if the token is the DTD at the top of the HTML.</p>
