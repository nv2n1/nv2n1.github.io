---

title: "agrep(1)"
name: "agrep"
section: "1"
letter: "a"
url: "/docs/linux/man/1-agrep/"
description: "agrep – search a file for a string or regular expression, with approximate matching capabilities"
---

<p>agrep – search a file for a string or regular expression, with approximate matching capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>agrep [ -#cdehiklnpstvwxBDGIS ] pattern [ -f patternfile ] [ filename... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>agrep</b> searches the input <i>filenames</i> (standard input is the default, but see a warning under LIMITATIONS) for records containing strings which either <i>exactly</i> or <i>approximately</i> match a pattern. A record is by default a line, but it can be defined differently using the -d option (see below). Normally, each record found is copied to the standard output. Approximate matching allows finding records that contain the pattern with several errors including substitutions, insertions, and deletions. For example, Massechusets matches Massachusetts with two errors (one substitution and one insertion). Running <b>agrep</b> -2 Massechusets foo outputs all lines in foo containing any string with at most 2 errors from Massechusets.</p>
<p><b>agrep</b> supports many kinds of queries including arbitrary wild cards, sets of patterns, and in general, regular expressions. See PATTERNS below. It supports most of the options supported by the <b>grep</b> family plus several more (but it is not 100% compatible with grep). For more information on the algorithms used by agrep see Wu and Manber, &quot;Fast Text Searching With Errors,&quot; Technical report #91-11, Department of Computer Science, University of Arizona, June 1991 (available by anonymous ftp from cs.arizona.edu in agrep/agrep.ps.1), and Wu and Manber, &quot;Agrep -- A Fast Approximate Pattern Searching Tool&quot;, To appear in USENIX Conference 1992 January (available by anonymous ftp from cs.arizona.edu in agrep/agrep.ps.2).</p>
<p>As with the rest of the <b>grep</b> family, the characters `<b>$</b>', `^<b>',</b> `<b>∗</b>', `<b>[</b>'<b>,</b> `<b>]</b>'<b>,</b> `<b>^</b>', `<b>|</b>', `<b>(</b>', `<b>)</b>', `<b>!</b>', and `<b>\</b>' can cause unexpected results when included in the <i>pattern</i>, as these characters are also meaningful to the shell. To avoid these problems, one should always enclose the entire pattern argument in single quotes, i.e., 'pattern'. Do not use double quotes (&quot;).</p>
<p>When <b>agrep</b> is applied to more than one input file, the name of the file is displayed preceding each line which matches the pattern. The filename is not displayed when processing a single file, so if you actually want the filename to appear, use <b>/dev/null</b> as a second file in the list.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-<i>#</i></b></dt> 
<dd><i>#</i> is a non-negative integer (at most 8) specifying the maximum number of errors permitted in finding the approximate matches (defaults to zero). Generally, each insertion, deletion, or substitution counts as one error. It is possible to adjust the relative cost of insertions, deletions and substitutions (see -I -D and -S options).</dd> 
<dt><b>-c</b></dt> 
<dd>Display only the count of matching records.</dd> 
<dt><b>-d '<i>delim</i>'</b></dt> 
<dd>Define <i>delim</i> to be the separator between two records. The default value is '$', namely a record is by default a line. <i>delim</i> can be a string of size at most 8 (with possible use of ^ and $), but not a regular expression. Text between two <i>delim</i>'s, before the first <i>delim</i>, and after the last <i>delim</i> is considered as one record. For example, -d '$$' defines paragraphs as records and -d '^From ' defines mail messages as records. <b>agrep</b> matches each record separately. This option does not currently work with regular expressions.</dd> 
<dt><b>-e</b><i> pattern</i></dt> 
<dd>Same as a simple <i>pattern</i> argument, but useful when the <i>pattern</i> begins with a `<b>-</b>'.</dd> 
<dt><b>-f</b><i> patternfile</i></dt> 
<dd><i>patternfile</i> contains a set of (simple) patterns. The output is all lines that match at least one of the patterns in <i>patternfile.</i> Currently, the -f option works only for exact match and for simple patterns (any meta symbol is interpreted as a regular character); it is compatible only with -c, -h, -i, -l, -s, -v, -w, and -x options. see LIMITATIONS for size bounds.</dd> 
<dt><b>-h</b></dt> 
<dd>Do not display filenames.</dd> 
<dt><b>-i</b></dt> 
<dd>Case-insensitive search — e.g., &quot;A&quot; and &quot;a&quot; are considered equivalent.</dd> 
<dt><b>-k</b></dt> 
<dd>No symbol in the pattern is treated as a meta character. For example, agrep -k 'a(b|c)*d' foo will find the occurrences of a(b|c)*d in foo whereas agrep 'a(b|c)*d' foo will find substrings in foo that match the regular expression 'a(b|c)*d'.</dd> 
<dt><b>-l</b></dt> 
<dd>List only the files that contain a match. This option is useful for looking for files containing a certain pattern. For example, &quot; agrep -l 'wonderful' * &quot; will list the names of those files in current directory that contain the word 'wonderful'.</dd> 
<dt><b>-n</b></dt> 
<dd>Each line that is printed is prefixed by its record number in the file.</dd> 
<dt><b>-p</b></dt> 
<dd>Find records in the text that contain a supersequence of the pattern. For example, <b> agrep -p DCS foo</b> <b>will match &quot;Department of Computer Science.&quot;</b></dd> 
<dt><b>-s</b></dt> 
<dd>Work silently, that is, display nothing except error messages. This is useful for checking the error status.</dd> 
<dt><b>-t</b></dt> 
<dd>Output the record starting from the end of <i>delim</i> to (and including) the next <i>delim.</i> This is useful for cases where <i>delim</i> should come at the end of the record.</dd> 
<dt><b>-v</b></dt> 
<dd>Inverse mode — display only those records that <i>do not</i> contain the pattern.</dd> 
<dt><b>-w</b></dt> 
<dd>Search for the pattern as a word — i.e., surrounded by non-alphanumeric characters. The non-alphanumeric <b>must</b> surround the match; they cannot be counted as errors. For example, <b>agrep</b> -w -1 car will match cars, but not characters.</dd> 
<dt><b>-x</b></dt> 
<dd>The pattern must match the whole line.</dd> 
<dt><b>-y</b></dt> 
<dd>Used with -B option. When -y is on, agrep will always output the best matches without giving a prompt.</dd> 
<dt><b>-B</b></dt> 
<dd>Best match mode. When -B is specified and no exact matches are found, agrep will continue to search until the closest matches (i.e., the ones with minimum number of errors) are found, at which point the following message will be shown: &quot;the best match contains x errors, there are y matches, output them? (y/n)&quot; The best match mode is not supported for standard input, e.g., pipeline input. When the -#, -c, or -l options are specified, the -B option is ignored. In general, -B may be slower than -#, but not by very much.</dd> 
<dt><b>-D<i>k</i></b></dt> 
<dd>Set the cost of a deletion to <i>k</i> (<i>k</i> is a positive integer). This option does not currently work with regular expressions.</dd> 
<dt><b>-G</b></dt> 
<dd>Output the files that contain a match.</dd> 
<dt><b>-I<i>k</i></b></dt> 
<dd>Set the cost of an insertion to <i>k</i> (<i>k</i> is a positive integer). This option does not currently work with regular expressions.</dd> 
<dt><b>-S<i>k</i></b></dt> 
<dd>Set the cost of a substitution to <i>k</i> (<i>k</i> is a positive integer). This option does not currently work with regular expressions.</dd>
</dl> <h2>PATTERNS</h2>
<p><i>agrep</i> supports a large variety of patterns, including simple strings, strings with classes of characters, sets of strings, wild cards, and regular expressions.</p>
<dl> 
<dt><b>Strings</b></dt> 
<dd>any sequence of characters, including the special symbols `^' for beginning of line and `$' for end of line. The special characters listed above ( `<b>$</b>', `^<b>',</b> `<b>∗</b>', `<b>[</b>'<b>,</b> `<b>^</b>', `<b>|</b>', `<b>(</b>', `<b>)</b>', `<b>!</b>', and `<b>\</b>' ) should be preceded by `\' if they are to be matched as regular characters. For example, \^abc\\ corresponds to the string ^abc\, whereas ^abc corresponds to the string abc at the beginning of a line.</dd> 
<dt><b>Classes of characters</b></dt> 
<dd>a list of characters inside [] (in order) corresponds to any character from the list. For example, [a-ho-z] is any character between a and h or between o and z. The symbol `^' inside [] complements the list. For example, [^i-n] denote any character in the character set except character 'i' to 'n'. The symbol `^' thus has two meanings, but this is consistent with egrep. The symbol `.' (don't care) stands for any symbol (except for the newline symbol).</dd> 
<dt><b>Boolean operations</b></dt> 
<dd><b>agrep</b> supports an `and' operation `;' and an `or' operation `,', but not a combination of both. For example, 'fast;network' searches for all records containing both words.</dd> 
<dt><b>Wild cards</b></dt> 
<dd>The symbol '#' is used to denote a wild card. # matches zero or any number of arbitrary characters. For example, ex#e matches example. The symbol # is equivalent to .* in egrep. In fact, .* will work too, because it is a valid regular expression (see below), but unless this is part of an actual regular expression, # will work faster.</dd> 
<dt><b>Combination of exact and approximate matching</b></dt> 
<dd>any pattern inside angle brackets &lt;&gt; must match the text exactly even if the match is with errors. For example, &lt;mathemat&gt;ics matches mathematical with one error (replacing the last s with an a), but mathe&lt;matics&gt; does not match mathematical no matter how many errors we allow.</dd> 
<dt><b>Regular expressions</b></dt> 
<dd>The syntax of regular expressions in <b>agrep</b> is in general the same as that for <b>egrep</b>. The union operation `|', Kleene closure `*', and parentheses () are all supported. Currently '+' is not supported. Regular expressions are currently limited to approximately 30 characters (generally excluding meta characters). Some options (-d, -w, -f, -t, -x, -D, -I, -S) do not currently work with regular expressions. The maximal number of errors for regular expressions that use '*' or '|' is 4.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>agrep -2 -c ABCDEFG foo</dt> 
<dd>gives the number of lines in file foo that contain ABCDEFG within two errors.</dd> 
<dt>agrep -1 -D2 -S2 'ABCD#YZ' foo</dt> 
<dd>outputs the lines containing ABCD followed, within arbitrary distance, by YZ, with up to one additional insertion (-D2 and -S2 make deletions and substitutions too &quot;expensive&quot;).</dd> 
<dt>agrep -5 -p abcdefghij /path/to/dictionary/words</dt> 
<dd>outputs the list of all words containing at least 5 of the first 10 letters of the alphabet <i>in order</i>. (Try it: any list starting with academia and ending with sacrilegious must mean something!)</dd> 
<dt>agrep -1 'abc[0-9](de|fg)*[x-z]' foo</dt> 
<dd>outputs the lines containing, within up to one error, the string that starts with abc followed by one digit, followed by zero or more repetitions of either de or fg, followed by either x, y, or z.</dd> 
<dt>agrep -d '^From ' 'breakdown;internet' mbox</dt> 
<dd>outputs all mail messages (the pattern '^From ' separates mail messages in a mail file) that contain keywords 'breakdown' and 'internet'.</dd> 
<dt>agrep -d '$$' -1 '&lt;word1&gt; &lt;word2&gt;' foo</dt> 
<dd>finds all paragraphs that contain word1 followed by word2 with one error in place of the blank. In particular, if word1 is the last word in a line and word2 is the first word in the next line, then the space will be substituted by a newline symbol and it will match. Thus, this is a way to overcome separation by a newline. Note that -d '$$' (or another delim which spans more than one line) is necessary, because otherwise agrep searches only one line at a time.</dd> 
<dt>agrep '^agrep' &lt;this manual&gt;</dt> 
<dd>outputs all the examples of the use of agrep in this man pages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ed/">ed</a></b>(1), <b><a href="/docs/linux/man/1-ex/">ex</a></b>(1), <b>grep</b>(1V), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1).</p> <h2>BUGS/LIMITATIONS</h2>
<p>Any bug reports or comments will be appreciated! Please mail them to sw@cs.arizona.edu or udi@cs.arizona.edu</p>
<p>Regular expressions do not support the '+' operator (match 1 or more instances of the preceding token). These can be searched for by using this syntax in the pattern:</p>
<p> <br/> '<i>pattern</i><b>(</b><i>pattern</i><b>)*</b>' <br/>
</p>
<p>(search for strings containing one instance of the pattern, followed by 0 or more instances of the pattern).</p>
<p>The following can cause an infinite loop: <b>agrep</b> pattern * &gt; output_file. If the number of matches is high, they may be deposited in output_file before it is completely read leading to more matches of the pattern within output_file (the matches are against the whole directory). It's not clear whether this is a &quot;bug&quot; (grep will do the same), but be warned.</p>
<p>The maximum size of the <i>patternfile</i> is limited to be 250Kb, and the maximum number of patterns is limited to be 30,000.</p>
<p>Standard input is the default if no input file is given. However, if standard input is keyed in directly (as opposed to through a pipe, for example) agrep may not work for some non-simple patterns.</p>
<p>There is no size limit for simple patterns. More complicated patterns are currently limited to approximately 30 characters. Lines are limited to 1024 characters. Records are limited to 48K, and may be truncated if they are larger than that. The limit of record length can be changed by modifying the parameter Max_record in agrep.h.</p> <h2>DIAGNOSTICS</h2>
<p>Exit status is 0 if any matches are found, 1 if none, 2 for syntax errors or inaccessible files.</p> <h2>AUTHORS</h2>
<p>Sun Wu and Udi Manber, Department of Computer Science, University of Arizona, Tucson, AZ 85721. {sw|udi}@cs.arizona.edu.</p>
