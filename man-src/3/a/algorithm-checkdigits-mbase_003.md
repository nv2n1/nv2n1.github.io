---
title: "Algorithm::CheckDigits::MBase_003(3)"
name: "algorithm-checkdigits-mbase_003"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits-mbase_003/"
description: "CheckDigits::MBase_003 – compute check digits for SICI (Serial Item and Contribution Identifier)"
---

<p>CheckDigits::MBase_003 – compute check digits for SICI (Serial Item and Contribution Identifier)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::CheckDigits;
  $sici = CheckDigits('sici');
  if ($sici-&gt;is_valid('0784-8679(20040308)6:&lt;138&gt;2.0.TX;2-H')) {
        # do something
  }
  $cn = $sici-&gt;complete('0784-8679(20040308)6:&lt;138&gt;2.0.TX;2-');
  # $cn = '0784-8679(20040308)6:&lt;138&gt;2.0.TX;2-H'
  $cd = $sici-&gt;checkdigit('0784-8679(20040308)6:&lt;138&gt;2.0.TX;2-H');
  # $cd = 'H'
  $bn = $sici-&gt;basenumber('0784-8679(20040308)6:&lt;138&gt;2.0.TX;2-H');
  # $bn = '0784-8679(20040308)6:&lt;138&gt;2.0.TX;2-';</code></pre><h2>DESCRIPTION</h2> <h3>ALGORITHM</h3>
<dl> 
<dt>0</dt> 
<dd>In the string describing the number all letters (A-Z) are replaced with numbers 10-35 accordingly. All other non-numbers are replaced by 36.</dd> 
<dt>1</dt> 
<dd>Beginning right the numbers at all odd positions are added.</dd> 
<dt>2</dt> 
<dd>The sum from step 1 is multiplied by 3.</dd> 
<dt>3</dt> 
<dd>Beginning right the numbers at all even positions are added.</dd> 
<dt>4</dt> 
<dd>The sums from step 2 and 3 are added.</dd> 
<dt>5</dt> 
<dd>The sum from step 4 is taken modulo 37.</dd> 
<dt>6</dt> 
<dd>The checksum is 37 minus the sum from step 5 where numbers from 10 to 35 are represented by 'A' to 'Z' accordingly and 36 is represented by '#'.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true only if the last letter is a valid check letter according to the algorithm given above. <p>Returns false otherwise,</p> </dd> 
<dt>complete($number)</dt> 
<dd>The check letter for $number is computed and appended the end of $number. <p>Returns the complete number with check letter or ''.</p> </dd> 
<dt>basenumber($number)</dt> 
<dd>Returns the basenumber of $number if $number has a valid check digit. <p>Return '' otherwise.</p> </dd> 
<dt>checkdigit($number)</dt> 
<dd>Returns the check letter of $number if $number has valid check digits. <p>Return '' otherwise.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;&lt;mamawe@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perl, CheckDigits, <i>www.pruefziffernberechnung.de</i>, <i>http://sunsite.berkeley.edu/SICI/sici.pdf</i></p>
