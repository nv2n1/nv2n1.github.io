---
title: "Algorithm::CheckDigits::MBase_002(3)"
name: "algorithm-checkdigits-mbase_002"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-mbase_002/"
description: "CheckDigits::MBase_002 – compute check digits for blood bags (DE), BZUe (DE), VAT Registration Number (DE)"
---

<p>CheckDigits::MBase_002 – compute check digits for blood bags (DE), BZUe (DE), VAT Registration Number (DE)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $bb = CheckDigits('blutbeutel');
  if ($bb-&gt;is_valid('2761011234567893')) {
        # do something
  }
  $cn = $bb-&gt;complete('276101123456789');
  # $cn = '2761011234567893'
  $cd = $bb-&gt;checkdigit('2761011234567893');
  # $cd = '3'
  $bn = $bb-&gt;basenumber('2761011234567893');
  # $bn = '276101123456789';</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Start with values P = 10, S = 0.</dd> 
<dt>2.</dt> 
<dd>Beginning left you do the following for all digits</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>S = (P + digit) modulo 10</dd> 
<dt>2.</dt> 
<dd>If S is 0 then S = 10.</dd> 
<dt>3.</dt> 
<dd>P = (2 * S) modulo 11</dd>
</dl> 
<dl> 
<dt>3.</dt> 
<dd>The check digit is (11 - P) modulo 10.</dd>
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
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>, <i>www.eurocode.org</i>.</p>
