---
title: "Algorithm::CheckDigits::M11_012(3)"
name: "algorithm-checkdigits-m11_012"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m11_012/"
description: "CheckDigits::M11_012 – compute check digits for Bundeswehrpersonenkennnummer (DE)"
---

<p>CheckDigits::M11_012 – compute check digits for Bundeswehrpersonenkennnummer (DE)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $bwpk = CheckDigits('bwpk_de');
  if ($bwpk-&gt;is_valid('151058-D-20711')) {
        # do something
  }
  $cn = $bwpk-&gt;complete('151058-D-2071');
  # $cn = '151058-D-20711'
  $cd = $bwpk-&gt;checkdigit('151058-D-20711');
  # $cd = '1'
  $bn = $bwpk-&gt;basenumber('151058-D-20711');
  # $bn = '151058-D-2071';</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>1.</dt> 
<dd>Beginning left all digits are weighted 2,3,4,5,6,7,1,6,7,2,3. Letters are replaced according to the following table:  <pre>  my %table_to = (
        A =&gt; 12, B =&gt; 14, C =&gt; 16, D =&gt; 18, E =&gt; 20,
        F =&gt; 22, G =&gt; 24, H =&gt; 26, I =&gt; 28, J =&gt; 6,
        K =&gt; 8, L =&gt; 10, M =&gt; 12, N =&gt; 14, O =&gt; 16,
        P =&gt; 18, Q =&gt; 20, R =&gt; 22, S =&gt; 4, T =&gt; 6,
        U =&gt; 8, V =&gt; 10, W =&gt; 12, X =&gt; 14, Y =&gt; 16,
        Z =&gt; 18,
  );
    </pre> </dd> 
<dt>2.</dt> 
<dd>The weighted digits are added.</dd> 
<dt>3.</dt> 
<dd>The sum from step 2 is taken modulo 11.</dd> 
<dt>4.</dt> 
<dd>The checksum is 11 minus the sum from step 3. <p>If the difference is 10, the checkdigit is 0.</p> <p>If the difference is 11, the checkdigit is 1.</p> </dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers, letters and hyphens and the rightmost digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and appended to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits, hyphens and spaces.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the check digits of $number if $number has valid check digits. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>,</p>
