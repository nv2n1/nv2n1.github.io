---
title: "Algorithm::CheckDigits::M10_010(3)"
name: "algorithm-checkdigits-m10_010"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m10_010/"
description: "CheckDigits::M10_010 – compute check digits for Postscheckkonti (CH)"
---

<p>CheckDigits::M10_010 – compute check digits for Postscheckkonti (CH)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $pck = CheckDigits('postcheckkonti');
  if ($pck-&gt;is_valid('85-12345678-7')) {
        # do something
  }
  $cn = $pck-&gt;complete('85-12345678');
  # $cn = '85-12345678-7'
  $cd = $pck-&gt;checkdigit('85-12345678-7');
  # $cd = '7'
  $bn = $pck-&gt;basenumber('85-12345678-7');
  # $bn = '85-12345678'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>The sequence of digits is processed left to right. For the first digit we assume a carry forward of 0.</dd> 
<dt>2.</dt> 
<dd>For each digit d(i) the carry forward cf(i) is the digit at the the position p in the sequence ( 0, 9, 4, 6, 8, 2, 7, 1, 3, 5 ), where p is (d(i) + cf(i-1)) modulo 10.</dd> 
<dt>3.</dt> 
<dd>The check digit is the difference of the sum from step 3 to the next multiple of 10.</dd>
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
