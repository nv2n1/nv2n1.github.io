---
title: "Algorithm::CheckDigits::M23_001(3)"
name: "algorithm-checkdigits-m23_001"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m23_001/"
description: "CheckDigits::M23_001 – compute check digits for DNI (ES)"
---

<p>CheckDigits::M23_001 – compute check digits for DNI (ES)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $dni = CheckDigits('dni_es');
  if ($dni-&gt;is_valid('54362315K')) {
        # do something
  }
  $cn = $dni-&gt;complete('54362315');
  # $cn = '54362315K'
  $cd = $dni-&gt;checkdigit('54362315K');
  # $cd = 'K'
  $bn = $dni-&gt;basenumber('54362315K');
  # $bn = '54362315'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>The checkdigit is the whole number taken modulo 23 and coded according to a keytable.</dd>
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
