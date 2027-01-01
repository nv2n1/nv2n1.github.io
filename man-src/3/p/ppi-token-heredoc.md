---
title: "PPI::Token::HereDoc(3)"
name: "ppi-token-heredoc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-heredoc/"
description: "PPI::Token::HereDoc – Token class for the here-doc"
---

<p>PPI::Token::HereDoc – Token class for the here-doc</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::HereDoc
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>Here-docs are incredibly handy when writing Perl, but incredibly tricky when parsing it, primarily because they don't follow the general flow of input.</p>
<p>They jump ahead and nab lines directly off the input buffer. Whitespace and newlines may not matter in most Perl code, but they matter in here-docs.</p>
<p>They are also tricky to store as an object. They look sort of like an operator and a string, but they don't act like it. And they have a second section that should be something like a separate token, but isn't because a string can span from above the here-doc content to below it.</p>
<p>So when parsing, this is what we do.</p>
<p>Firstly, the PPI::Token::HereDoc object, does not represent the &quot;&lt;&lt;&quot; operator, or the &quot;END_FLAG&quot;, or the content, or even the terminator.</p>
<p>It represents all of them at once.</p>
<p>The token itself has only the declaration part as its &quot;content&quot;.</p>

<pre>  # This is what the content of a HereDoc token is
  &lt;&lt;FOO
  
  # Or this
  &lt;&lt;&quot;FOO&quot;
  
  # Or even this
  &lt;&lt;      'FOO'
</pre>
<p>That is, the &quot;operator&quot;, any whitespace separator, and the quoted or bare terminator. So when you call the &quot;content&quot; method on a HereDoc token, you get '&lt;&lt; &quot;FOO&quot;'.</p>
<p>As for the content and the terminator, when treated purely in &quot;content&quot; terms they do not exist.</p>
<p>The content is made available with the &quot;heredoc&quot; method, and the name of the terminator with the &quot;terminator&quot; method.</p>
<p>To make things work in the way you expect, PPI has to play some games when doing line/column location calculation for tokens, and also during the content parsing and generation processes.</p>
<p>Documents cannot simply by recreated by stitching together the token contents, and involve a somewhat more expensive procedure, but the extra expense should be relatively negligible unless you are doing huge quantities of them.</p>
<p>Please note that due to the immature nature of PPI in general, we expect &quot;HereDocs&quot; to be a rich (bad) source of corner-case bugs for quite a while, but for the most part they should more or less DWYM.</p> <h3>Comparison to other string types</h3>
<p>Although technically it can be considered a quote, for the time being &quot;HereDocs&quot; are being treated as a completely separate &quot;Token&quot; subclass, and will not be found in a search for PPI::Token::Quote or PPI::Token::QuoteLike objects.</p>
<p>This may change in the future, with it most likely to end up under QuoteLike.</p> <h2>METHODS</h2>
<p>Although it has the standard set of &quot;Token&quot; methods, &quot;HereDoc&quot; objects have a relatively large number of unique methods all of their own.</p> <h3>heredoc</h3>
<p>The &quot;heredoc&quot; method is the authoritative method for accessing the contents of the &quot;HereDoc&quot; object.</p>
<p>It returns the contents of the here-doc as a list of newline-terminated strings. If called in scalar context, it returns the number of lines in the here-doc, <b>excluding</b> the terminator line.</p> <h3>indentation</h3>
<p>The &quot;indentation&quot; method returns the indentation string of an indented here-doc if that can be determined. If the indented here-doc is damaged (say, missing terminator) or the here-doc was not indented, it returns &quot;undef&quot;.</p> <h3>terminator</h3>
<p>The &quot;terminator&quot; method returns the name of the terminating string for the here-doc.</p>
<p>Returns the terminating string as an unescaped string (in the rare case the terminator has an escaped quote in it).</p> <h2>TO DO</h2>
<p>- Implement PPI::Token::Quote interface compatibility</p>
<p>- Check CPAN for any use of the null here-doc or here-doc-in-s///e</p>
<p>- Add support for the null here-doc</p>
<p>- Add support for here-doc in s///e</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
