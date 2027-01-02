---
title: "Algorithm::CheckDigits::M10_008(3)"
name: "algorithm-checkdigits-m10_008"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-m10_008/"
description: "CheckDigits::M10_008 – compute check digits for Sedol (GB)"
---

<p>CheckDigits::M10_008 – compute check digits for Sedol (GB)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $sedol = CheckDigits('sedol');
  if ($sedol-&gt;is_valid('0123457')) {
        # do something
  }
  $cn = $sedol-&gt;complete('012345');
  # $cn = '0123457'
  $cd = $sedol-&gt;checkdigit('0123457');
  # $cd = '7'
  $bn = $sedol-&gt;basenumber('0123457');
  # $bn = '012345'</code></pre><h2>DESCRIPTION</h2>
<p>Prior to March 2004 SEDOL codes solely consisted of numbers. Since March 2004 SEDOL codes are a 7 character alphanumeric code.</p>
<p>The structure of the alphanumeric SEDOL codes is one alpha character followed by 5 alphanumeric characters followed by the numerical check digit.</p>
<dl> 
<dt>Alpha characters are B-Z excluding vowels.</dt> 
 
<dt>Alphanumerical characters are 0-9, B-Z excluding vowels.</dt> 
 
<dt>Numerical Characters are 0-9.</dt> 

</dl>
<p>No SEDOL code will be issued without the first alpha character. Active numerical SEDOL codes issued prior to March 2004 remain valid.</p> <h3>ALGORITHM</h3>
<dl> 
<dt>0</dt> 
<dd>All characters are assigned a numerical value from 0 to 35 where the characters '0' to '9' get 0 to 9, 'B' to 'Z' get 11 to 35 with the position of the vowels kept empty (for instance 'D' gets 13, 'F' gets 15).</dd> 
<dt>1</dt> 
<dd>Beginning left all numbers are weighted with 1,3,1,7,3,9 and 1 (checkdigit)</dd> 
<dt>2</dt> 
<dd>The sum of all products is computed.</dd> 
<dt>3</dt> 
<dd>The check digit is the difference of the sum from step 3 to the next multiple of 10.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if $number consists solely of numbers and the last digit is a valid check digit according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check digit for $number is computed and concatenated to the end of $number. <p>Returns the complete number with check digit or '' if $number does not consist solely of digits and spaces.</p> <p>This function always returns the SEDOL code in upper case.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> <p>This function always returns the SEDOL base number in upper case.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the checkdigit of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.londonstockexchange.com</i> Masterfile technical specifications V7.0.</p>
