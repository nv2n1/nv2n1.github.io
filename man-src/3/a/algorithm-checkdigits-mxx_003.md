---
title: "Algorithm::CheckDigits::MXX_003(3)"
name: "algorithm-checkdigits-mxx_003"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-mxx_003/"
description: "CheckDigits::MXX_003 – compute check digits for DEM"
---

<p>CheckDigits::MXX_003 – compute check digits for DEM</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $dem = CheckDigits('dem');
  if ($dem-&gt;is_valid('GD0645027K1')) {
        # do something
  }
  $cn = $dem-&gt;complete('GD0645027K');
  # $cn = 'GD0645027K1'
  $cd = $dem-&gt;checkdigit('GD0645027K1');
  # $cd = '1'
  $bn = $dem-&gt;basenumber('GD0645027K1');
  # $bn = 'GD0645027K'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<p>The algorithm is a variation of the Verhoeff scheme.</p>
<dl> 
<dt>0</dt> 
<dd>All letters are changed to numbers.</dd> 
<dt>1</dt> 
<dd>All digits are permutated according to a permutation table.</dd> 
<dt>2</dt> 
<dd>The permutated digits are combined using a dieeder table. The first with the second, the result with the third, this result with the fourth and so on.</dd> 
<dt>3</dt> 
<dd>The result of the last combination in the dieeder table is in such a way combined that the result is 0 (zero). The number used for this combination is the checksum.</dd>
</dl>
<p>For details look at the source.</p> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers and the last digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and concatenated to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits and spaces.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the checkdigit of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p>  <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>,</p>
