---
title: "Algorithm::CheckDigits::M11_009(3)"
name: "algorithm-checkdigits-m11_009"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_009/"
description: "CheckDigits::M11_009 – compute check digits NRIC (SG)"
---

<p>CheckDigits::M11_009 – compute check digits NRIC (SG)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $nric = CheckDigits('nric_sg');
  if ($nric-&gt;is_valid('S1234567D')) {
        # do something
  }
  $cn = $nric-&gt;complete('S1234567');
  # $cn = 'S1234567D'
  $cd = $nric-&gt;checkdigit('S1234567D');
  # $cd = 'D'
  $bn = $nric-&gt;basenumber('S1234567D');
  # $bn = 'S1234567';</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning left every digit is weighted with 2, 7, 6, 5, 4, 3, 2</dd> 
<dt>2.</dt> 
<dd>The weighted digits are added.</dd> 
<dt>3.</dt> 
<dd>The sum from step 2 is taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>The checkdigit is 11 minus the sum from step 3 converted to a character according to the following table:  <pre>  @cd = ('','A','B','C','D','E','F','G','H','I','Z','J', );
    </pre> </dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists of seven digits (optional preceded by a letter out of 'F', 'G', 'S', 'T') followed by a valid letter according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check letter for $number is computed and appended to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits and letters.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns '' if $number is valid. <p>Return undef otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>,</p>
