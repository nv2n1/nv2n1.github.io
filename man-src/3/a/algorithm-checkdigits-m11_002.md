---
title: "Algorithm::CheckDigits::M11_002(3)"
name: "algorithm-checkdigits-m11_002"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_002/"
description: "CheckDigits::M11_002 – compute check digits for PZN (DE)"
---

<p>CheckDigits::M11_002 – compute check digits for PZN (DE)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $pzn = CheckDigits('pzn');
  if ($pzn-&gt;is_valid('4877800')) {
        # do something
  }
  $cn = $pzn-&gt;complete('487780');
  # $cn = '4877800'
  $cd = $pzn-&gt;checkdigit('4877800');
  # $cd = '0'
  $bn = $pzn-&gt;basenumber('4877800');
  # $bn = '487780'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>From left to right beginning with the first position all digits are multiplied with 2,3,4,...</dd> 
<dt>2.</dt> 
<dd>The sum of all products is computed.</dd> 
<dt>3.</dt> 
<dd>The checkdigit ist the sum of step 2 taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>If the checkdigit is '10' the whole number is not taken as a PZN.</dd>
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
