---
title: "Algorithm::CheckDigits::M23_002(3)"
name: "algorithm-checkdigits-m23_002"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m23_002/"
description: "CheckDigits::M23_002 – compute check digits for Tax Identification Number (IE)"
---

<p>CheckDigits::M23_002 – compute check digits for Tax Identification Number (IE)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $dni = CheckDigits('tin_ie');
  if ($dni-&gt;is_valid('8473625E')) {
        # do something
  }
  $cn = $dni-&gt;complete('1234567.W');
  # $cn = '1234567TW'
  $cd = $dni-&gt;checkdigit('1234577IA');
  # $cd = 'I'
  $bn = $dni-&gt;basenumber('1234577WW');
  # $bn = '1234577.W'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<p>The irish TIN (Tax Identification Number) or VAT Regstration Number consists of 7 digits, a letter in the range from 'A' - 'W' as checksum, and an optionally letter in the range from 'A' - 'I' or the letter 'W'.</p>
<dl> 
<dt>1.</dt> 
<dd>In reverse order, each digit is multiplied by a weight started at 2. (i.e. the number left from the check digit is multiplied with 2, the next with 3 and so on).</dd> 
<dt>2.</dt> 
<dd>If there is an optional letter following the checksum letter (position 9), this letter is mapped to a numeric value based on the following mapping: &quot;A&quot; = 1, &quot;B&quot; = 2, ... &quot;H&quot; = 8, &quot;I&quot; = 9. &quot;W&quot; or absence of this letter means a value of 0. This numeric value is multiplied with 9.</dd> 
<dt>3.</dt> 
<dd>All products from step 1 and 2 are added.</dd> 
<dt>4.</dt> 
<dd>The check digit is the sum from step 3 modulo 23. This number is expressed as the corresponding letter from the alphabet where A-V correspond to 1-22 and W stands for check digit 0.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number complies with the rules given above and there is a valid check digit at position eight. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and inserted at position eight of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits and an optional letter at position nine.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. As a placeholder for the checksum a point ('.') is inserted at position eight when the checksum contains the optional letter at position nine. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the checkdigit of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>https://ec.europa.eu/taxation_customs/tin/</i></p>
