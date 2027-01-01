---

title: "msort(1)"
name: "msort"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msort/"
description: "msort – sort records in complex ways"
---

<p>msort – sort records in complex ways</p> <h2>SYNOPSIS</h2>
<pre><code>msort &lt;options&gt; [&lt;input file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>msort</i> is a program for sorting text files in sophisticated ways. It was developed initially for alphabetizing dictionaries of languages in which the ordering may be quite different from English but has many other uses.</p>
<p><i>msort</i> allows you to sort blocks of text delimited in a number of ways rather than just lines and to specify particular fields of a record as sort keys using either their position, counted from either end, or by matching regular expressions to their tags.</p>
<p><i>msort</i> is capable of sorting on multiple keys, so that when two records tie on one key, the tie may be broken on another. Any or all keys may be optional. How absent optional keys are ordered with respect to present keys may be set separately for each key.</p>
<p><i>msort</i> allows you to specify arbitrary sort orders and to define virtually unlimited numbers of multigraphs of effectively unlimited length. The sort order and multigraphs are defined separately for each key. If your system has locale support, you can also use locale collation rules instead of specify your own sort order.</p>

<p><i>msort</i> provides twelve types of key comparison: lexicographic, numeric, numeric string, hybrid, by string length, by angle, by date, by domain name, by time, by ISO8601 date/time stamp, by month name, and random.</p>

<p>What month names are used is a bit complicated. If the <i>-s</i> flag is used on the same key and its argument is the name of a file, the month names are read from the file, which should be in the same format as a sort order definition file. If the <i>-s</i> flag is used and its argument is a locale name, the month names recognized will be the month names and abbreviations associated with the specified locale. If the <i>-s</i> flag is not used the month names recognized will be the month names and abbreviations associated with the current locale. If your system does not have locale support and you do not use the <i>-s</i> flag to read the month names from a file, the month names recognized will be the English month names and abbreviations.</p>

<p><i>msort</i> can reverse the characters in a key, allowing it to be used to generate reverse dictionaries.</p>
<p>A choice of sorting algorithms is provided.</p>
<p><i>msort</i> fully supports Unicode. The text to be sorted, and all specifications, should be in UTF-8 Unicode. (If you have plain ASCII text, this is not a problem as ASCII is a subset of Unicode.) Full Unicode case-folding is available, in Turkic and non-Turkic variants. Unicode normalization is performed before sorting.</p>
<p>For usage information, execute <i>msort</i> with no arguments.</p>
<p>Full information about <b>msort</b> is currently to be found in the reference manual, which is distributed as a PDF (Portable Document Format) file. If a copy is not available locally, you can download it from msort's home page: <br/> http://billposer.org/Software/msort.html</p>
 <h2>OPTIONS</h2> <h3>Informational options</h3>
<dl> 
<dt><b>-h,--help</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-v,--version</b></dt> 
<dd>Print version message</dd> 
<dt><b>-D,--defaults</b></dt> 
<dd>List defaults</dd> 
<dt><b>-F,--general-options</b></dt> 
<dd>List general command line options</dd> 
<dt><b>-G,--gnu-equivalences</b></dt> 
<dd>List equivalents for GNU sort command line options.</dd> 
<dt><b>-H,--informational-options</b></dt> 
<dd>List informational command line options</dd> 
<dt><b>-K,--key-specific-options</b></dt> 
<dd>List key-specific command line options</dd> 
<dt><b>-L,--limits</b></dt> 
<dd>List limits</dd> 
<dt><b>-N,--number-systems</b></dt> 
<dd>List the supported number systems.</dd>
</dl> <h3>General options</h3>
<dl> 
<dt><b>-b,--block</b></dt> 
<dd>A record is terminated by two or more newlines</dd> 
<dt><b>-l,--line</b></dt> 
<dd>A record consists of a single line</dd> 
<dt><b>-r,--record-separator</b> &lt;separator&gt;</dt> 
<dd>A record is terminated by separator character</dd> 
<dt><b>-O,--fixed-size-record</b> &lt;bytes&gt;</dt> 
<dd>A record consists of the specified number of bytes.</dd> 
<dt><b>-d,--field-separators</b> &lt;character&gt;+</dt> 
<dd>Fields are delimited by the named character(s)</dd> 
<dt><b>-w,--whole</b></dt> 
<dd>Sort on the entire text of the record</dd> 
<dt><b>-a,--algorithm</b> &lt;algorithm&gt;</dt> 
<dd>Use the specified sort algorithm. The choices are: I(nsertionSort), M(ergeSort), Q(uickSort), and S(hellSort). Note that InsertionSort and MergeSort are stable, while QuickSort and ShellSort are unstable. The default is QuickSort.</dd> 
<dt><b>-M,-initial-maximum-records</b> &lt;records&gt;</dt> 
<dd>Set initial maximum number of records</dd> 
<dt><b>-m,--line-end-carriage-return</b></dt> 
<dd>End-of-line in the input data is marked by Carriage Return (0x0D) as on the Macintosh rather than by Line Feed (0x0A) as on Unix systems.</dd> 
<dt><b>-I,--invert-globally</b></dt> 
<dd>Invert sense of comparisons globally</dd> 
<dt><b>-B,--BMP</b></dt> 
<dd>No characters fall outside the Basic Multingual Plane (that is, have values greater than 0xFFFF).</dd> 
<dt><b>-Z,--skip-first-record</b></dt> 
<dd>Copy the first record in the input to the output without sorting it. This is useful for sorting files with a header.</dd> 
<dt><b>-p,--reserve-private-use-area</b></dt> 
<dd>Do not make internal use of the Private Use areas. By default, multigraphs are assigned internally to codepoints in the Supplementary Private Use areas if full Unicode is in use or to codepoints in the Private Use area if input is restricted to the Basic Multilingual Plane by means of the <i>-B</i> option. If your input makes use of the Private Use areas, this option prevents interference with your input. In this case, multigraphs will be assigned to the Low and High Surrogate areas (0xD800-0xDFFF). Note that this limits the number of multigraphs to 2,048.</dd> 
<dt><b>-P,--random-seed</b> &lt;seed&gt;</dt> 
<dd>Set the seed for the random number generator. If not set here, it is set to a value determined by the time. The seed used is reported in the log. This option allows runs to be replicated.</dd> 
<dt><b>-Q,--check-only</b></dt> 
<dd>Check whether the input is already sorted. Do not generate any output. Exit status is 0 if input is already sorted, 11 if not sorted.</dd> 
<dt><b>-1,--in</b> &lt;input file name&gt;</dt> 
 
<dt><b>-2,--out</b> &lt;output file name&gt;</dt> 
<dd>If the output file is the same as the input file, the input file will be overwritten. The input file will not be overwritten if the run is unsuccessful.</dd> 
<dt><b>-j,--suppress-log</b></dt> 
<dd>Suppress output to the log. If this flag is given before there is any output to the log from a command line flag, nothing will be written to the log and the log file will not be created. If a command line flag generates a log message before this flag is processed, the log file will be created but no log messages will be written to it once this flag is processed. To guarantee that no attempt will be made to open a log file, give this flag first.</dd> 
<dt><b>-q,--quiet</b></dt> 
<dd>Be quiet - do not chat while working</dd> 
<dt><b>-u,--unicode-normalization</b> &lt;mode&gt;</dt> 
<dd>Select Unicode normalization mode. The choices of mode are: <i>c</i> for normalization form C (NFC), <i>d</i> for normalization form D (NFD), <i>C</i> for normalization form KC (NFKC), <i>D</i> for normalization form KD (NFKD), and <i>n</i> for no normalization. The default is NFC.</dd>
</dl> <h3>Key specific options</h3>
<dl> 
<dt><b>-e,--character-range</b> &lt;m,n&gt;</dt> 
<dd>Sort on characters m through n. Positive indices start from one. Negative indices indicate position with respect to the end of the record. For example, the range <i>3,-2</i> consists of the third character through the next-to-last character.</dd> 
<dt><b>-n,--position</b> &lt;POS&gt;(,&lt;POS&gt;)</dt> 
<dd>Sort on the specified POS or contiguous range of POSs, where a POS is of the form &lt;field number&gt;(.&lt;character number&gt;). Both counts begin at one. Field numbers but not character numbers may be negative, in which case they are counted from the right. Thus, 1.2 is the second character of the first field; -2.1 is the first character of the next to last field.</dd> 
<dt><b>-t,--tag</b> &lt;tag regexp&gt;</dt> 
<dd>Sort on the field with the specified tag</dd> 
<dt><b>-o,--optional</b> &lt;comparison&gt;</dt> 
<dd>Optional: compare as (&lt;,=,&gt;) to present key if absent</dd> 
<dt><b>-C,--fold-case</b></dt> 
<dd>Fold case</dd> 
<dt><b>-z,--fold-case-turkic</b></dt> 
<dd>Fold case with additional Turkic conversions.</dd> 
<dt><b>-c,--comparison-type</b> &lt;comparison type&gt;</dt> 
<dd>a(ngle),l(exicographic), i(so8601 date/time), t(ime), D(omain name/email address), d(ate), m(onth name), n(umeric), N(umeric string),s(ize), h(hybrid), r(andom)</dd> 
<dt><b>-y,--number-system</b> &lt;number system&gt;</dt> 
<dd>Specifies the number system expected for this key. This affects only numeric and numeric string keys. There are two special values. If the number system is &quot;all&quot;, records may contain any number system that msort can interpret. Different records may contain different number systems. If the number system is &quot;any&quot;, records may contain any writing system that msort can interpret, but all records must make use of the same number system. <i>msort</i> sets the number system on the basis of the first record.</dd> 
<dt><b>-f,--date-format</b> &lt;date format&gt;</dt> 
<dd>Permutation of ymd with separators, e.g. y-m-d for international date format, m/d/y for American date format, or a permutation of yd with separators, e.g. y-d, for day-of-year dates. All three components may be numbers in any available number system. The month field may also be a month name, determined by the same devices as independent month name fields.</dd> 
<dt><b>-W,--sort-order-file-separators</b> &lt;file name&gt;</dt> 
<dd>Read the list of characters to be treated as separators in the sort order definition file.</dd> 
<dt><b>-S,--substitutions</b> &lt;file name&gt;</dt> 
<dd>Read substitutions from named file</dd> 
<dt><b>-s,--sort-order</b> &lt;file name&gt;|&lt;locale name&gt;|&quot;locale&quot;</dt> 
<dd>If the argument is a file name, it is taken to be a sort order file and the sort order for the key is read from the file. If the argument is a locale name, the collation rules for that locale are used. If the argument is &quot;locale&quot;, the collation rules for the current locale are used.</dd> 
<dt><b>-T,--transformations</b> &lt;(d)(e)(s)&gt;</dt> 
<dd>Apply the specified transformations. <i>d</i> specifies that diacritics are to be stripped. Separately encoded combining diacritics are removed. Characters with diacritics represented by	single codepoints are replaced with the corresponding ASCII character without the diacritics, if there is one. <i>e</i> specifies that enclosed characters, that is, characters within circles or parentheses, are to be replaced with the corresponding plain ASCII character if there is one. <i>s</i> specifies that characters in special styles are to be replaced with the corresponding plain ASCII character if there is one. Stylistic equivalents include: small capitals (e.g. U+1D04), script forms (e.g. U+212C), black letter forms (e.g. U+212D), Arabic presentation forms (e.g. U+FE81), Hebrew presentation forms (e.g. U+FB1D), fullwidth forms (e.g. U+FF01), halfwidth forms (e.g. U+FF7B), and the mathematical alphanumeric symbols (e.g. U+1D400).</dd> 
<dt><b>-x,--exclusion-file</b> &lt;file name&gt;</dt> 
<dd>Read exclusions from named file</dd> 
<dt><b>-X,--exclude-characters</b> &lt;exclusions&gt;</dt> 
<dd>Exclude specified characters</dd> 
<dt><b>-i,--invert-locally</b></dt> 
<dd>Invert sense of comparisons</dd> 
<dt><b>-R,--reverse-key</b></dt> 
<dd>Reverse characters of key</dd> 
<dt><b>-A,--first-character-only</b></dt> 
<dd>Ignore all but the first character of the field, after substitutions, exclusions, etc.</dd>
</dl>
<p>Note: long options may not be available on your system.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sort/">sort</a>(1), uninum(3)</p>
 <h2>AUTHOR</h2>
<p>Bill Poser (billposer@alum.mit.edu)</p> <h2>LICENSE</h2>
<p>GNU General Public License (http://www.gnu.org/licenses/gpl.html), version 3.</p>
