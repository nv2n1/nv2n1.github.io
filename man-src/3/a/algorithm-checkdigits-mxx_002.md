---
title: "Algorithm::CheckDigits::MXX_002(3)"
name: "algorithm-checkdigits-mxx_002"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-mxx_002/"
description: "CheckDigits::MXX_002 – compute check digits for CAS"
---

<p>CheckDigits::MXX_002 – compute check digits for CAS</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $cas = CheckDigits('cas');
  if ($cas-&gt;is_valid('1333-74-0')) {
        # do something
  }
  $cn = $cas-&gt;complete('1333-74-');
  # $cn = '1333-74-0'
  $cd = $cas-&gt;checkdigit('1333-74-0');
  # $cd = '0'
  $bn = $cas-&gt;basenumber('1333-74-0');
  # $bn = '1333-74-'</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning right with the second digit all digits are weighted ascending starting with 1.</dd> 
<dt>2.</dt> 
<dd>The sum of those products is computed.</dd> 
<dt>3.</dt> 
<dd>The checksum is the last digit of the sum from step 2 (modulo 10).</dd>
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
<p>Aaron W. West pointed me to a fault in the computing of the check digit.</p>
<p>HERMIER Christophe made me aware that CAS is now assigning 10-digit CAS Registry Numbers (<i>http://www.cas.org/newsevents/10digitrn.html</i>)</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>, <i>www.cas.org</i> <i>http://www.cas.org/expertise/cascontent/registry/checkdig.html</i></p>
