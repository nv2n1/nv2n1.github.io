---

title: "sort(1)"
name: "sort"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sort/"
description: "sort – sort lines of text files"
---

<p>sort – sort lines of text files</p> <h2>SYNOPSIS</h2>
<pre><code>sort [OPTION]... [FILE]...
  
  sort [OPTION]... --files0-from=F</code></pre><h2>DESCRIPTION</h2>
<p>Write sorted concatenation of all FILE(s) to standard output.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too. Ordering options:</p>
<dl> 
<dt><b>-b, --ignore-leading-blanks</b></dt> 
<dd>ignore leading blanks when finding sort keys in each line</dd> 
<dt><b>-d, --dictionary-order</b></dt> 
<dd>consider only blanks and alphanumeric characters</dd> 
<dt><b>-f, --ignore-case</b></dt> 
<dd>fold lower case to upper case characters</dd> 
<dt><b>-g, --general-numeric-sort</b></dt> 
<dd>compare according to general numerical value</dd> 
<dt><b>-i, --ignore-nonprinting</b></dt> 
<dd>consider only printable characters</dd> 
<dt><b>-M, --month-sort</b></dt> 
<dd>compare (unknown) &lt; 'JAN' &lt; ... &lt; 'DEC'</dd> 
<dt><b>-h, --human-numeric-sort</b></dt> 
<dd>compare human readable numbers (e.g., 2K 1G)</dd> 
<dt><b>-n, --numeric-sort</b></dt> 
<dd>compare according to string numerical value; see full documentation for supported strings</dd> 
<dt><b>-R, --random-sort</b></dt> 
<dd>shuffle, but group identical keys. See also <b><a href="/docs/linux/man/1-shuf/">shuf</a></b>(1)</dd> 
<dt><b>--random-source=FILE</b></dt> 
<dd>get random bytes from FILE</dd> 
<dt><b>-r, --reverse</b></dt> 
<dd>reverse the result of comparisons</dd> 
<dt><b>--sort=WORD</b></dt> 
<dd>sort according to WORD: general-numeric <b>-g</b>, human-numeric <b>-h</b>, month <b>-M</b>, numeric <b>-n</b>, random <b>-R</b>, version <b>-V</b></dd> 
<dt><b>-V, --version-sort</b></dt> 
<dd>natural sort of (version) numbers within text</dd>
</dl>
<p>Other options:</p>
<dl> 
<dt><b>--batch-size=NMERGE</b></dt> 
<dd>merge at most NMERGE inputs at once; for more use temp files</dd> 
<dt><b>-c, --check, --check=diagnose-first</b></dt> 
<dd>check for sorted input; do not sort</dd> 
<dt><b>-C, --check=quiet, --check=silent</b></dt> 
<dd>like <b>-c</b>, but do not report first bad line</dd> 
<dt><b>--compress-program=PROG</b></dt> 
<dd>compress temporaries with PROG; decompress them with PROG <b>-d</b></dd> 
<dt><b>--debug</b></dt> 
<dd>annotate the part of the line used to sort, and warn about questionable usage to standard error</dd> 
<dt><b>--files0-from=F</b></dt> 
<dd>read input from the files specified by NUL-terminated names in file F; If F is -, read names from standard input</dd> 
<dt><b>-k, --key=KEYDEF</b></dt> 
<dd>sort via a key; KEYDEF gives location and type</dd> 
<dt><b>-m, --merge</b></dt> 
<dd>merge already sorted files; do not sort</dd> 
<dt><b>-o, --output=FILE</b></dt> 
<dd>write result to FILE instead of standard output</dd> 
<dt><b>-s, --stable</b></dt> 
<dd>stabilize sort by disabling last-resort comparison</dd> 
<dt><b>-S, --buffer-size=SIZE</b></dt> 
<dd>use SIZE for main memory buffer</dd> 
<dt><b>-t, --field-separator=SEP</b></dt> 
<dd>use SEP instead of non-blank to blank transition</dd> 
<dt><b>-T, --temporary-directory=DIR</b></dt> 
<dd>use DIR for temporaries, not $TMPDIR or <i>/tmp</i>; multiple options specify multiple directories</dd> 
<dt><b>--parallel=N</b></dt> 
<dd>change the number of sorts run concurrently to N</dd> 
<dt><b>-u, --unique</b></dt> 
<dd>output only the first of lines with equal keys; with <b>-c</b>, check for strict ordering</dd> 
<dt><b>-z, --zero-terminated</b></dt> 
<dd>line delimiter is NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>KEYDEF is F[.C][OPTS][,F[.C][OPTS]] for start and stop position, where F is a field number and C a character position in the field; both are origin 1, and the stop position defaults to the line's end. If neither <b>-t</b> nor <b>-b</b> is in effect, characters in a field are counted from the beginning of the preceding whitespace. OPTS is one or more single-letter ordering options [bdfgiMhnRrV], which override global ordering options for that key. If no key is given, use the entire line as the key. Use <b>--debug</b> to diagnose incorrect key usage.</p>
<p>SIZE may be followed by the following multiplicative suffixes: % 1% of memory, b 1, K 1024 (default), and so on for M, G, T, P, E, Z, Y, R, Q.</p>
<p>*** WARNING *** The locale specified by the environment affects sort order. Set LC_ALL=C to get the traditional sort order that uses native byte values.</p> <h2>AUTHOR</h2>
<p>Written by Mike Haertel and Paul Eggert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shuf/">shuf</a></b>(1), <b><a href="/docs/linux/man/1-uniq/">uniq</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/sort&gt; <br/> or available locally via: info '(coreutils) sort invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
