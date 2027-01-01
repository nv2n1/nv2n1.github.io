---
title: "HTML::TokeParser::Simple::Token::Comment(3)"
name: "html-tokeparser-simple-token-comment"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tokeparser-simple-token-comment/"
description: "HTML::TokeParser::Simple::Token::Comment – Token.pm comment class."
---

<p>HTML::TokeParser::Simple::Token::Comment – Token.pm comment class.</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::TokeParser::Simple;
 my $p = HTML::TokeParser::Simple-&gt;new( $somefile );
 while ( my $token = $p-&gt;get_token ) {
     # This prints all text in an HTML doc (i.e., it strips the HTML)
     next unless $token-&gt;is_text;
     print $token-&gt;as_is;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is the class for comment tokens.</p>
<p>See HTML::Parser for detailed information about comments.</p> <h2>OVERRIDDEN METHODS</h2> <h3>is_comment</h3>
<p>&quot;is_comment()&quot; will return true if the token is the DTD at the top of the HTML.</p>
