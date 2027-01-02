---
title: "Algorithm::CheckDigits::M10_001(3)"
name: "algorithm-checkdigits-m10_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m10_001/"
description: "CheckDigits::M10_001 – compute check digits for Bahncard (DE), IMEI, IMEISV, ISIN, Miles&More, Payback (DE), Personnummer (SE), Passport (BR), Credit Cards, SSN (US), Samordningsnummer (SE), VAT RN (ES), VAT RN (IT)..."
---

<p>CheckDigits::M10_001 – compute check digits for Bahncard (DE), IMEI, IMEISV, ISIN, Miles&amp;More, Payback (DE), Personnummer (SE), Passport (BR), Credit Cards, SSN (US), Samordningsnummer (SE), VAT RN (ES), VAT RN (IT), VAT RN (SE), International Securities Identifikation Number (ISIN), CUSIP</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $visa = CheckDigits('visa');
  if ($visa-&gt;is_valid('4111 1111 1111 1111')) {
        # do something
  }
  $cn = $visa-&gt;complete('4111 1111 1111 111');
  # $cn = '4111 1111 1111 1111'
  $cd = $visa-&gt;checkdigit('4111 1111 1111 1111');
  # $cd = '7'
  $bn = $visa-&gt;basenumber('4111 1111 1111 1111');
  # $bn = '4111 1111 1111 111'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning right all numbers are weighted alternatively 1 and 2 (that is the check digit is weighted 1).</dd> 
<dt>2.</dt> 
<dd>The total of the digits of all products is computed.</dd> 
<dt>3.</dt> 
<dd>The sum of step 3 ist taken modulo 10.</dd> 
<dt>4.</dt> 
<dd>The check digit is the difference between 10 and the number from step 3.</dd>
</dl>
<p>To validate the total of the digits of all numbers inclusive check digit taken modulo 10 must be 0.</p> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if the last digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> <p>If the checked number is of type CUSIP, the number must be exact 9 digits or letters long and must not have spaces in between.</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and concatenated to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits and spaces.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the checkdigit of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, Algorithm::CheckDigits, <i>www.pruefziffernberechnung.de</i>. <i>http://en.wikipedia.org/wiki/CUSIP</i></p>
<p>For IMEI, IMEISV: ETSI Technical Specification TS 100 508 (v6.2.0)</p>
