---
title: "Algorithm::CheckDigits::MXX_006(3)"
name: "algorithm-checkdigits-mxx_006"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-mxx_006/"
description: "CheckDigits::MXX_006 – compute check digits with Verhoeff scheme"
---

<p>CheckDigits::MXX_006 – compute check digits with Verhoeff scheme</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $verhoeff = CheckDigits('verhoeff');
  if ($verhoeff-&gt;is_valid('14567894')) {
        # do something
  }
  $cn = $verhoeff-&gt;complete('1456789');
  # $cn = '14567894'
  $cd = $verhoeff-&gt;checkdigit('14567894');
  # $cd = '4'
  $bn = $verhoeff-&gt;basenumber('14567894');
  # $bn = '1456789'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Right to left all digits are permutated according to a permutation table.</dd> 
<dt>2.</dt> 
<dd>The permutated digits are combined using a dieeder table. The first with the second, the result with the third, this result with the fourth and so on.</dd> 
<dt>3.</dt> 
<dd>The result of the last combination in the dieeder table is in such a way combined that the result is 0 (zero). The number used for this combination is the checksum.</dd>
</dl>
<p>For details look at the source.</p> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers and the last digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and concatenated to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the checkdigit of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>THANKS</h2>
<p>Jonathan Peters wrote Algorithm::Verhoeff from which I took the routine to compute the checkdigits.</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, &lt;http://www.cs.utsa.edu/~wagner/laws/verhoeff.html&gt;, &lt;http://www.cs.nmsu.edu/~cssem/Dickcheckdoc.pdf&gt;</p>
