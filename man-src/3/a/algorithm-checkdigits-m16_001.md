---
title: "Algorithm::CheckDigits::M16_001(3)"
name: "algorithm-checkdigits-m16_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m16_001/"
description: "CheckDigits::M16_001 – compute check digits for ISAN"
---

<p>CheckDigits::M16_001 – compute check digits for ISAN</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $isan = CheckDigits('isan');
  if ($isan-&gt;is_valid('123A567B8912E01A')) {
        # do something
  }
  $cn = $isan-&gt;complete('123A567B8912E01');
  # $cn = '123A567B8912E01A'
  $cd = $isan-&gt;checkdigit('123A567B8912E01A');
  # $cd = '4'
  $bn = $isan-&gt;basenumber('123A567B8912E01A');
  # $bn = '123A567B8912E01'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>&quot;a(1) = 16&quot; <p>&quot;b(i) = a(i) % 17 +d(i)&quot;, where d(i) is the decimal value of the hexdigit at position <i>i</i>.</p> <p>&quot;c(i) = b(i) % 16&quot;</p> <p>&quot;a(i) = c(i-1) * 2&quot;, for <i>i</i> greater than 1</p> </dd> 
<dt>2.</dt> 
<dd>Beginning left for each <i>i</i> = 1..16, &quot;a&quot;, &quot;b&quot;, &quot;c&quot; are computed.</dd> 
<dt>3.</dt> 
<dd>The check digit is the value for &quot;d(16)&quot; where &quot;c(16)&quot; equals 1.</dd> 
<dt>4.</dt> 
<dd>The check digit is appended as hexadecimal value to the number.</dd>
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
