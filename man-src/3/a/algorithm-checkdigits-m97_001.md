---
title: "Algorithm::CheckDigits::M97_001(3)"
name: "algorithm-checkdigits-m97_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m97_001/"
description: "CheckDigits::M97_001 – compute check digits for VAT Registration Number (BE)"
---

<p>CheckDigits::M97_001 – compute check digits for VAT Registration Number (BE)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ustid = CheckDigits('ustid_be');
  if ($ustid-&gt;is_valid('136695962')) {
        # do something
  }
  $cn = $ustid-&gt;complete('1366959');
  # $cn = '136695962'
  $cd = $ustid-&gt;checkdigit('136695962');
  # $cd = '62'
  $bn = $ustid-&gt;basenumber('136695962');
  # $bn = '1366959'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>The whole number (without checksum) is taken modulo 97.</dd> 
<dt>2.</dt> 
<dd>The checksum is difference of the remainder from step 1 to 97.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true if $number consists solely of numbers and the last digit is a valid check digit according to the algorithm given above. <p>A leading 'BE' before the numbers will be ignored.</p> <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and concatenated to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits and spaces.</p> <p>A leading 'BE' before the digits is ignored for the computation and retained for the result.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>A leading 'BE' before the digits will be ignored and not returned with the result.</p> <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the checkdigits of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, &lt;http://www.pruefziffernberechnung.de&gt;. &lt;https://en.wikipedia.org/wiki/VAT_identification_number&gt;</p>
