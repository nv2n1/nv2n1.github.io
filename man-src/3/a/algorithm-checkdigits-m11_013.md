---
title: "Algorithm::CheckDigits::M11_013(3)"
name: "algorithm-checkdigits-m11_013"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_013/"
description: "CheckDigits::M11_013 – compute check digits for VAT Registration Number (GR)"
---

<p>CheckDigits::M11_013 – compute check digits for VAT Registration Number (GR)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ustid = CheckDigits('ustid_gr');
  if ($ustid-&gt;is_valid('123456783')) {
        # do something
  }
  $cn = $ustid-&gt;complete('12345678');
  # $cn = '123456783'
  $cd = $ustid-&gt;checkdigit('123456783');
  # $cd = '3'
  $bn = $ustid-&gt;basenumber('123456783');
  # $bn = '12345678';</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning right with the digit before the checkdigit all digits are weighted with 2 ** position. I. e. the last digit is multiplied with 2, the next with 4, then 8 and so on.</dd> 
<dt>2.</dt> 
<dd>The weighted digits are added.</dd> 
<dt>3.</dt> 
<dd>The sum from step 2 is taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>If the sum from step 3 is greater than 9, the check sum is 0 else it is the sum itself.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers and the rightmost digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and appended to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the check digits of $number if $number has valid check digits. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>,</p>
