---
title: "Algorithm::CheckDigits::M11_003(3)"
name: "algorithm-checkdigits-m11_003"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_003/"
description: "CheckDigits::M11_003 – compute check digits for PKZ (GDR)"
---

<p>CheckDigits::M11_003 – compute check digits for PKZ (GDR)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $pkz = CheckDigits('pkz');
  if ($pkz-&gt;is_valid('150765400354')) {
        # do something
  }
  $cn = $pkz-&gt;complete('15076540035');
  # $cn = '150765400354'
  $cd = $pkz-&gt;checkdigit('150765400354');
  # $cd = '4'
  $bn = $pkz-&gt;basenumber('150765400354');
  # $bn = '150765400354'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>The checkdigit is set to 0.</dd> 
<dt>2.</dt> 
<dd>From right to left the digits are weighted (multiplied) with 2,4,8,5,10,9,7,3,6,1,2,4.</dd> 
<dt>3.</dt> 
<dd>The products are added.</dd> 
<dt>4.</dt> 
<dd>The sum of step 3 is taken modulo 11.</dd> 
<dt>5.</dt> 
<dd>The value of step 4 is added to a multiple (0..9) of the weight of the checkdigit (2).</dd> 
<dt>6.</dt> 
<dd>The sum of step 5 is taken modulo 11.</dd> 
<dt>7.</dt> 
<dd>The checkdigit is the multiple of the weight of the checkdigit where the value of step 6 equals 10.</dd> 
<dt>8.</dt> 
<dd>If there can't be reached a value of 10 in step 6, the number cannot be taken as a PKZ.</dd>
</dl>
<p>To validate a PKZ apply steps 2 to 4 to the complete number.</p> <h3>METHODS</h3>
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
