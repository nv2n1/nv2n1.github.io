---
title: "Algorithm::CheckDigits::MXX_004(3)"
name: "algorithm-checkdigits-mxx_004"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-mxx_004/"
description: "CheckDigits::MXX_004 – compute check digits for VAT RN (AT)"
---

<p>CheckDigits::MXX_004 – compute check digits for VAT RN (AT)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $vat = CheckDigits('ustid_at');
  if ($vat-&gt;is_valid('U13585627')) {
        # do something
  }
  $cn = $vat-&gt;complete('U1358562');
  # $cn = 'U13585627'
  $cd = $vat-&gt;checkdigit('U13585627');
  # $cd = '7'
  $bn = $vat-&gt;basenumber('U13585627');
  # $bn = 'U1358562'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning right all numbers before the check digit are weighted alternatively 1 and 2.</dd> 
<dt>2.</dt> 
<dd>The total of the digits of all products is computed and then subtracted from 96.</dd> 
<dt>3.</dt> 
<dd>The check digit is the sum of step 3 taken modulo 10.</dd>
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
