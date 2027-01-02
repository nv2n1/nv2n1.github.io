---
title: "Algorithm::CheckDigits::M10_006(3)"
name: "algorithm-checkdigits-m10_006"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m10_006/"
description: "CheckDigits::M10_006 – compute check digits for Rentenversicherung (DE)"
---

<p>CheckDigits::M10_006 – compute check digits for Rentenversicherung (DE)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $rv = CheckDigits('rentenversicherung');
  if ($rv-&gt;is_valid('65180539W001')) {
        # do something
  }
  $cn = $rv-&gt;complete('65180539W00');
  # $cn = '65180539W001'
  $cd = $rv-&gt;checkdigit('65180539W001');
  # $cd = '1'
  $bn = $rv-&gt;basenumber('65180539W001');
  # $bn = '65180539W00'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>The letter is replaced with a two-figure number appropriate to the position of the letter in the german alphabet.</dd> 
<dt>2.</dt> 
<dd>Beginning left all numbers are weighted with 2,1,2,5,7,1,2,1,2,1,2,1.</dd> 
<dt>3.</dt> 
<dd>The the total of the digits of all products is computed.</dd> 
<dt>4.</dt> 
<dd>The check digit is sum from step 3 taken modulo 10.</dd>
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
