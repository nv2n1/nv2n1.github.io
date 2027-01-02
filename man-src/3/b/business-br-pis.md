---
title: "Business::BR::PIS(3)"
name: "business-br-pis"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-br-pis/"
description: "Business::BR::PIS – Perl module to test for correct PIS numbers"
---

<p>Business::BR::PIS – Perl module to test for correct PIS numbers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::BR::PIS; 
  print "ok " if test_pis('121.51144.13-7'); # prints 'ok '
  print "bad " unless test_pis('121.51144.13-0'); # prints 'bad '</code></pre><h2>DESCRIPTION</h2>
<p>This module handles PIS numbers, testing, formatting, etc.</p> <h3>EXPORT</h3>
<p>&quot;test_pis&quot; is exported by default. &quot;canon_pis&quot;, &quot;format_pis&quot;, &quot;parse_pis&quot; and &quot;random_pis&quot; can be exported on demand.</p> <h2>THE CHECK EQUATIONS</h2>
<p>A correct PIS number has a check digit which is computed from the base 10 first digits. Consider the PIS number written as 11 digits</p>

<pre>  c[1] c[2] c[3] c[4] c[5] c[6] c[7] c[8] c[9] c[10] dv[1]
</pre>
<p>To check whether a PIS is correct or not, it has to satisfy the check equation:</p>

<pre>  c[1]*3+c[2]*2+c[3]*9+c[4]*8+c[5]*7+
          c[6]*6+c[7]*5+c[8]*4+c[9]*3+c[10]*2+dv[1] = 0 (mod 11) or
                                                   = 1 (mod 11) (if dv[1]=0)
</pre> <h2>BUGS</h2>
<p>Absolute lack of documentation by now.</p> <h2>SEE ALSO</h2>
<p>Please reports bugs via CPAN RT, http://rt.cpan.org/NoAuth/Bugs.html?Dist=Business-BR-Ids By doing so, the author will receive your reports and patches, as well as the problem and solutions will be documented.</p> <h2>AUTHOR</h2>
<p>A. R. Ferreira, &lt;ferreira@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by A. R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
