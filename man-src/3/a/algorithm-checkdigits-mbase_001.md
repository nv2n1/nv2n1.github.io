---
title: "Algorithm::CheckDigits::MBase_001(3)"
name: "algorithm-checkdigits-mbase_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-mbase_001/"
description: "CheckDigits::MBase_001 – compute check digits for UPC (US)"
---

<p>CheckDigits::MBase_001 – compute check digits for UPC (US)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $rv = CheckDigits('upc');
  if ($rv-&gt;is_valid('012345678905')) {
        # do something
  }
  $cn = $rv-&gt;complete('01234567890');
  # $cn = '012345678905'
  $cd = $rv-&gt;checkdigit('012345678905');
  # $cd = '5'
  $bn = $rv-&gt;basenumber('012345678905');
  # $bn = '01234567890'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Add all digits in odd-numbered positions.</dd> 
<dt>2.</dt> 
<dd>Multiply the sum from step 1 with 3.</dd> 
<dt>3.</dt> 
<dd>Add all digits in even-numbered positions.</dd> 
<dt>4.</dt> 
<dd>Add the product from step 2 and the sum from step 3.</dd> 
<dt>5.</dt> 
<dd>If the sum from step 4 is 0 modulo 10, the check digit is 0. Else the check digit is 10 minus the sum from step 4 taken modulo 10.</dd>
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
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>THANKS</h2>
<p>Aaron W. West pointed me to a fault in the computing of the check digit.</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>, <i>www.export911.com/e911/coding/upcChar.htm</i>, <i>www.adams1.com/pub/russadam/upccode.html</i>, <i>http://www.upcdatabase.com</i>.</p>
