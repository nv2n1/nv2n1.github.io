---
title: "Algorithm::CheckDigits::M11_017(3)"
name: "algorithm-checkdigits-m11_017"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_017/"
description: "CheckDigits::M11_017 – compute check digits for EC-No, EINECS, ELINCS"
---

<p>CheckDigits::M11_017 – compute check digits for EC-No, EINECS, ELINCS</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $ecno = CheckDigits('ecno');
  if ($ecno-&gt;is_valid('200-236-6')) {
        # do something
  }
  $cn = $ecno-&gt;complete('200-236-');
  # $cn = '200-236-6'
  $cd = $ecno-&gt;checkdigit('200-236-6');
  # $cd = '6'
  $bn = $ecno-&gt;basenumber('200-236-6');
  # $bn = '200-236-'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>From left to right all digits are multiplied with their position in the sequence.</dd> 
<dt>2.</dt> 
<dd>The sum of all products is computed.</dd> 
<dt>3.</dt> 
<dd>The sum of step 2 is taken modulo 11. <p>The checkdigit is the last digit of the result.</p> </dd>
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
<p>perl, CheckDigits, <i>http://en.wikipedia.org/wiki/EC-No</i>.</p>
