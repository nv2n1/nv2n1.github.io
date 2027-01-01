---
title: "HTML::TokeParser::Simple::Token::Tag::Start(3)"
name: "html-tokeparser-simple-token-tag-start"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tokeparser-simple-token-tag-start/"
description: "HTML::TokeParser::Simple::Token::Tag::Start – Token.pm \"start tag\" class."
---

<p>HTML::TokeParser::Simple::Token::Tag::Start – Token.pm &quot;start tag&quot; class.</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::TokeParser::Simple;
 my $p = HTML::TokeParser::Simple-&gt;new( $somefile );
 while ( my $token = $p-&gt;get_token ) {
     # This prints all text in an HTML doc (i.e., it strips the HTML)
     next unless $token-&gt;is_text;
     print $token-&gt;as_is;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This class does most of the heavy lifting for &quot;HTML::TokeParser::Simple&quot;. See the &quot;HTML::TokeParser::Simple&quot; docs for details.</p> <h2>OVERRIDDEN METHODS</h2>
<ul> <li>as_is</li> <li>delete_attr</li> <li>get_attr</li> <li>get_attrseq</li> <li>get_tag</li> <li>get_token0</li> <li>is_start_tag</li> <li>is_tag</li> <li>return_attr</li> <li>return_attrseq</li> <li>return_tag</li> <li>return_text</li> <li>rewrite_tag</li> <li>set_attr</li>
</ul>
