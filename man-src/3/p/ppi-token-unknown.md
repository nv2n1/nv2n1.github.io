---
title: "PPI::Token::Unknown(3)"
name: "ppi-token-unknown"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-unknown/"
description: "PPI::Token::Unknown – Token of unknown or as-yet undetermined type"
---

<p>PPI::Token::Unknown – Token of unknown or as-yet undetermined type</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Unknown
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>Object of the type &quot;PPI::Token::Unknown&quot; exist primarily inside the tokenizer, where they are temporarily brought into existing for a very short time to represent a token that could be one of a number of types.</p>
<p>Generally, they only exist for a character or two, after which they are resolved and converted into the correct type. For an object of this type to survive the parsing process is considered a major bug.</p>
<p>Please report any &quot;PPI::Token::Unknown&quot; you encounter in a PPI::Document object as a bug.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
