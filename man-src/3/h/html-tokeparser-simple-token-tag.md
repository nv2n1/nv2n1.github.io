---
title: "HTML::TokeParser::Simple::Token::Tag(3)"
name: "html-tokeparser-simple-token-tag"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tokeparser-simple-token-tag/"
description: "HTML::TokeParser::Simple::Token::Tag – Token.pm tag class."
---

<p>HTML::TokeParser::Simple::Token::Tag – Token.pm tag class.</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::TokeParser::Simple;
 my $p = HTML::TokeParser::Simple-&gt;new( $somefile );
 while ( my $token = $p-&gt;get_token ) {
     # This prints all text in an HTML doc (i.e., it strips the HTML)
     next unless $token-&gt;is_text;
     print $token-&gt;as_is;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for start and end tokens. It should not be instantiated. See &quot;HTML::TokeParser::Simple::Token::Tag::Start&quot; and &quot;HTML::TokeParser::Simple::Token::Tag::End&quot; for details.</p> <h2>OVERRIDDEN METHODS</h2>
<p>The following list of methods are provided by this class. See HTML::TokeParser::Simple for descriptions of these methods.</p>
<ul> <li>as_is</li> <li>get_tag</li> <li>return_text</li>
</ul>
