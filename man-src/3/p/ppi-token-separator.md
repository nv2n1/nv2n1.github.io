---
title: "PPI::Token::Separator(3)"
name: "ppi-token-separator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-separator/"
description: "PPI::Token::Separator – The __DATA__ and __END__ tags"
---

<p>PPI::Token::Separator – The __DATA__ and __END__ tags</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Separator
  isa PPI::Token::Word
      isa PPI::Token
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>Although superficially looking like a normal PPI::Token::Word object, when the &quot;__DATA__&quot; and &quot;__END__&quot; compiler tags appear at the beginning of a line (on supposedly) their own line, these tags become file section separators.</p>
<p>The indicate that the time for Perl code is over, and the rest of the file is dedicated to something else (data in the case of &quot;__DATA__&quot;) or to nothing at all (in the case of &quot;__END__&quot;).</p> <h2>METHODS</h2>
<p>This class has no methods beyond what is provided by its PPI::Token::Word, PPI::Token and PPI::Element parent classes.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
