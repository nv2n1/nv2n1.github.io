---

title: "apg(1)"
name: "apg"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apg/"
description: "apg – generates several random passwords"
---

<p>apg – generates several random passwords</p>
 <h2>SYNOPSIS</h2>
<pre><code>apg [-a algorithm] [-M mode] [-E char_string] [-n num_of_pass] [-m min_pass_len] [-x max_pass_len] [-r dictfile] [-b filter_file] [-p min_substr_len] [-s] [-c cl_seed] [-d] [-y] [-l] [-t] [-q] [-h] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>apg</b> generates several random passwords. It uses several password generation algorithms (currently two) and a built-in pseudo random number generator.</p>
<p>Default algorithm is pronounceable password generation algorithm designed by <b>Morrie Gasser</b> and described in <b>A Random Word Generator For Pronounceable Passwords</b> <i>National Technical Information Service (NTIS)</i> <b>AD-A-017676.</b> The original paper is very old and had never been put online, so I have to use <i>NIST</i> implementation described in <b>FIPS-181.</b></p>
<p>Another algorithm is simple random character generation algorithm, but it uses four user-defined symbol sets to produce random password. It means that user can choose type of symbols that should appear in password. Symbol sets are: numeric symbol set (0,...,9), capital letters symbol set (A,...,Z), small letters symbol set (a,...,z) and special symbols symbol set (#,@,!,...).</p>
<p>Built-in pseudo random number generator is an implementation of algorithm described in <b>Appendix C of ANSI X9.17</b> or <b>RFC 1750</b> with exception that it uses <i>CAST</i> or <i>SHA-1</i> instead of <i>Triple DES.</i> It uses local time with precision of microseconds (see <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2)) and <i>/dev/random</i> (if available) to produce initial random seed.</p>
<p><b>apg</b> also have the ability to check generated password quality using dictionary. You can use this ability if you specify command-line options <b>-r</b> <i>dictfile</i> or <b>-b</b> <i>filtername</i> where <i>dictfile</i> is the dictionary file name and <i>filtername</i> is the name of Bloom filter file. In that dictionary you may place words (one per line) that should not appear as generated passwords. For example: user names, common words, etc. You even can use one of the dictionaries that come with <i>dictionary password crackers.</i> Bloom filter file should be created with <b><a href="/docs/linux/man/1-apgbfm/">apgbfm</a></b>(1) utility included in apg distribution. In future releases I plan to implement some other techniques to check passwords (like pattern check) just to make life easier.</p>
 <h2>OPTIONS</h2> <h3>Password generation modes options</h3>
<dl> 
<dt><b>-a algorithm</b></dt> 
<dd>Use <b>algorithm</b> for password generation.</dd>
</dl>
<p><b>0</b> - pronounceable password generation (default), see <b>SECURITY CAVEATS</b> below
<br/>
<b>1</b> - random character password generation</p>
<dl> 
<dt><b>-n num_of_pass</b></dt> 
<dd>Generate <b>num_of_pass</b> number of passwords. Default is 6.</dd> 
<dt><b>-m min_pass_len</b></dt> 
<dd>Generate password with minimum length <b>min_pass_len.</b> If <b>min_pass_len &gt; max_pass_len</b> then <b>max_pass_len = min_pass_len</b>. Default minimum password length is 8.</dd> 
<dt><b>-x max_pass_len</b></dt> 
<dd>Generate password with maximum length <b>max_pass_len.</b> If <b>min_pass_len &gt; max_pass_len</b> then <b>max_pass_len = min_pass_len</b>. Default maximum password length is 10.</dd> 
<dt><b>-M mode</b></dt> 
<dd>Use symbolsets specified with <b>mode</b> for password generation. <b>mode</b> is a text string consisting of characters <b>S</b>, <b>s</b>, <b>N</b>, <b>n</b>, <b>C</b>, <b>c</b>, <b>L</b>, <b>l</b> (see <b>SECURITY CAVEATS</b> below). Where:</dd>
</dl> <dl> 
<dt><b>S</b></dt> 
<dd>Generator <b>must</b> use special symbol set for every generated password.</dd> 
<dt><b>s</b></dt> 
<dd>Generator <b>should</b> use special symbol set for password generation.</dd> 
<dt><b>N</b></dt> 
<dd>Generator <b>must</b> use numeral symbol set for every generated password.</dd> 
<dt><b>n</b></dt> 
<dd>Generator <b>should</b> use numeral symbol set for password generation.</dd> 
<dt><b>C</b></dt> 
<dd>Generator <b>must</b> use capital symbol set for every generated password.</dd> 
<dt><b>c</b></dt> 
<dd>Generator <b>should</b> use capital symbol set for password generation.</dd> 
<dt><b>L</b></dt> 
<dd>Generator <b>must</b> use small letters symbol set for every generated password (always present if pronounceable password generation algorithm is used).</dd> 
<dt><b>l</b></dt> 
<dd>Generator <b>should</b> use small letters symbol set for password generation.</dd> 
<dt><b>R,r</b></dt> 
<dd>Not supported any more. Use <b>-E char_string</b> option instead.</dd>
</dl> <p><br/>
<b>mode</b> can not be more than 4 characters in length.</p><p><b>Note:</b> <br/> Usage of L, M, S, C will slow down password generation process.</p>
<p><b>Examples:</b> <br/> <b>-M sncl</b> <br/> <b>-M SNCL</b> <br/> <b>-M Cn</b></p> <dl> 
<dt><b>-E char_string</b></dt> 
<dd>Exclude characters in <b>char_string</b> from password generation process (in pronounceable password generation mode you can not exclude small letters). To include special symbols that can be recognized by shell (apostrophe, quotes, dollar sign, etc.) in <b>char_string</b> use the backslashed versions.</dd>
</dl> <p><b>Examples:</b></p>
<p>Command <b>apg -a 1 -M n -n 3 -m 8 -E 23456789</b> will generate a set of passwords that will look like this: <br/> <b>10100110</b> <br/> <b>01111000</b> <br/> <b>11011101</b> <br/>
</p>
<p>Command <b>apg -a 1 -M nc -n 3 -m 26 -E GHIJKLMNOPQRSTUVWXYZ</b> will generate a set of passwords that will look like this: <br/> <b>16A1653CD4DE5E7BD9584A3476</b> <br/> <b>C8F78E06944AFD57FB9CB882BC</b> <br/> <b>8C8DF37CD792D36D056BBD5002</b> <br/>
</p> <h3>Password quality control options</h3>
<dl> 
<dt><b>-r <i>dictfile</i></b></dt> 
<dd>Check generated passwords for their appearance in <i>dictfile</i></dd> 
<dt><b>-b <i>filter_file</i></b></dt> 
<dd>Check generated passwords for their appearance in <i>filter_file</i>. <i>filter_file</i> should be created with the <b><a href="/docs/linux/man/1-apgbfm/">apgbfm</a></b>(1) utility.</dd> 
<dt><b>-p min_substr_len</b></dt> 
<dd>This option tells <b><a href="/docs/linux/man/1-apg/">apg</a></b>(1) to check every substring of the generated password for appearance in <i>filter_file</i>. If any of such substrings would be found in the <i>filter_file</i> then generated password would be rejected and <a href="/docs/linux/man/1-apg/">apg</a>(1) will generate another one. <b>min_substr_len</b> specifies minimum substring length to check. This option is active only if <b>-b</b> option is defined.</dd>
</dl> <h3>Pseudo random number generator options</h3>
<dl> 
<dt><b>-s</b></dt> 
<dd>Ask user for random sequence for password generation</dd> 
<dt><b>-c cl_seed</b></dt> 
<dd>Use <b>cl_seed</b> as a random seed for password generation. I use it when i have to generate passwords in a shell script.</dd>
</dl>
<p><b>Examples:</b>
<br/>
<b>-c /dev/urandom</b>
<br/>
<b>-c /tmp/seed_file</b></p> <h3>Password output options</h3>
<dl> 
<dt><b>-d</b></dt> 
<dd>Do NOT use any delimiters between generated passwords. I use it when i have to generate passwords in a shell script.</dd> 
<dt><b>-y</b></dt> 
<dd>Print generated passwords and crypted passwords (see <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3))</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode (do not print warnings)</dd> 
<dt><b>-l</b></dt> 
<dd>Spell generated passwords. Useful when you want to read generated password by telephone.</dd>
</dl>
<p><b>WARNING:</b> Think twice before read your password by phone.</p>
<dl> 
<dt><b>-t</b></dt> 
<dd>Print pronunciation for generated pronounceable password. Ignored if <b>-a 1</b> is set.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help information and exit</dd> 
<dt><b>-v</b></dt> 
<dd>Print version information and exit</dd>
</dl> <h2>DEFAULT OPTIONS</h2>
<p><b>apg -a 0 -M sncl -n 6 -x 10 -m 8</b> (new style)</p>
<p>If you want to generate really secure passwords, you should use option <b>-s</b>. To simplify <b>apg</b> usage, you can write a small shell script. For example: <br/> <b>[begin]----&gt; pwgen.sh</b> <br/> <b>#!/bin/sh</b> <br/> <b>/usr/local/bin/apg -m 8 -x 12 -s</b> <br/> <b>[ end ]----&gt; pwgen.sh</b></p> <h2>EXIT CODE</h2>
<p>On successful completion of its task, <b>apg</b> will complete with exit code 0. An exit code of -1 indicates an error occurred. Textual errors are written to the standard error stream.</p> <h2>DIAGNOSTICS</h2>
<p>If <i>/dev/random</i> is not available, <b>apg</b> will display a message about it.</p> <h2>FILES</h2>
<p><b>None.</b></p> <h2>SECURITY CAVEATS</h2>
<p><b>apg</b> is no longer maintained upstream. Alternatives include <b>pwgen</b>, <b>diceware</b> and <b>xkcdpass</b>.</p>
<p>In particular, pronouncable passwords may be prone to various attacks and enforcing the use of certain symbolsets (via the <b>S</b>, <b>N</b>, <b>C</b> and <b>L</b> <b>modes</b> of the <b>-M</b> option) might even simplify attacking the password. <br/> See Debian bug #987952.</p> <h2>BUGS</h2>
<p><b>None.</b> If you've found one, please send bug description to the author.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-apgbfm/">apgbfm</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Adel I. Mirzazhanov, &lt;a-del@iname.com&gt; <br/> Project home page: http://www.adel.nursat.kz/apg/</p>
