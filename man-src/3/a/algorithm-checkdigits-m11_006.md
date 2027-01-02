---
title: "Algorithm::CheckDigits::M11_006(3)"
name: "algorithm-checkdigits-m11_006"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_006/"
description: "CheckDigits::M11_006 – compute check digits for Codigo de Cuenta Corriente (ES)"
---

<p>CheckDigits::M11_006 – compute check digits for Codigo de Cuenta Corriente (ES)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ccc = CheckDigits('ccc_es');
  if ($ccc-&gt;is_valid('2420-0730-27-0050103552')) {
        # do something
  }
  $cn = $ccc-&gt;complete('2420-0730-  -0050103552');
  # $cn = '2420-0730-27-0050103552'
  $cd = $ccc-&gt;checkdigit('2420-0730-27-0050103552');
  # $cd = '27'
  $bn = $ccc-&gt;basenumber('2420-0730-27-0050103552');
  # $bn = '2420-0730-  -0050103552';</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning right all digits are weighted 6,3,7,9,10,5,8,4,2,1.</dd> 
<dt>2.</dt> 
<dd>The weighted digits are added.</dd> 
<dt>3.</dt> 
<dd>The sum of step 2 is taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>The checkdigit is 11 minus the sum from step 3. <p>If the difference is 10, the checkdigit is 1.</p> <p>If the difference is 11, the checkdigit is 0.</p> </dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers and hyphens and the two digits in the middle are valid check digits according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and inserted into the middle of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits, hyphens and spaces.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the check digits of $number if $number has valid check digits. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>,</p>
