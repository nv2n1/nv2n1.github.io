---
title: "Business::BR::Biz(3)"
name: "business-br-biz"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-br-biz/"
description: "Business::BR::Biz – DEPRECATED (was: Modules for Brazilian business-related subjects)"
---

<p>Business::BR::Biz – DEPRECATED (was: Modules for Brazilian business-related subjects)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::BR::Biz; # does nothing, it is here because of POD and $VERSION</code></pre><h2>DESCRIPTION</h2>
<p>This module was a placeholder for the overview of the 'biz-br' distribution, now called 'Business-BR-Ids'. Soon we will get rid of it, by moving the introductory documentation contained here to Business::BR::Ids.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>TESTING CORRECTNESS</h2>
<p>Among the functionalities to be made available in this distribution, we'll have tests for correctness of typical identification numbers and codes.</p>
<p><i>To be correct</i> will mean here to satisfy certain easily computed rules. For example, a CPF number is correct if it is 11-digits-long and satisfy two check equations which validate the check digits.</p>
<p>The modules &quot;Business::BR::*&quot; will provide subroutines &quot;test_*&quot; for testing the correctness of such concepts.</p>
<p>To be <i>correct</i> does not mean that an identification number or code had been <i>verified</i> to stand for some real entry, like an actual Brazilian taxpayer citizen in the case of CPF. This would require access to government databases which may or may not be available in a public basis. And besides, to <i>verify</i> something will not be <i>easily computed</i> in general, implying access to databases and applying specialized rules.</p>
<p>Here we'll be trying to stick to a consistent terminology and 'correct' will always be used for validity against syntactical forms and shallow semantics. In turn, 'verified' will be used for telling if an entity really makes sense in the real world. This convention is purely arbitrary and for the sake of being formal in some way. Terms like 'test', 'verify', 'check', 'validate', 'correct', 'valid' are often used interchangeably in colloquial prose.</p> <h2>EXAMPLES</h2>
<p>As a rule, the documentation and tests choose correct identification codes which are verified to be invalid by the time of the distribution update. That is, in Business::BR::CPF, the mentioned correct CPF number '390.533.447-05' is correct, but doesn't actually exist in government databases.</p> <h2>SEE ALSO</h2>
<p>As you might have guessed, this is not the first Perl distribution to approach this kind of functionality. Take a look at</p>

<pre>  http://search.cpan.org/search?module=Brasil::Checar::CPF
  http://search.cpan.org/search?module=Brasil::Checar::CGC
  http://search.cpan.org/~mamawe/Algorithm-CheckDigits-0.38/CheckDigits/M11_004.pm
</pre>
<p>If you want to find out about the namespace Business::BR, follow the link.</p>
<p>Please reports bugs via CPAN RT, http://rt.cpan.org/NoAuth/Bugs.html?Dist=Business-BR-Ids</p> <h2>AUTHOR</h2>
<p>A. R. Ferreira, &lt;ferreira@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by A. R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
