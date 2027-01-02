---
title: "Algorithm::CheckDigits::M10_005(3)"
name: "algorithm-checkdigits-m10_005"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m10_005/"
description: "CheckDigits::M10_005 – compute check digits for Deutsche Post Identcode/Leitcode (DE)"
---

<p>CheckDigits::M10_005 – compute check digits for Deutsche Post Identcode/Leitcode (DE)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ic = CheckDigits('identcode_dp');
  if ($ic-&gt;is_valid('21.802 580.906 6')) {
        # do something
  }
  $cn = $ic-&gt;complete('21.802 580.906');
  # $cn = '21.802 580.9066'
  $cd = $ic-&gt;checkdigit('21.802 580.906 6');
  # $cd = '6'
  $bn = $ic-&gt;basenumber('21.802 580.906 6');
  # $bn = '21.802 580.906'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning left all numbers are weighted alternatively 4 and 9.</dd> 
<dt>2.</dt> 
<dd>The sum of all products is computed.</dd> 
<dt>3.</dt> 
<dd>The sum of step 3 ist taken modulo 10.</dd> 
<dt>4.</dt> 
<dd>The check digit is the difference between 10 and the number from step 3.</dd>
</dl> <h3>METHODS</h3>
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
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>.</p>
