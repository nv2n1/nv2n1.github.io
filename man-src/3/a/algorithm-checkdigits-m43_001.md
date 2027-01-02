---
title: "Algorithm::CheckDigits::M43_001(3)"
name: "algorithm-checkdigits-m43_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m43_001/"
description: "CheckDigits::M43_001 – compute check digits for Code-39"
---

<p>CheckDigits::M43_001 – compute check digits for Code-39</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $c39 = CheckDigits('code_39');
  if ($c39-&gt;is_valid('AB-123K')) {
        # do something
  }
  $cn = $c39-&gt;complete('AB-123');
  # $cn = 'AB-123K'
  $cd = $c39-&gt;checkdigit('AB-123K');
  # $cd = 'K'
  $bn = $c39-&gt;basenumber('AB-123K');
  # $bn = 'AB-123'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>After replacing all non numeric letters with their respective values, the sum of all numbers is computers</dd> 
<dt>2.</dt> 
<dd>The checkdigit is the sum from step 1 taken modulo 43.</dd>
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
