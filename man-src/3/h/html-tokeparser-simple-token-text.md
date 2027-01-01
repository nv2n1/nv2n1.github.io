---
title: "HTML::TokeParser::Simple::Token::Text(3)"
name: "html-tokeparser-simple-token-text"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tokeparser-simple-token-text/"
description: "HTML::TokeParser::Simple::Token::Text – Token.pm text class."
---

<p>HTML::TokeParser::Simple::Token::Text – Token.pm text class.</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::TokeParser::Simple;
 my $p = HTML::TokeParser::Simple-&gt;new( $somefile );
 while ( my $token = $p-&gt;get_token ) {
     # This prints all text in an HTML doc (i.e., it strips the HTML)
     next unless $token-&gt;is_text;
     print $token-&gt;as_is;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This class represents &quot;text&quot; tokens. See the &quot;HTML::TokeParser::Simple&quot; documentation for details.</p> <h2>OVERRIDDEN METHODS</h2>
<ul> <li>as_is</li> <li>is_text</li>
</ul>
