---
title: "Algorithm::CheckDigits::M10_004(3)"
name: "algorithm-checkdigits-m10_004"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m10_004/"
description: "CheckDigits::M10_004 – compute check digits for 2aus5, EAN, ILN, ISBN13, NVE"
---

<p>CheckDigits::M10_004 – compute check digits for 2aus5, EAN, ILN, ISBN13, NVE</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ean = CheckDigits('ean');
  if ($ean-&gt;is_valid('7622200004607')) {
        # do something
  }
  $cn = $ean-&gt;complete('762220000460');
  # $cn = '7622200004607'
  $cd = $ean-&gt;checkdigit('7622200004607');
  # $cd = '7'
  $bn = $ean-&gt;basenumber('7622200004607');
  # $bn = '762220000460'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning right all numbers are weighted alternatively 1 and 3 (that is the check digit is weighted 1).</dd> 
<dt>2.</dt> 
<dd>The sum of all products is computed.</dd> 
<dt>3.</dt> 
<dd>The sum of step 3 ist taken modulo 10.</dd> 
<dt>4.</dt> 
<dd>The check digit is the difference between 10 and the number from step 3.</dd>
</dl>
<p>To validate the total of the digits of all numbers inclusive check digit taken modulo 10 must be 0.</p> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of digits, spaces and hyphen and the last digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and concatenated to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits, spaces and hyphen.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the checkdigit of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>When invoked as &quot;CheckDigits('isbn13')&quot; the module checks whether the first three digits (the country code) are 978 or 979, the current (as of 2006) EAN country codes for books. If at any time other EAN country codes for ISBN-13 will be specified and the then responsible maintainer ignores this in the code, please send a friendly email.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>.</p>
