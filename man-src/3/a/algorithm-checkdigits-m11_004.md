---
title: "Algorithm::CheckDigits::M11_004(3)"
name: "algorithm-checkdigits-m11_004"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_004/"
description: "CheckDigits::M11_004 – compute check digits for CPF (BR), Titulo Eleitoral (BR)"
---

<p>CheckDigits::M11_004 – compute check digits for CPF (BR), Titulo Eleitoral (BR)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $cpf = CheckDigits('cpf');
  if ($cpf-&gt;is_valid('043.033.407-90')) {
        # do something
  }
  $cn = $cpf-&gt;complete('043.033.407-');
  # $cn = '043.033.407-90'
  $cd = $cpf-&gt;checkdigit('043.033.407-90');
  # $cd = '90'
  $bn = $cpf-&gt;basenumber('043.033.407-90');
  # $bn = '043.033.407-'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>From left to right all digits are multiplied with their position in the sequence.</dd> 
<dt>2.</dt> 
<dd>The sum of all products is computed.</dd> 
<dt>3.</dt> 
<dd>The sum of step 2 is taken modulo 11. <p>a) If the result is 0 or 1 the checkdigit is 0</p> <p>b) otherwise the checkdigit is 11 minus the result.</p> </dd> 
<dt>4.</dt> 
<dd>The first checkdigit is appended to the number and step 1 to 3 are repeated.</dd>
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
