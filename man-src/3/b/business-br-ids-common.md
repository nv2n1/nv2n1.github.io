---
title: "Business::BR::Ids::Common(3)"
name: "business-br-ids-common"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-br-ids-common/"
description: "Business::BR::Ids::Common – Common code used in Business-BR-Ids modules"
---

<p>Business::BR::Ids::Common – Common code used in Business-BR-Ids modules</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::BR::Ids::Common qw(_dot _canon_i _canon_id);
  my @digits = (1, 2, 3, 3);
  my @weights = (2, 5, 2, 6);
  my $dot = _dot(\@weights, \@digits); # computes 2*1+5*2+2*3+6*3 = 36
  # computes the sum of digits of ( 2*1, 5*2, 2*3, 6*3 )
  # which is 2 + (1 + 0) + 6 + (1 + 8) = 18
  my $s = _dot_10(\@weights, \@digits); 
  _canon_i(342222, size =&gt; 7); # returns '0342222'
  _canon_i('12.28.8', size =&gt; 5); # returns '12288'
  _canon_i(342222, size =&gt; 7); # returns '0342222'
  _canon_i('12.28.8', size =&gt; 5); # returns '12288'
  _canon_id('A12.3-B', size =&gt; 5); # returns 'A123B'</code></pre><h2>DESCRIPTION</h2>
<p>This module is meant to be private for Business-BR-Ids distributions. It is a common placeholder for code which is shared among other modules of the distribution.</p>
<p>Actually, the only code here is the computation of the scalar product between two array refs. In the future, this module can disappear being more aptly named and even leave the Business::BR namespace.</p>
<dl> 
<dt><b>_dot</b></dt> 
<dd> <pre>  $s = _dot(\@a, \@b);
    </pre> <p>Computes the scalar (or dot) product of two array refs:</p>  <pre>   sum( a[i]*b[i], i = 0..$#a )
    </pre> <p>Note that due to this definition, the second argument should be at least as long as the first argument.</p> </dd> 
<dt><b>_dot_10</b></dt> 
<dd> <pre>  $s = _dot_10(\@a, \@b);
    </pre> <p>Computes the product of corresponding elements in the array refs and then takes the sum of its digits. (Used for computing IE/MG.)</p> </dd> 
<dt><b>_canon_i</b></dt> 
<dd> <pre>  $qs = _canon_i($s, size =&gt; 8)
    </pre> <p>If the argument is a number, formats it to the specified size. Then, strips any non-digit character. If the argument is a string, it just strips non-digit characters.</p> </dd> 
<dt><b>_canon_id</b></dt> 
<dd> <pre>  $qs = _canon_id($s, size =&gt; 8)
    </pre> <p>If the argument is a number, formats it to the specified size. Then, strips any non-digit character. If the argument is a string, it just strips characters matching &quot;/[\W_]/&quot;.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p>
<p>You can explicitly ask for &quot;_dot()&quot; which is a sub to compute the dot product between two array refs (used for computing check digits). There are also &quot;_dot_10&quot;, &quot;_canon_i&quot; and &quot;_canon_id&quot; to be exported on demand.</p> <h2>SEE ALSO</h2>
<p>Please reports bugs via CPAN RT, http://rt.cpan.org/NoAuth/Bugs.html?Dist=Business-BR-Ids</p> <h2>AUTHOR</h2>
<p>A. R. Ferreira, &lt;ferreira@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2007 by A. R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
