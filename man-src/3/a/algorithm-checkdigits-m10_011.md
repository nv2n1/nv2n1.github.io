---
title: "Algorithm::CheckDigits::M10_011(3)"
name: "algorithm-checkdigits-m10_011"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m10_011/"
description: "CheckDigits::M10_011 – compute check digits UPS (US)"
---

<p>CheckDigits::M10_011 – compute check digits UPS (US)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ups = CheckDigits('ups');
  if ($ups-&gt;is_valid('1Z 591580 68 55587736')) {
        # do something
  }
  $cn = $ups-&gt;complete('1Z 591580 68 5558773');
  # $cn = '1Z 591580 68 55587736'
  $cd = $ups-&gt;checkdigit('1Z 591580 68 55587736');
  # $cd = '6'
  $bn = $ups-&gt;basenumber('1Z 591580 68 55587736');
  # $bn = '1Z 591580 68 5558773'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning left all numbers are weighted alternatively 1 and 2.</dd> 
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
