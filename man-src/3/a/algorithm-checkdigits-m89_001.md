---
title: "Algorithm::CheckDigits::M89_001(3)"
name: "algorithm-checkdigits-m89_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m89_001/"
description: "CheckDigits::M89_001 – compute check digits for VAT Registration Number (LU)"
---

<p>CheckDigits::M89_001 – compute check digits for VAT Registration Number (LU)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ustid = CheckDigits('ustid_lu');
  if ($ustid-&gt;is_valid('13669580')) {
        # do something
  }
  $cn = $ustid-&gt;complete('136695');
  # $cn = '13669580'
  $cd = $ustid-&gt;checkdigit('13669580');
  # $cd = '80'
  $bn = $ustid-&gt;basenumber('13669580');
  # $bn = '136695'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>The checksum is the whole number taken modulo 89.</dd>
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
