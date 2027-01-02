---
title: "Math::BaseCnv(3)"
name: "math-basecnv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-basecnv/"
description: "Math::BaseCnv – basic functions to CoNVert between number Bases"
---

<p>Math::BaseCnv – basic functions to CoNVert between number Bases</p> <h2>VERSION</h2>
<p>This documentation refers to version 1.14 of Math::BaseCnv, which was released on Sat Jul 30 06:44:28:46 -0500 2016.</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use strict;use warnings;use utf8;use v5.10;use Math::BaseCnv;
              # CoNVert     63 from base-10 (decimal) to base- 2 (binary )
  my $binary__63 = cnv(     63 , 10,  2 );
              # CoNVert 111111 from base- 2 (binary ) to base-16 (HEX    )
  my $HEX_____63 = cnv( 111111 ,  2, 16 );
              # CoNVert     3F from base-16 (HEX    ) to base-10 (decimal)
  my $decimal_63 = cnv(    '3F', 16, 10 );
  say "63 dec-&gt;bin $binary__63 bin-&gt;HEX $HEX_____63 HEX-&gt;dec $decimal_63";</code></pre><h2>DESCRIPTION</h2>
<p>BaseCnv provides a few simple functions for converting between arbitrary number bases. You're probably better off using Michael Robinton's Math::Base::Convert benchmarked high-performance Perl modules. Another object syntax for number-base conversion is Ken Williams' fine Math::BaseCalc module.</p> <h2>PURPOSE</h2>
<p>The reason I created BaseCnv was that I needed a simple way to convert quickly between the 3 number bases I use most (10, 16, and 64). It turned out that it was trivial to handle any arbitrary number base that is represented as characters. High-bit ASCII has proven somewhat problemmatic but at least BaseCnv can simply and reliably convert between any possible base between 2 and 64 (or 96). I'm happy with it and employ <b>b64()</b> in places I probably shouldn't now.</p> <h2>USAGE</h2> <h3>cnv($numb[,$from[,$tobs]])</h3>
<p>CoNVert the number contained in $numb from its current number base ($from) into the result number base ($tobs).</p>
<p><b>When only </b><b>$numb</b><b> is provided as a parameter:</b></p>
<p>If $numb only contains valid decimal (base 10) digits, it will be converted to HEXADECIMAL (base 16).</p>
<p>If $numb only contains valid hexadecimal (base 16) digits or begins with '0x', it will be it will be converted to decimal (base 10).</p>
<p><b>When only </b><b>$numb</b><b> and </b><b>$from</b><b> are provided as parameters:</b></p>
<p><b>cnv()</b> assumes that $numb is already in decimal format and uses $from as the $tobs.</p>
<p><b>When all three parameters are provided:</b></p>
<p>The normal (and most clear) usage of <b>cnv()</b> is to provide all three parameters where $numb is converted from $from base to $tobs.</p>
<p><b>cnv()</b> is the only function that is exported from a normal 'use Math::BaseCnv;' command. The other functions below can be imported to local namespaces explicitly or with the following tags:</p>

<pre>  :all - every function described here
  :heX - only cnv(), dec(), heX(), and HEX()
  :b64 - only cnv(), b10(), b64(), and b64sort()
  :dig - only dig() and diginit()
  :sfc - only summ(), fact(), and choo()
</pre> <h3>b10($b64n)</h3>
<p>A shortcut to convert the number given as a parameter ($b64n) from base 64 to decimal (base 10).</p> <h3>b64($b10n)</h3>
<p>A shortcut to convert the number given as a parameter ($b10n) from decimal (base 10) to base 64.</p> <h3>b64sort(@b64s)</h3>
<p>A way to sort b64 strings as though they were decimal numbers.</p> <h3>dec($b16n)</h3>
<p>A shortcut to convert the number given as a parameter ($b16n) from hexadecimal (base 16) to decimal (base 10).</p> <h3>HEX($b10n)</h3>
<p>A shortcut to convert the number given as a parameter ($b10n) from decimal (base 10) to HEXADECIMAL (base 16) uppercase.</p> <h3>heX($b10n)</h3>
<p>A shortcut to convert the number given as a parameter ($b10n) from decimal (base 10) to hexadecimal (base 16) lowercase.</p>
<p>Please read the &quot;NOTES&quot; regarding <b>heX()</b>.</p> <h3>dig(\@newd)</h3>
<p>Assign the new digit character list to be used in place of the default one. <b>dig()</b> can also alternately accept a string name matching one of the following predefined digit sets:</p>

<pre>  'bin' =&gt; ['0', '1'],
  'dna' =&gt; ['a', 'c', 'g', 't'],
  'DNA' =&gt; ['A', 'C', 'G', 'T'],
  'oct' =&gt; ['0'..'7'],
  'dec' =&gt; ['0'..'9'],
  'heX' =&gt; ['0'..'9', 'a'..'f'],
  'HEX' =&gt; ['0'..'9', 'A'..'F'],
  'b36' =&gt; ['0'..'9', 'a'..'z'],
  'B36' =&gt; ['0'..'9', 'A'..'Z'],
  'b62' =&gt; ['0'..'9', 'a'..'z', 'A'..'Z'],
  'b64' =&gt; ['0'..'9', 'A'..'Z', 'a'..'z', '.', '_'], # month:C:12 day:V:31
  'm64' =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '+', '/'], # 0-63 from MIME::Base64
  'iru' =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '[', ']'], # P10 server-server protocol used by IRCu daemon
  'url' =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '-', '_'], # MIME::Base64::URLSafe (avoid %2B %2F expansions)
  'rgx' =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '!', '-'], # ReGular eXpression variant
  'id0' =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '_', '-'], # IDentifier style 0
  'id1' =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '.', '_'], # IDentifier style 1
  'xnt' =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '.', '-'], # XML Name Tokens (Nmtoken)
  'xid' =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '_', ':'], # XML identifiers (Name   )
  'sxl' =&gt; ['?', '@', 'A'..'Z', '[','\\', ']', '^',  # Sixel Base64 from VT100.Net
            '_', '`', 'a'..'z', '{', '|', '}', '~'],
  'b85' =&gt; ['0'..'9', 'A'..'Z', 'a'..'z', '!', '#',  # RFC 1924 for IPv6 addresses like in Math::Base85
            '$', '%', '&amp;', '(', ')', '*', '+', '-',
            ';', '&lt;', '=', '&gt;', '?', '@', '^', '_',
            '`', '{', '|', '}', '~'               ],
  'asc' =&gt; [' ', '!', '&quot;', '#', '$', '%', '&amp;', &quot;'&quot;,  # Base96 7-bit printable 0x20 (space) - 0x7F
            '(', ')', '*', '+', ',', '-', '.', '/',  #   (tilde ~) 'ascii' from Math::Base::Convert
            '0'..'9', ':', ';', '&lt;', '=', '&gt;', '?',
            '@', 'A'..'Z', '[','\\', ']', '^', '_',
            '`', 'a'..'z', '{', '|', '}', '~'     ],
  'b96' =&gt; ['0'..'9', 'A'..'Z', 'a'..'z', '.', '_',  # Base96 but starting with b64 characters
            ' ', '!', '&quot;', '#', '$', '%', '&amp;', &quot;'&quot;,
            '(', ')', '*', '+', ',', '-', '/', ':',
            ';', '&lt;', '=', '&gt;', '?', '@', '[','\\',
            ']', '^', '`', '{', '|', '}', '~'     ],
</pre>
<p>If no \@newd list or digit set name is provided as a parameter, <b>dig()</b> returns the current character list. It's fine to have many more characters in your current digit set than will be used with your conversions (e.g., using dig('b64') works fine for any <b>cnv()</b> call with $from and $tobs params less than or equal to 64).</p>
<p>An example of a \@newd parameter for a specified alternate digit set for base 9 conversions is:</p>

<pre>  dig( [ qw( n a c h o z   y u m ) ] );
</pre> <h3><b>diginit()</b></h3>
<p>Resets the used digit list to the initial default order of the predefined digit set: 'b64'. This is simply a shortcut for calling dig('b64') for reinitialization purposes.</p> <h3>summ($numb)</h3>
<p>A simple function to calculate a memoized BigInt summation of $numb down to 1.</p> <h3>fact($numb)</h3>
<p>A simple function to calculate a memoized BigInt factorial of $numb.</p> <h3>choo($ennn, $emmm)</h3>
<p>A simple function to calculate a memoized BigInt function of $ennn choose $emmm.</p> <h2>NOTES</h2>
<p>The Perl built-in <b>hex()</b> function takes a hex string as a parameter and returns the decimal value (FromBase = 16, ToBase = 10). This notation seems counter-intuitive to me since I prefer to read the code as though a <b>hex()</b> function will turn your parameter into hexadecimal (i.e., I think <b>hex()</b> should hexify your parameter but Perl's built-in does not.). I initially decided to invert the notation for my similar functions, but reconsidered the potential harm possible by introducing exported conflicting opposite behavior into other people's maybe crucial code, so I am falling back on unique casing with <b>heX()</b>.</p>
<p>My <b>b64()</b> function takes a decimal number as a parameter and returns the base64 equivalent (FromBase = 10, ToBase = 64) and my <b>b10()</b> function takes a base64 number (string) and returns the decimal value (FromBase = 64, ToBase = 10). My <b>heX()</b> function opposes Perl's built-in <b>hex()</b> (which is similar to my <b>dec()</b>).</p>
<p>Please think of my <b>dec()</b> and <b>heX()</b> functions as meaning decify and heXify. Also the pronunciation of <b>dec()</b> is 'dess' (not 'deck').</p>
<p>Error checking is minimal.</p>
<p>This module does not handle fractional number inputs because I like using the dot (.) character as a standard base64 digit since it makes for clean filenames.</p>
<p><b>summ()</b>, <b>fact()</b>, and <b>choo()</b> are general Math function utilities which are unrelated to number-base conversion but I didn't feel like making another separate module just for them so they snuck in here.</p>
<p>I hope you find Math::BaseCnv useful. TTFN.</p> <h2>CHANGES</h2>
<p>Revision history for Perl extension Math::BaseCnv:</p>
<dl> 
<dt>- 1.14 G7UM6iSk Sat Jul 30 06:44:28:46 -0500 2016</dt> 
<dd>* synchronized README and Changes to updated POD</dd> 
<dt>- 1.12 G7OMKBCn Sun Jul 24 20:11:12:49 -0500 2016</dt> 
<dd>* added digit set 'b96' as a reordering of 'asc'</dd> 
<dt>- 1.10 G7OMF3ZT Sun Jul 24 15:03:35:29 -0500 2016</dt> 
<dd>* added new digit sets from Math::Base::Convert <p>* switched all old <b>hex()</b> to distinct new <b>heX()</b> and updated POD to reflect</p> <p>* fixed META license to match POD and resolve issue: &lt;HTTPS://RT.CPAN.Org/Public/Bug/Display.html?id=60122&gt; (Thanks again xenoterracide.)</p> <p>* removed PT from VERSION to resolve issue: &lt;HTTPS://RT.CPAN.Org/Public/Bug/Display.html?id=60275&gt; (Thanks Alexandr.)</p> </dd> 
<dt>- 1.8.B59BrZX Mon May 9 11:53:35:33 2011</dt> 
<dd>* updated 'url' digit set to URLSafe to resolve &lt;HTTPS://RT.CPAN.Org/Ticket/Display.html?id=60125&gt; (Thanks xenoterracide.) <p>* updated license copyright years (already had GPLv3)</p> </dd> 
<dt>- 1.6.A6FGHKE Tue Jun 15 16:17:20:14 2010</dt> 
<dd>* bumped minor version number so they'll keep ascending (without PT comprehension)</dd> 
<dt>- 1.4.A6FAbEb Tue Jun 15 10:37:14:37 2010</dt> 
<dd>* added Math::BigInt code for &gt;64-bit number-base conversions <p>* added a bunch more DigitSets: IRCu, URL, RegEx, identifier variants, XML Nmtoken, and XML ID Name</p> </dd> 
<dt>- 1.4.75O6Pbr Thu May 24 06:25:37:53 2007</dt> 
<dd>* added Test::Pod(::Coverage)? tests and PREREQ entries <p>* added b85 for IPv6, generated META.yml (with needed newline before EOF) and updated minor version number</p> </dd> 
<dt>- 1.2.68J9uJQ Sat Aug 19 09:56:19:26 2006</dt> 
<dd>* added <b>b64sort()</b> and put POD at bottom</dd> 
<dt>- 1.2.59M7mRX Thu Sep 22 07:48:27:33 2005</dt> 
<dd>* testing Make as primary and BuildPL backup (needing rename for dot)</dd> 
<dt>- 1.2.59IBlgw Sun Sep 18 11:47:42:58 2005</dt> 
<dd>* testing just using Module::Build instead of MakeMaker <p>* fixed test 12 which was failing on AMD64</p> <p>* added Build.PL to package</p> </dd> 
<dt>- 1.2.54HK3pB Sun Apr 17 20:03:51:11 2005</dt> 
<dd>* removed 128 digit-set since some high-bit characters cause problems on Win32 <p>* made bin/cnv only executable to go in EXE_FILES</p> <p>* made Math::BaseCalc a link in POD and updated License</p> </dd> 
<dt>- 1.2.45UC8fo Sun May 30 12:08:41:50 2004</dt> 
<dd>* tidied POD and increased minor version number since CPAN can't read PT in VERSION</dd> 
<dt>- 1.0.44E9ljP Wed Apr 14 09:47:45:25 2004</dt> 
<dd>* added test for divide-by-zero error in <b>choo()</b> <p>* added <b>summ()</b></p> </dd> 
<dt>- 1.0.446EIbS Tue Apr 6 14:18:37:28 2004</dt> 
<dd>* snuck in <b>fact()</b> and <b>choo()</b></dd> 
<dt>- 1.0.42REDir Fri Feb 27 14:13:44:53 2004</dt> 
<dd>* changed test.pl to hopefully pass MSWin32-x86-multi-thread</dd> 
<dt>- 1.0.428LV46 Sun Feb 8 21:31:04:06 2004</dt> 
<dd>* broke apart CHANGES to descend chronologically <p>* made <b>dec()</b> auto uppercase param since dec(a) was returning 36 instead of 10</p> </dd> 
<dt>- 1.0.41M4GMP Thu Jan 22 04:16:22:25 2004</dt> 
<dd>* put cnv in bin/ as EXE_FILES</dd> 
<dt>- 1.0.418BEPc Thu Jan 8 11:14:25:38 2004</dt> 
<dd>* testing new e auto-generate MANIFEST(.SKIP)?</dd> 
<dt>- 1.0.3CNH37s Tue Dec 23 17:03:07:54 2003</dt> 
<dd>* updated POD</dd> 
<dt>- 1.0.3CG3dIx Tue Dec 16 03:39:18:59 2003</dt> 
<dd>* normalized base spelling</dd> 
<dt>- 1.0.3CD1Vdd Sat Dec 13 01:31:39:39 2003</dt> 
<dd>* added ABSTRACT section to <b>WriteMakeFile()</b> <p>* changed synopsis example</p> <p>* updated all POD indenting</p> </dd> 
<dt>- 1.0.3CCA5Mi Fri Dec 12 10:05:22:44 2003</dt> 
<dd>* removed indenting from POD NAME field</dd> 
<dt>- 1.0.3CB7M43 Thu Dec 11 07:22:04:03 2003</dt> 
<dd>* updated package to coincide with Time::Fields release</dd> 
<dt>- 1.0.39B36Lv Thu Sep 11 03:06:21:57 2003</dt> 
<dd>* synchronized POD with README documentation using new e utility <p>* templatized package compilation</p> <p>* fixed boundary bugs</p> </dd> 
<dt>- 1.0.37SLNGN Mon Jul 28 21:23:16:23 2003</dt> 
<dd>* first version (and my first Perl module... yay!) put on CPAN</dd> 
<dt>- 1.0.37JKj3w Sat Jul 19 20:45:03:58 2003</dt> 
<dd>* reworked interface from shell utility to package</dd> 
<dt>- 1.0.3159mLT Sun Jan 5 09:48:21:29 2003</dt> 
<dd>* original version</dd>
</dl> <h2>TODO</h2>
<dl> 
<dt>- better error checking</dt> 
 
<dt>- handle fractions and exponents?</dt> 

</dl> <h2>INSTALL</h2>
<p>Please run:</p>

<pre>  `perl -MCPAN -e &quot;install Math::BaseCnv&quot;`
</pre>
<p>or uncompress the package and run:</p>

<pre>  `perl Makefile.PL;       make;       make test;       make install`
    or if you don't have  `make` but Module::Build is installed, try:
  `perl    Build.PL; perl Build; perl Build test; perl Build install`
</pre> <h2>FILES</h2>
<p>Math::BaseCnv requires:</p>
<p>Math::BigInt to allow Big <b>summ()</b>, <b>fact()</b>, and <b>choo()</b> results</p>
<p>Memoize to cache <b>summ()</b>, <b>fact()</b>, and <b>choo()</b> results</p>
<p>Carp to allow errors to <b>croak()</b> from calling sub</p> <h2>LICENSE</h2>
<p>Most source code should be Free! Code I have lawful authority over is and shall be! Copyright: (c) 2003-2016, Pip Stuart. Copyleft : This software is licensed under the GNU General Public License <br/> (version 3 or later). Please consult &lt;HTTP://GNU.Org/licenses/gpl-3.0.txt&gt; <br/> for important information about your freedom. This is Free Software: you <br/> are free to change and redistribute it. There is NO WARRANTY, to the <br/> extent permitted by law. See &lt;HTTP://FSF.Org&gt; for further information.</p> <h2>AUTHOR</h2>
<p>Pip Stuart &lt;Pip@CPAN.Org&gt;</p>
