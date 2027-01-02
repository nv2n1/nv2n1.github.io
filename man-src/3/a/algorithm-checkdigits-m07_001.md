---
title: "Algorithm::CheckDigits::M07_001(3)"
name: "algorithm-checkdigits-m07_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m07_001/"
description: "CheckDigits::M07_001 – compute check digits modulo 7 method 1"
---

<p>CheckDigits::M07_001 – compute check digits modulo 7 method 1</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $m001 = CheckDigits('m001');
  if ($m001-&gt;is_valid('1234567892')) {
        # do something
  }
  $cn = $m001-&gt;complete('123456789');    # $cn = '1234567892'
  $cd = $m001-&gt;checkdigit('1234567892'); # $cd = '2'
  $bn = $m001-&gt;basenumber('1234567892'); # $bn = '123456789'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>All digits are added.</dd> 
<dt>2.</dt> 
<dd>All digits at even positions are added.</dd> 
<dt>3.</dt> 
<dd>The sum of step 1 and 2 is taken modulo 7.</dd> 
<dt>4.</dt> 
<dd>This is the check digit.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers and the last digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and concatenated to the end of $number. <p>Returns the complete number with check digit or undef if $number does not consist solely of digits.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return undef otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the check digit belonging to $number or undef if $number does not consist solely of digits.</dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, <i>www.pruefziffernberechnung.de</i>.</p>
