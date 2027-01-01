---
title: "PPI::Token::Magic(3)"
name: "ppi-token-magic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-magic/"
description: "PPI::Token::Magic – Tokens representing magic variables"
---

<p>PPI::Token::Magic – Tokens representing magic variables</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Magic
  isa PPI::Token::Symbol
      isa PPI::Token
          isa PPI::Element
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # When we say magic variables, we mean these...
  $1   $2   $3   $4   $5   $6   $7   $8   $9
  $_   $&amp;   $`   $'   $+   @+   %+   $*   $.    $/    $|
  $\   $"   $;   $%   $=   $-   @-   %-   $)    $#
  $~   $^   $:   $?   $!   %!   $@   $$   $&lt;    $&gt;
  $(   $0   $[   $]   @_   @*   $}   $,   $#+   $#-
  $^L  $^A  $^E  $^C  $^D  $^F  $^H
  $^I  $^M  $^N  $^O  $^P  $^R  $^S
  $^T  $^V  $^W  $^X  %^H</code></pre><h2>DESCRIPTION</h2>
<p>&quot;PPI::Token::Magic&quot; is a sub-class of PPI::Token::Symbol which identifies the token as &quot;magic variable&quot;, one of the strange and unusual variables that are connected to &quot;things&quot; behind the scenes.</p>
<p>Some are extremely common, like $_, and others you will quite probably never encounter in your Perl career.</p> <h2>METHODS</h2>
<p>The class provides no additional methods, beyond those provided by PPI::Token::Symbol, PPI::Token and PPI::Element.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
