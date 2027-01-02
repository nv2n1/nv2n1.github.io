---
title: "Algorithm::CheckDigits::M11_008(3)"
name: "algorithm-checkdigits-m11_008"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_008/"
description: "CheckDigits::M11_008 – compute check digits for VAT Registration Number (DK)"
---

<p>CheckDigits::M11_008 – compute check digits for VAT Registration Number (DK)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ustid = CheckDigits('ustid_dk');
  if ($ustid-&gt;is_valid('13585628')) {
        # do something
  }
  $cn = $ustid-&gt;complete('1358562');
  # $cn = '13585628'
  $cd = $ustid-&gt;checkdigit('13585628');
  # $cd = '8'
  $bn = $ustid-&gt;basenumber('13585628');
  # $bn = '1358562';</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning left every digit is weighted with 2, 7, 6, 5, 4, 3, 2, 1</dd> 
<dt>2.</dt> 
<dd>The weighted digits are added.</dd> 
<dt>3.</dt> 
<dd>The sum from step 2 is taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>The number is valid if the sum from step 3 is zero (0).</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers and the sum computed according to the algorithm given above is 0. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>Returns $number if $number is valid according to the algorithm given above. <p>Return '' otherwise.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns $number if $number is valid according to the algorithm given above. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns '' if $number is valid. <p>Return undef otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>,</p>
