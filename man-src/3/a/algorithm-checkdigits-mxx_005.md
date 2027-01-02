---
title: "Algorithm::CheckDigits::MXX_005(3)"
name: "algorithm-checkdigits-mxx_005"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-mxx_005/"
description: "CheckDigits::MXX_005 – compute check digits for ESR9 (CH)"
---

<p>CheckDigits::MXX_005 – compute check digits for ESR9 (CH)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $esr = CheckDigits('esr9');
  if ($esr-&gt;is_valid('123456786')) {
        # do something
  }
  $cn = $esr-&gt;complete('12345678');
  # $cn = '123456786'
  $cd = $esr-&gt;checkdigit('123456786');
  # $cd = '6'
  $bn = $esr-&gt;basenumber('123456786');
  # $bn = '12345678'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Digits are processed left to right. For the first digit applies the balance is 0.</dd> 
<dt>2.</dt> 
<dd>The new balance is taken from the balance table according to the current balance (row) and the digit (column).</dd> 
<dt>3.</dt> 
<dd>The check digit is the difference from the last balance to 10 taken modulo 10.</dd>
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
