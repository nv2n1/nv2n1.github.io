---
title: "PPI::Token::Regexp(3)"
name: "ppi-token-regexp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-regexp/"
description: "PPI::Token::Regexp – Regular expression abstract base class"
---

<p>PPI::Token::Regexp – Regular expression abstract base class</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Regexp
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Token::Regexp&quot; class is never instantiated, and simply provides a common abstract base class for the three regular expression classes. These being:</p>
<dl> 
<dt>m// - PPI::Token::Regexp::Match</dt> 
 
<dt>s/// - PPI::Token::Regexp::Substitute</dt> 
 
<dt>tr/// - PPI::Token::Regexp::Transliterate</dt> 

</dl>
<p>The names are hopefully obvious enough not to have to explain what each class is. See their pages for more details.</p>
<p>To save some confusion, it's worth pointing out here that &quot;qr//&quot; is <b>not</b> a regular expression (which PPI takes to mean something that will actually examine or modify a string), but rather a quote-like operator that acts as a constructor for compiled Regexp objects.</p> <h2>METHODS</h2>
<p>The following methods are inherited by this class' offspring:</p> <h3>get_match_string</h3>
<p>The &quot;get_match_string&quot; method returns the portion of the regexp that performs the match.</p> <h3>get_substitute_string</h3>
<p>The &quot;get_substitute_string&quot; method returns the portion of the regexp that is substituted for the match, if any. If the regexp does not substitute, &quot;undef&quot; is returned.</p> <h3>get_modifiers</h3>
<p>The &quot;get_modifiers&quot; method returns the modifiers of the regexp.</p> <h3>get_delimiters</h3>
<p>The &quot;get_delimiters&quot; method returns the delimiters of the regexp as an array. The first element is the delimiters of the match string, and the second element (if any) is the delimiters of the substitute string (if any).</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
