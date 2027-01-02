---
title: "Algorithm::CheckDigits::M11_011(3)"
name: "algorithm-checkdigits-m11_011"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_011/"
description: "CheckDigits::M11_011 – compute check digits for VAT Registration Number (NL)"
---

<p>CheckDigits::M11_011 – compute check digits for VAT Registration Number (NL)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ustid = CheckDigits('ustid_nl');
  if ($ustid-&gt;is_valid('123456782')) {
        # do something
  }
  if ($ustid-&gt;is_valid('123456782B04')) {
        # do something
  }
  $cn = $ustid-&gt;complete('12345678');
  # $cn = '123456782'
  $cn = $ustid-&gt;complete('12345678.B04');
  # $cn = '123456782B04'
  $cd = $ustid-&gt;checkdigit('123456782');
  # $cd = '2'
  $cd = $ustid-&gt;checkdigit('123456782B04');
  # $cd = '2'
  $bn = $ustid-&gt;basenumber('123456782');
  # $bn = '12345678';
  $bn = $ustid-&gt;basenumber('123456782B04');
  # $bn = '12345678.B04';</code></pre><h2>DESCRIPTION</h2>
<p>This VATRN has 12 &quot;digits&quot;, the third last must be a <i>B</i>, the fourth last is the checkdigit. I don't know anything about the meaning of the last two digits.</p>
<p>You may use the whole VATRN or only the first eight digits to compute the checkdigit with this module.</p> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning right with the digit before the checkdigit all digits are weighted with their position. I.e. the digit before the checkdigit is multiplied with 2, the next with 3 and so on.</dd> 
<dt>2.</dt> 
<dd>The weighted digits are added.</dd> 
<dt>3.</dt> 
<dd>The sum from step 2 is taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>If the sum from step 3 is 10, the number is discarded.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if the first eight positions of $number consist solely of digits (maybe followed by 'B' and to further digits) and the eighth digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and inserted at position eight of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits a dot and maybe 'B' at the ninth position.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the check digits of $number if $number has valid check digits. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>,</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2020 by Mathias Weidner</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
