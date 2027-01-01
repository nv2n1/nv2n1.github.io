---
title: "PPI::Token::Quote(3)"
name: "ppi-token-quote"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-quote/"
description: "PPI::Token::Quote – String quote abstract base class"
---

<p>PPI::Token::Quote – String quote abstract base class</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Quote
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Token::Quote&quot; class is never instantiated, and simply provides a common abstract base class for the four quote classes. In PPI, a &quot;quote&quot; is limited to only the quote-like things that themselves directly represent a string. (although this includes double quotes with interpolated elements inside them, note that String::InterpolatedVariables allows to extract them).</p>
<p>The subclasses of &quot;PPI::Token::Quote&quot; are:</p>
<dl> 
<dt>'' - PPI::Token::Quote::Single</dt> 
 
<dt>&quot;q{}&quot; - PPI::Token::Quote::Literal</dt> 
 
<dt>&quot;&quot; - PPI::Token::Quote::Double</dt> 
 
<dt>&quot;qq{}&quot; - PPI::Token::Quote::Interpolate</dt> 

</dl>
<p>The names are hopefully obvious enough not to have to explain what each class is here. See their respective pages for more details.</p>
<p>Please note that although the here-doc <b>does</b> represent a literal string, it is such a nasty piece of work that in PPI it is given the honor of its own token class (PPI::Token::HereDoc).</p> <h2>METHODS</h2> <h3>string</h3>
<p>The &quot;string&quot; method is provided by all four ::Quote classes. It won't get you the actual literal Perl value, but it will strip off the wrapping of the quotes.</p>

<pre>  # The following all return foo from the -&gt;string method
  'foo'
  &quot;foo&quot;
  q{foo}
  qq &lt;foo&gt;
</pre> <h3>literal</h3>
<p>The &quot;literal&quot; method is provided by ::Quote::Literal and ::Quote::Single. This returns the value of the string as Perl sees it: without the quote marks and with &quot;\\&quot; and &quot;\'&quot; resolved to &quot;\&quot; and &quot;'&quot;.</p>
<p>The &quot;literal&quot; method is not implemented by ::Quote::Double or ::Quote::Interpolate yet.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
