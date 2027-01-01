---
title: "PPI::Token::Comment(3)"
name: "ppi-token-comment"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-comment/"
description: "PPI::Token::Comment – A comment in Perl source code"
---

<p>PPI::Token::Comment – A comment in Perl source code</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Comment
  isa PPI::Token
      isa PPI::Element
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # This is a PPI::Token::Comment
  
  print "Hello World!"; # So it this
  
  $string =~ s/ foo  # This, unfortunately, is not :(
        bar
        /w;</code></pre><h2>DESCRIPTION</h2>
<p>In PPI, comments are represented by &quot;PPI::Token::Comment&quot; objects.</p>
<p>These come in two flavours, line comment and inline comments.</p>
<p>A &quot;line comment&quot; is a comment that stands on its own line. These comments hold their own newline and whitespace (both leading and trailing) as part of the one &quot;PPI::Token::Comment&quot; object.</p>
<p>An inline comment is a comment that appears after some code, and continues to the end of the line. This does <b>not</b> include whitespace, and the terminating newlines is considered a separate PPI::Token::Whitespace token.</p>
<p>This is largely a convenience, simplifying a lot of normal code relating to the common things people do with comments.</p>
<p>Most commonly, it means when you &quot;prune&quot; or &quot;delete&quot; a comment, a line comment disappears taking the entire line with it, and an inline comment is removed from the inside of the line, allowing the newline to drop back onto the end of the code, as you would expect.</p>
<p>It also means you can move comments around in blocks much more easily.</p>
<p>For now, this is a suitably handy way to do things. However, I do reserve the right to change my mind on this one if it gets dangerously anachronistic somewhere down the line.</p> <h2>METHODS</h2>
<p>Only very limited methods are available, beyond those provided by our parent PPI::Token and PPI::Element classes.</p> <h3>line</h3>
<p>The &quot;line&quot; accessor returns true if the &quot;PPI::Token::Comment&quot; is a line comment, or false if it is an inline comment.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
