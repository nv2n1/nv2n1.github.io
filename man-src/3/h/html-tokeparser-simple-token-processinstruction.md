---
title: "HTML::TokeParser::Simple::Token::ProcessInstruction(3)"
name: "html-tokeparser-simple-token-processinstruction"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tokeparser-simple-token-processinstruction/"
description: "HTML::TokeParser::Simple::Token::ProcessInstruction – Token.pm process instruction class."
---

<p>HTML::TokeParser::Simple::Token::ProcessInstruction – Token.pm process instruction class.</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::TokeParser::Simple;
 my $p = HTML::TokeParser::Simple-&gt;new( $somefile );
 while ( my $token = $p-&gt;get_token ) {
     # This prints all text in an HTML doc (i.e., it strips the HTML)
     next unless $token-&gt;is_text;
     print $token-&gt;as_is;
 }</code></pre><h2>DESCRIPTION</h2>
<p>Process Instructions are from XML. This is very handy if you need to parse out PHP and similar things with a parser.</p>
<p>Currently, there appear to be some problems with process instructions. You can override this class if you need finer grained handling of process instructions.</p>
<p>&quot;is_pi()&quot; and &quot;is_process_instruction()&quot; both return true.</p> <h2>OVERRIDDEN METHODS</h2>
<ul> <li>get_token0</li> <li>is_pi</li> <li>is_process_instruction</li> <li>return_token0</li>
</ul>
