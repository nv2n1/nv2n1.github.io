---
title: "Algorithm::CheckDigits::M11_010(3)"
name: "algorithm-checkdigits-m11_010"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_010/"
description: "CheckDigits::M11_010 – compute check digits AHV number (CH)"
---

<p>CheckDigits::M11_010 – compute check digits AHV number (CH)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ahv = CheckDigits('ahv_ch');
  if ($ahv-&gt;is_valid('123.45.678.113')) {
        # do something
  }
  $cn = $ahv-&gt;complete('123.45.678.11');
  # $cn = '123.45.678.113'
  $cd = $ahv-&gt;checkdigit('123.45.678.113');
  # $cd = '3'
  $bn = $ahv-&gt;basenumber('123.45.678.113');
  # $bn = '123.45.678.11';</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning left every digit is weighted with 5,4,3,2,7,6,5,4,3,2.</dd> 
<dt>2.</dt> 
<dd>The weighted digits are added.</dd> 
<dt>3.</dt> 
<dd>The sum from step 2 is taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>The checkdigit is 11 minus the sum from step 3. Is the difference 10, the number won't be taken. If the difference is 11, the checkdigit is 0.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers and dots and the rightmost digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and appended the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits and dots.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the check digits of $number if $number has valid check digits. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>,</p>
