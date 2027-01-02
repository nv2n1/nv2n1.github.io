---
title: "Algorithm::CheckDigits::M11_001(3)"
name: "algorithm-checkdigits-m11_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_001/"
description: "CheckDigits::M11_001 – compute check digits for ISBN, ISSN, VAT RN (PT), HKID (HK), Wagon number (BR), NHS (GB), VAT (SL)"
---

<p>CheckDigits::M11_001 – compute check digits for ISBN, ISSN, VAT RN (PT), HKID (HK), Wagon number (BR), NHS (GB), VAT (SL)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $isbn = CheckDigits('isbn');
  if ($isbn-&gt;is_valid('3-88229-192-3')) {
        # do something
  }
  $cn = $isbn-&gt;complete('3-88229-192-');
  # $cn = '3-88229-192-3'
  $cd = $isbn-&gt;checkdigit('3-88229-192-3');
  # $cd = '3'
  $bn = $isbn-&gt;basenumber('3-88229-192-3');
  # $bn = '3-88229-192-'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>The sequence of digits is processed right to left. Every digit is multiplied with their position in the sequence (i.e. the digit left to the check digit has the weight 2 then 3 etc.). <p>With a Hongkong ID (hkid) the leftmost char is replaced with its position in the alphabet and then multiplied with 8 (its weight).</p> </dd> 
<dt>2.</dt> 
<dd>The sum of all products is computed.</dd> 
<dt>3.</dt> 
<dd>The sum of step 2 is taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>The checkdigit is the difference of the sum from step 3 to eleven under the following conditions:</dd>
</dl> <dl> 
<dt>isbn,issn</dt> 
<dd>If the difference is 10, the check digit is 'X'. <p>If the difference is 11, the check digit is 0.</p> </dd> 
<dt>ustid_pt</dt> 
<dd>If the difference is greater then 9, the check digit is '0'.</dd> 
<dt>hkid</dt> 
<dd>If the difference is 10, the check digit is 'A'. <p>If the difference is 11, the check digit is 0.</p> </dd> 
<dt>wagonnr_br</dt> 
<dd>If the difference is 10, the check digit is 0. <p>If the difference is 11, the check digit is 1.</p> </dd> 
<dt>nhs_gb</dt> 
<dd>If the difference is 10, the number would not be taken. <p>If the difference is 11, the check digit is 0.</p> </dd> 
<dt>vat_sl</dt> 
<dd>This is a little bit unclear, don't trust on the method for this type.</dd>
</dl>  <h3>METHODS</h3>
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
