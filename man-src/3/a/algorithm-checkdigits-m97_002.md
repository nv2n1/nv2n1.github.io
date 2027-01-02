---
title: "Algorithm::CheckDigits::M97_002(3)"
name: "algorithm-checkdigits-m97_002"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m97_002/"
description: "CheckDigits::M97_002 – compute check digits for International Bank Account Number (IBAN)"
---

<p>CheckDigits::M97_002 – compute check digits for International Bank Account Number (IBAN)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $iban = CheckDigits('iban');
  if ($iban-&gt;is_valid('DE88 2008 0000 09703 7570 0')) {
        # do something
  }
  $cn = $iban-&gt;complete('DE00 2008 0000 09703 7570 0');
  # $cn = 'DE88 2008 0000 09703 7570 0'
  $cd = $iban-&gt;checkdigit('DE88 2008 0000 09703 7570 0');
  # $cd = '88'
  $bn = $iban-&gt;basenumber('DE88 2008 0000 09703 7570 0');
  # $bn = 'DE00 2008 0000 09703 7570 0'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>0</dt> 
<dd>The IBAN number must be prepared. The first two letters and the checksum will be moved to the right end. The letters are substituted according to the substitute table and the checksum is set to '00'.</dd> 
<dt>1</dt> 
<dd>The whole number is taken modulo 97.</dd> 
<dt>2</dt> 
<dd>The checksum is difference between 98 and the result of step 1.</dd> 
<dt>3</dt> 
<dd>If the checksum is smaller then 10, a leading zero will be prepended.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers and the last digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and concatenated to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits and spaces.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the checkdigits of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>THANKS</h2>
<p>Detlef Pilzecker pointed out to me that there may be more letters as the first two in an IBAN number. He also made me aware of a faster method to compute the check number than using Math::BigInt.</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>, <i>www.sic.ch/en/tkicch_home/tkicch_standardization/tkicch_financialinstitutions_ibanipi.htm</i>.</p>
