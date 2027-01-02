---
title: "Biblio::SICI::Util(3)"
name: "biblio-sici-util"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-sici-util/"
description: "Biblio::SICI::Util – Utility functions"
---

<p>Biblio::SICI::Util – Utility functions</p> <h2>VERSION</h2>
<p>version 0.04</p> <h2>SYNOPSIS</h2>
<pre><code>  use Biblio::Sici;
  use Biblio::SICI::Util qw( titleCode_from_title calculate_check_char );
  my $sici = Biblio::Sici-&gt;new();
  ...
  if ( my $code = titleCode_from_title($title) ) {
      $sici-&gt;contribution-&gt;titleCode($code);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some utility functions which are useful when working with SICI.</p>
<p>None of them are exported by default.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>STRING &quot;titleCode_from_title&quot;( STRING )</dt> 
<dd>Tries to derive the &quot;titleCode&quot; (cf. the contribution segment) from a string (i.e.: the title of the contribution) passed to it. <p>Since the rules for the construction of the &quot;titleCode&quot; are quite complex, this method probably won´t generate the correct code if the title contains elements other than regular english words (like mathematical or chemical symbols or characters from a non-ascii alphabet).</p> <p>If the method is able to generate a code it will be returned. Otherwise the return value is &quot;undef&quot;.</p> <p>In order to have a better chance of generating a standard-conformant code the modules Text::Unidecode and Text::Undiacritic are &quot;require&quot;d. If they cannot be found, warnings are emitted but a code might nonetheless be generated. However, if the title is in a language other than english, the probability of generating the correct code sinks even more.</p> </dd> 
<dt>STRING &quot;calculate_check_char&quot;( STRING )</dt> 
<dd>Calculates and returns the check character. Does <b>not</b> check, if the string param is a valid SICI! <p>A check character already present in the passed-in SICI will simply be ignored.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Heiko Jansen &lt;hjansen@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Heiko Jansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
