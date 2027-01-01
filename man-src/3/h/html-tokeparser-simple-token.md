---
title: "HTML::TokeParser::Simple::Token(3)"
name: "html-tokeparser-simple-token"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tokeparser-simple-token/"
description: "HTML::TokeParser::Simple::Token – Base class for \"HTML::TokeParser::Simple\" tokens."
---

<p>HTML::TokeParser::Simple::Token – Base class for &quot;HTML::TokeParser::Simple&quot; tokens.</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::TokeParser::Simple;
 my $p = HTML::TokeParser::Simple-&gt;new( $somefile );
 while ( my $token = $p-&gt;get_token ) {
     # This prints all text in an HTML doc (i.e., it strips the HTML)
     next unless $token-&gt;is_text;
     print $token-&gt;as_is;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for all returned tokens. It should never be instantiated directly. In fact, it will &quot;croak()&quot; if it is.</p> <h2>METHODS</h2>
<p>The following list of methods are provided by this class. Most of these are stub methods which must be overridden in a subclass. See HTML::TokeParser::Simple for descriptions of these methods.</p>
<ul> <li>as_is</li> <li>delete_attr</li> <li>get_attr</li> <li>get_attrseq</li> <li>get_tag</li> <li>get_token0</li> <li>is_comment</li> <li>is_declaration</li> <li>is_end_tag</li> <li>is_pi</li> <li>is_process_instruction</li> <li>is_start_tag</li> <li>is_tag</li> <li>is_text</li> <li>return_attr</li> <li>return_attrseq</li> <li>return_tag</li> <li>return_text</li> <li>return_token0</li> <li>rewrite_tag</li> <li>set_attr</li>
</ul>
