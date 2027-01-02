---
title: "Algorithm::CheckDigits::MXX_001(3)"
name: "algorithm-checkdigits-mxx_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-mxx_001/"
description: "CheckDigits::MXX_001 – compute check digits for german Personalausweis (pa_de) or ABA routing numbers (aba_rn)"
---

<p>CheckDigits::MXX_001 – compute check digits for german Personalausweis (pa_de) or ABA routing numbers (aba_rn)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $pa = CheckDigits('pa_de');
  if ($pa-&gt;is_valid('2406055684D&lt;&lt;6810203&lt;0705109&lt;6')) {
        # do something
  }
  if ($pa-&gt;is_valid('2406055684') {
        # do_something
  }
  $cn = $pa-&gt;complete('240605568_D&lt;&lt;681020_&lt;070510_&lt;_');
  # $cn = '2406055684D&lt;&lt;6810203&lt;0705109&lt;6'
  $cd = $pa-&gt;checkdigit('2406055684D&lt;&lt;6810203&lt;0705109&lt;6');
  # $cd = '6'
  $bn = $pa-&gt;basenumber('2406055684D&lt;&lt;6810203&lt;0705109&lt;6');
  # $bn = '240605568_D&lt;&lt;681020_&lt;070510_&lt;_'
  $aba = CheckDigits('aba_rn');
  if ($aba-&gt;is_valid('789456124')) {
       # do something
  }</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning left all digits are weighted with 7,3,1,7,3,1,... for <i>pa_de</i> or 3,7,1,3,7,1,3,7,1 for <i>aba_rn</i>.</dd> 
<dt>2.</dt> 
<dd>The sum of those products is computed.</dd> 
<dt>3.</dt> 
<dd>For <i>pa_de</i> the checksum is the last digit of the sum from step 2 (modulo 10). <p>For <i>aba_rn</i> the checksum is the difference of the sum from step 2 to the next multiple of 10.</p> </dd> 
<dt>4.</dt> 
<dd>For the german Personalausweis step 1 to 3 is performed for every part of the number and for all 3 parts including the particular checkdigit to compute the total checksum. <p>If the number solely consists of digits, the checksum is just computed once according to algorithm given above.</p> </dd>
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
<p>Aaron W. West pointed me to a fault in the computing of the check digit. Jim Hickstein made me aware of the ABA routing numbers.</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>, <i>http://answers.google.com/answers/threadview/id/43619.html</i>, <i>http://www.brainjar.com/js/validation/</i></p>
