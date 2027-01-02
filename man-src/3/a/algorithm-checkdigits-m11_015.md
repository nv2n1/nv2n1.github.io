---
title: "Algorithm::CheckDigits::M11_015(3)"
name: "algorithm-checkdigits-m11_015"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_015/"
description: "CheckDigits::M11_015 – compute check digits for ESR5 (CH)"
---

<p>CheckDigits::M11_015 – compute check digits for ESR5 (CH)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ustid = CheckDigits('esr5_ch');
  if ($ustid-&gt;is_valid('050001000012000 241170032660178 10304')) {
        # do something
  }
  $cn = $ustid-&gt;complete('0001000012000 241170032660178 10304');
  # $cn = '050001000012000 241170032660178 10304'
  $cd = $ustid-&gt;checkdigit('0001000012000 241170032660178 10304');
  # $cd = '05'
  $bn = $ustid-&gt;basenumber('050001000012000 241170032660178 10304');
  # $bn = '0001000012000 241170032660178 10304';</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning right all digits are weighted with the repeating sequence 2, 3, 4, 5, 6, 7.</dd> 
<dt>2.</dt> 
<dd>The weighted digits are added.</dd> 
<dt>3.</dt> 
<dd>The sum from step 2 is taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>The checkdigit is 11 minus the sum from step 3. If the difference is 11, the checkdigit is 00.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers (with or without space between them) and the first two digits are valid check digits according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and inserted before the $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits, spaces.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the check digits of $number if $number has valid check digits. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>http://www.pruefziffernberechnung.de/E/Einzahlungsschein-CH.shtml</i> (german), <i>http://www.sic.ch/de/dl_tkicch_dta.pdf</i>, page 52 (german)</p>
