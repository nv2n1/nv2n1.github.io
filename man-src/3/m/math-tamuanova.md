---
title: "Math::TamuAnova(3)"
name: "math-tamuanova"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-tamuanova/"
description: "Math::TamuAnova – Perl extension for the tamuanova library"
---

<p>Math::TamuAnova – Perl extension for the tamuanova library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::TamuAnova;</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to use the tamu-anova library from perl programs.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h3>Exportable constants</h3>
<pre>  anova_fixed
  anova_mixed
  anova_random
</pre> <h3>Exportable functions</h3>
<pre>  anova
  anova_twoway
  printanova
  printanova_twoway
</pre> <h2>USE</h2>
<pre>  $hash=Math::TamuAnova::anova(DATA[], FACTOR[], J);
</pre>
<p>DATA is an array of double, FACTOR an array of integer.</p>
<p>Factors must be within 1..J</p>
<p>DATA and FACTOR must have the same size.</p>

<pre>  $hash2=Math::TamuAnova::anova_twoway(DATA[], FACTORA[], FACTORB[], JA, JB, mode);
</pre>
<p>DATA is an array of double, FACTOR(A|B) arrays of integer.</p>
<p>Factors A must be within 1..JA, and Factors B within 1..JB</p>
<p>DATA, FACTORA and FACTORB must have the same size.</p> <h2>EXAMPLES</h2>
<pre>  $res=Math::TamuAnova::anova( [88.60,73.20,91.40,68.00,75.20,63.00,53.90,
      69.20,50.10,71.50,44.90,59.50,40.20,56.30,
      38.70,31.00,39.60,45.30,25.20,22.70],
    [1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4],
    4);
  Math::TamuAnova::printtable( $res );
  $res=Math::TamuAnova::anova_twoway(
    [6,10,11,13,15,14,22,12,15,19,18,31,18,9,12],
    [1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2],
    [1, 1, 1, 2, 2, 3, 3, 1, 1, 1, 1, 2, 3, 3, 3],
    2,3,
    &amp;Math::TamuAnova::anova_fixed);
  Math::TamuAnova::printtable_twoway( $res );
</pre> <h2>SEE ALSO</h2>
<pre>  info tamu_anova
</pre> <h2>AUTHOR</h2>
<p>Vincent Danjean, &lt;Vincent.Danjean@ens-lyon.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Vincent Danjean</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
