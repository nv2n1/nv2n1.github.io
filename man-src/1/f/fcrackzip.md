---
title: "fcrackzip(1)"
name: "fcrackzip"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fcrackzip/"
description: "fcrackzip – a Free/Fast Zip Password Cracker"
---

<p><i>fcrackzip</i> - a Free/Fast Zip Password Cracker</p> <h2>SYNOPSIS</h2>
<pre><code>fcrackzip [-bDBchVvplum2] [--brute-force] [--dictionary] [--benchmark] [--charset characterset] [--help] [--validate] [--verbose] [--init-password string/path] [--length min-max] [--use-unzip] [--method name] [--modulo r/m] file...</code></pre><h2>DESCRIPTION</h2>
<p><i>fcrackzip</i> searches each zipfile given for encrypted files and tries to guess the password. All files must be encrypted with the same password, the more files you provide, the better.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints the version number and (hopefully) some helpful insights.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Each -v makes the program more verbose.</dd> 
<dt><b>-b, --brute-force</b></dt> 
<dd>Select brute force mode. This tries all possible combinations of the letters you specify.</dd> 
<dt><b>-D, --dictionary</b></dt> 
<dd>Select dictionary mode. In this mode, fcrackzip will read passwords from a file, which must contain one password per line and should be alphabetically sorted (e.g. using <b><a href="/docs/linux/man/1-sort/">sort</a>(1)</b>).</dd> 
<dt><b>-c, --charset characterset-specification</b></dt> 
<dd>Select the characters to use in brute-force cracking. Must be one of  <pre>  a   include all lowercase characters [a-z]
  A   include all uppercase characters [A-Z]
  1   include the digits [0-9]
  !   include [!:$%&amp;/()=?{[]}+*~#]
  :   the following characters up to the end of the spe-
      cification string are included in the character set.
      This way you can include any character except binary
      null (at least under unix).</pre> <p>For example, a1:$% selects lowercase characters, digits and the dollar and percent signs.</p> </dd> 
<dt><b>-p, --init-password string</b></dt> 
<dd>Set initial (starting) password for brute-force searching to <i>string</i>, or use the file with the name <i>string</i> to supply passwords for dictionary searching.</dd> 
<dt><b>-l, --length min[-max]</b></dt> 
<dd>Use an initial password of length min, and check all passwords up to passwords of length max (including). You can omit the max parameter.</dd> 
<dt><b>-u, --use-unzip</b></dt> 
<dd>Try to decompress the first file by calling unzip with the guessed password. This weeds out false positives when not enough files have been given.</dd> 
<dt><b>-m, --method name</b></dt> 
<dd>Use method number &quot;name&quot; instead of the default cracking method. The switch <b>--help</b> will print a list of available methods. Use <b>--benchmark</b> to see which method does perform best on your machine. The <b>name</b> can also be the number of the method to use.</dd> 
<dt><b>-2, --modulo r/m</b></dt> 
<dd>Calculate only r/m of the password. Not yet supported.</dd> 
<dt><b>-B, --benchmark</b></dt> 
<dd>Make a small benchmark, the output is nearly meaningless.</dd> 
<dt><b>-V, --validate</b></dt> 
<dd>Make some basic checks whether the cracker works.</dd>
</dl> <h2>ZIP PASSWORD BASICS</h2>
<p>Have you ever mis-typed a password for unzip? Unzip reacted pretty fast with ´incorrect password´, <i>without</i> decrypting the whole file. While the encryption algorithm used by zip is relatively secure, PK made cracking easy by providing hooks for very fast password-checking, directly in the zip file. Understanding these is crucial to zip password cracking:</p>
<p>For each password that is tried, the first twelve bytes of the file are decrypted. Depending on the version of zip used to encrypt the file (more on that later), the first ten or eleven bytes are random, followed by one or two bytes whose values are stored elsewhere in the zip file, i.e. are known beforehand. If these last bytes don't have the correct (known) value, the password is definitely wrong. If the bytes are correct, the password <i>might</i> be correct, but the only method to find out is to unzip the file and compare the uncompressed length and crc´s.</p>
<p>Earlier versions of pkzip (1.xx) (and, incidentally, many zip clones for other operating systems!) stored two known bytes. Thus the error rate was roughly 1/2^16 = 0.01%. PKWARE ´improved´ (interesting what industry calls improved) the security of their format by only including one byte, so the possibility of false passwords is now raised to 0.4%. Unfortunately, there is no real way to distinguish one byte from two byte formats, so we have to be conservative.</p> <h2>BRUTE FORCE MODE</h2>
<p>By default, brute force starts at the given starting password, and successively tries all combinations until they are exhausted, printing all passwords that it detects, together with a rough correctness indicator.</p>
<p>The starting password given by the <i>-p</i> switch determines the length. fcrackzip will not currently increase the password length automatically, unless the <i>-l</i> switch is used.</p> <h2>DICTIONARY MODE</h2>
<p>This mode is similar to brute force mode, but instead of generating passwords using a given set of characters and a length, the passwords will be read from a file that you have to specify using the <i>-p</i> switch.</p> <h2>CP MASK</h2>
<p>A CP mask is a method to obscure images or parts of images using a password. These obscured images can be restored even when saved as JPEG files. In most of these files the password is actually hidden and can be decoded easily (using one of the many available viewer and masking programs, e.g. xv). If you convert the image the password, however, is lost. The <b>cpmask</b> crack method can be used to brute-force these images. Instead of a zip file you supply the obscured part (and nothing else) of the image in the <b>PPM</b>-Image Format (<b>xv</b> and other viewers can easily do this).</p>
<p>The <b>cpmask</b> method can only cope with password composed of uppercase letters, so be sure to supply the <b>--charset A</b> or equivalent option, together with a suitable initialization password.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>fcrackzip -c a -p aaaaaa sample.zip</b></dt> 
<dd>checks the encrypted files in sample.zip for all lowercase 6 character passwords (aaaaaa ... abaaba ... ghfgrg ... zzzzzz).</dd> 
<dt><b>fcrackzip --method cpmask --charset A --init AAAA test.ppm</b></dt> 
<dd>checks the obscured image <b>test.ppm</b> for all four character passwords.</dd> 
<dt><b>fcrackzip -D -p passwords.txt sample.zip</b></dt> 
<dd>check for every password listed in the file <b>passwords.txt</b>.</dd>
</dl> <h2>PERFORMANCE</h2>
<p><i>fzc</i>, which seems to be widely used as a fast password cracker, claims to make 204570 checks per second on my machine (measured under plain dos w/o memory manager).</p>
<p><i>fcrackzip</i>, being written in C and not in assembler, naturally is slower. Measured on a slightly loaded unix (same machine), it´s 12 percent slower (the compiler used was <i>pgcc</i>, from <b>http://www.gcc.ml.org/</b>).</p>
<p>To remedy this a bit, I converted small parts of the encryption core to x86 assembler (it will still compile on non x86 machines), and now it´s about 4-12 percent faster than <i>fzc</i> (again, the <i>fcrackzip</i> performance was measured under a multitasking os, so there are inevitably some meaurement errors), so there shouldn't be a tempting reason to switch to other programs.</p>
<p>Further improvements are definitely possible: <i>fzc</i> took 4 years to get into shape, while fcrackzip was hacked together in under 10 hours. And not to forget you have the source, while other programs (like <i>fzc</i>), even come as an <i>encrypted .exe</i> file (maybe because their programmers are afraid of other people could having a look at their lack of programming skills? nobody knows...)</p> <h2>RATIONALE</h2>
<p>The reason I wrote <i>fcrackzip</i> was <b>NOT</b> to have the fastest zip cracker available, but to provide a <i>portable</i>, <i>free</i> (thus <i>extensible</i>), but still <i>fast</i> zip password cracker. I was really pissed of with that dumb, nonextendable zipcrackers that were either slow, were too limited, or wouldn't run in the background (say, under unix). (And you can't run them on your superfast 600Mhz Alpha).</p> <h2>BUGS</h2>
<p>No automatic unzip checking.</p>
<p>Stop/resume facility is missing.</p>
<p>Should be able to distinguish between files with 16 bit stored CRC´s and 8 bit stored CRC´s.</p>
<p>The benchmark does not work on all systems.</p>
<p>It's still early alpha.</p>
<p>Method &quot;cpmask&quot; only accepts ppms.</p>
<p>Could be faster.</p> <h2>AUTHOR</h2>
<p><i>fcrackzip</i> was written by Marc Lehmann &lt;pcg@goof.com&gt;. The main <i>fcrackzip</i> page is at <b>http://www.goof.com/pcg/marc/fcrackzip.html</b>)</p>
