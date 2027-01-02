---
title: "Algorithm::CheckDigits::M09_001(3)"
name: "algorithm-checkdigits-m09_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m09_001/"
description: "CheckDigits::M09_001 – compute check digits for Euro notes"
---

<p>CheckDigits::M09_001 – compute check digits for Euro notes</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $euro = CheckDigits('euronote');
  if ($euro-&gt;is_valid('X07738250357')) {
        # do something
  }
  $cn = $euro-&gt;complete('X0773825035');     # $cn = 'X07738250357'
  $cd = $euro-&gt;checkdigit('X07738250357'); # $cd = '7'
  $bn = $euro-&gt;basenumber('X07738250357'); # $bn = 'X0773825035'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Letters are replaced with their position in the alphabet ('A' = 1, ...).</dd> 
<dt>2.</dt> 
<dd>The total of the digits of all numbers is computed.</dd> 
<dt>3.</dt> 
<dd>This sum is taken modulo 9.</dd> 
<dt>4.</dt> 
<dd>The check digit is the difference between 8 and the number of step 3.</dd>
</dl>
<p>To validate the last digit of the total of the digits of all numbers inclusive check digit must be 8.</p> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers and the last digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and concatenated to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the checkdigit of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>.</p>
