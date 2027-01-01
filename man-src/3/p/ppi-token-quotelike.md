---
title: "PPI::Token::QuoteLike(3)"
name: "ppi-token-quotelike"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-quotelike/"
description: "PPI::Token::QuoteLike – Quote-like operator abstract base class"
---

<p>PPI::Token::QuoteLike – Quote-like operator abstract base class</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::QuoteLike
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Token::QuoteLike&quot; class is never instantiated, and simply provides a common abstract base class for the five quote-like operator classes. In PPI, a &quot;quote-like&quot; is the set of quote-like things that exclude the string quotes and regular expressions.</p>
<p>The subclasses of &quot;PPI::Token::QuoteLike&quot; are:</p>
<dl> 
<dt>qw{} - PPI::Token::QuoteLike::Words</dt> 
 
<dt>`` - PPI::Token::QuoteLike::Backtick</dt> 
 
<dt>qx{} - PPI::Token::QuoteLike::Command</dt> 
 
<dt>qr// - PPI::Token::QuoteLike::Regexp</dt> 
 
<dt>&lt;FOO&gt; - PPI::Token::QuoteLike::Readline</dt> 

</dl>
<p>The names are hopefully obvious enough not to have to explain what each class is. See their pages for more details.</p>
<p>You may note that the backtick and command quote-like are treated separately, even though they do the same thing. This is intentional, as the inherit from and are processed by two different parts of the PPI's quote engine.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
