---
title: "Algorithm::CheckDigits::M11_007(3)"
name: "algorithm-checkdigits-m11_007"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_007/"
description: "CheckDigits::M11_007 – compute check digits for VAT Registration Number (FI)"
---

<p>CheckDigits::M11_007 – compute check digits for VAT Registration Number (FI)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ustid = CheckDigits('ustid_fi');
  if ($ustid-&gt;is_valid('13669598')) {
        # do something
  }
  $cn = $ustid-&gt;complete('1366959');
  # $cn = '13669598'
  $cd = $ustid-&gt;checkdigit('13669598');
  # $cd = '8'
  $bn = $ustid-&gt;basenumber('13669598');
  # $bn = '1366959';</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning left every digit is weighted with 7,9,10,5,8,4,2.</dd> 
<dt>2.</dt> 
<dd>The weighted digits are added.</dd> 
<dt>3.</dt> 
<dd>The sum from step 2 is taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>The checkdigit is 11 minus the sum from step 3. Is the difference 10, the number won't be taken. If the difference is 11, the checkdigit is 0.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of digits and the rightmost digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and appended to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the check digits of $number if $number has valid check digits. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>http://www.pruefziffernberechnung.de/U/USt-IdNr.shtml#PZFI</i> (german)</p>
