---

title: "pdfgrep(1)"
name: "pdfgrep"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfgrep/"
description: "pdfgrep – search PDF files for a regular expression"
---

<p>pdfgrep – search PDF files for a regular expression</p> <h2>SYNOPSIS</h2>
<pre><code>pdfgrep [OPTION...] PATTERN FILE...
pdfgrep [OPTION...] {-e PATTERN|-f FILE}... FILE...
pdfgrep [OPTION...] -r|-R PATTERN [FILE|DIR...]
pdfgrep [OPTION...] -r|-R {-e PATTERN|-f FILE}... [FILE|DIR...]</code></pre><h2>DESCRIPTION</h2>
<p>Search for <i>PATTERN</i> in each PDF <i>FILE</i> and print matching lines. By default, <i>PATTERN</i> is an extended regular expression.</p>
<p><b>pdfgrep</b> tries to be mostly compatible with <b>GNU grep</b> with some PDF-specific distinctions and additional options. Most notably, <b>-n</b> prints page instead of line numbers.</p> <h2>OPTIONS</h2> <h3>General Information</h3>
<p><b>--help</b></p>
<p>Print a short summary of the options.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version information.</p> <h3>Pattern Interpretation</h3>
<p><b>-F</b>, <b>--fixed-strings</b></p>
<p>Interpret <i>PATTERN</i> as a list of fixed strings separated by newlines, any of which is to be matched.</p>
<p><b>-P</b>, <b>--perl-regexp</b></p>
<p>Interpret <i>PATTERN</i> as a Perl compatible regular expression (PCRE2). See <i><a href="/docs/linux/man/3-pcre2syntax/">pcre2syntax</a></i>(3) for a quick overview.</p> <h3>Matching Control</h3>
<p><b>-e</b> <i>PATTERN</i>, <b>--regexp=</b><i>PATTERN</i></p>
<p>Use <i>PATTERN</i> as the pattern to search for. If this option is specified multiple times or combined with <b>--file</b>, all patterns are tried in turn until one of them matches.</p>
<p><b>-f</b> <i>FILE</i>, <b>--file=</b><i>FILE</i></p>
<p>Read patterns from <i>FILE</i>, one per line. If <i>FILE</i> contains multiple patterns or if this option is applied multiple times or combined with <b>-e</b>, all patterns are tried in turn until one of them matches. An empty pattern list matches nothing.</p>
<p><b>-i</b>, <b>--ignore-case</b></p>
<p>Ignore case distinctions in both the <i>PATTERN</i> and the input files.</p> <h3>General Output Control</h3>
<p><b>-c</b>, <b>--count</b></p>
<p>Suppress normal output. Instead print the number of matches for each input file. Note that unlike grep, multiple matches on the same page will be counted individually.</p>
<p><b>-p</b>, <b>--page-count</b></p>
<p>Like <b>-c</b>, but prints the number of matches per page. Implies <b>-n</b>.</p>
<p><b>--color</b> <i>WHEN</i></p>
<p>Surround file names, page numbers and matched text with escape sequences to display them in color on the terminal. <i>WHEN</i> can be:</p><table> <tr> <td style="vertical-align: top;"><b>always</b></td> <td style="vertical-align: top;">Always use colors, even when stdout is not a terminal.</td> </tr> <tr> <td style="vertical-align: top;"><b>never</b></td> <td style="vertical-align: top;">Do not use colors.</td> </tr> <tr> <td style="vertical-align: top;"><b>auto</b></td> <td style="vertical-align: top;">Use colors only when stdout is a terminal (this is the default).</td> </tr>
</table>
 <p><b>-L</b>, <b>--files-without-match</b></p>
<p>Suppress normal output. Instead print the name of each input file that doesn’t contain a match. This works well with <b>-Z</b>, but many other output options like <b>-n</b> or <b>-c</b> are ignored when <b>-L</b> is specified.</p>
<p><b>-l</b>, <b>--files-with-matches</b></p>
<p>Suppress normal output. Instead print the name of each input file that contains a match. This works well with <b>-Z</b>, but many other output options like <b>-n</b> or <b>-c</b> are ignored when <b>-l</b> is specified.</p>
<p><b>-m</b>, <b>--max-count</b> <i>NUM</i></p>
<p>Stop reading a file after <i>NUM</i> matches. When the -c or --count option is also used, pdfgrep does not output a count greater than <i>NUM</i>.</p>
<p><b>-o</b>, <b>--only-matching</b></p>
<p>Print only the matched part of a line without any surrounding context.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress all normal output to stdout. Exit immediately with exit status 0 if a match is found, even in case of errors. Use this if you only care about the presence of matches, not their number or content.</p> <h3>Line Prefix Control</h3>
<p><b>-H</b>, <b>--with-filename</b></p>
<p>Print the file name for each match. This is the default setting when there is more than one file to search.</p>
<p><b>-h</b>, <b>--no-filename</b></p>
<p>Suppress the prefixing of file name on output. This is the default setting when there is only one file to search.</p>
<p><b>-n</b>, <b>--page-number</b>[=<i>TYPE</i>]</p>
<p>Prefix each match with the number of the page where it was found.</p><p>The optional argument <i>TYPE</i> controls how page numbers are determined. If present, it can be one of the following:</p>
<table> <tr> <td style="vertical-align: top;"><b>index</b></td> <td style="vertical-align: top;">The index of the page in the PDF, starting at 1 for the first page. This is the default.</td> </tr> <tr> <td style="vertical-align: top;"><b>label</b></td> <td style="vertical-align: top;">The PDF page label. This can be an arbitrary string per page, set by the PDF creator (e.g. roman numerals for the first few pages).</td> </tr>
</table>
 <p><b>-Z</b>, <b>--null</b></p>
<p>Output a null byte (called <i>NUL</i> in ASCII and '\0' in C) instead of the colon that usually separates a filename from the rest of the line. This option makes the output unambiguous in the presence of colons, spaces or newlines in the filename. It can be used in conjunction with commands such as <i>xargs -0</i> or <i>perl -0</i>.</p>
<p><b>--match-prefix-separator</b> <i>SEP</i></p>
<p>Changes the colon used to separate filename, line number and text in the output to <i>SEP</i>, which can be an arbitrary string. This is useful when filenames contain colons, but only for interactive usage. For scripting, <b>--null</b> should be used.</p> <h3>Context Control</h3>
<p><b>-A</b> <i>NUM</i>, <b>--after-context=NUM</b></p>
<p>Print <i>NUM</i> lines of context after matching lines. Contiguous groups of matches are separated by a line containing <b>--</b>. With <b>-o</b>, this option has no effect.</p>
<p><b>-B</b> <i>NUM</i>, <b>--before-context=NUM</b></p>
<p>Print <i>NUM</i> lines of context before matching lines. Contiguous groups of matches are separated by a line containing <b>--</b>. With <b>-o</b>, this option has no effect.</p>
<p><b>-C</b> <i>NUM</i>, <b>--context=NUM</b></p>
<p>Print <i>NUM</i> lines of context before and after matching lines. Contiguous groups of matches are separated by a line containing <b>--</b>. With <b>-o</b>, this option has no effect.</p> <h3>File Selection</h3>
<p><b>-r</b>, <b>--recursive</b></p>
<p>Recursively search all files (restricted by <b>--include</b> and <b>--exclude</b>) under each directory, following symlinks only if they are on the command line.</p>
<p><b>-R</b>, <b>--dereference-recursive</b></p>
<p>Same as <b>-r</b>, but follows all symlinks.</p>
<p><b>--exclude=</b><i>GLOB</i></p>
<p>Skip files whose base name matches <i>GLOB</i>. See <i><a href="/docs/linux/man/7-glob/">glob</a></i>(7) for wildcards you can use. You can use this option multiple times to exclude more patterns. It takes precedence over <b>--include</b>. Note, that in- and excludes apply only to files found via <b>--recursive</b> and not to the argument list.</p>
<p><b>--include=</b><i>GLOB</i></p>
<p>Only search files whose base name matches <i>GLOB</i>. See <b>--exclude</b> for details. The default is <i>*.[Pp][Dd][Ff]</i>.</p> <h3>Other Options</h3>
<p><b>--cache</b></p>
<p>Use a cache for the rendered text to speed up the operation on large files.</p>
<p><b>--password=</b><i>PASSWORD</i></p>
<p>Use PASSWORD to decrypt the PDF-files. Can be specified multiple times; all passwords will be tried on all PDFs. <b>Note</b> that this password will show up in your command history and the output of <i><a href="/docs/linux/man/1-ps/">ps</a></i>(1). So please do not use this if the security of <i>PASSWORD</i> is important.</p>
<p><b>--page-range=</b><i>RANGE</i></p>
<p>Limit search to a specified set of pages. <i>RANGE</i> is a comma separated list of either a single page number or a range expression of the form PAGE1-PAGE2. Example: 2-3,5,7-10.</p>
<p><b>--debug</b></p>
<p>Enable debug output. <b>Note</b>: Due to limitations of poppler before version 0.30.0, some debug output is also printed without <b>--debug</b> when using such a poppler version.</p>
<p><b>--warn-empty</b></p>
<p>Print a warning to <i>stderr</i> if a PDF contains no searchable text. This is the case for PDFs that consist only of images, for example scanned documents.</p>
<p><b>--unac</b></p>
<p>Remove accents and ligatures from both the search pattern and the PDF documents. This is useful if you want to search for a word containing &quot;ae&quot;, but the PDF uses the single character &quot;æ&quot; instead. See <b>unac(3)</b> and <b>unaccent(1)</b> for details.</p><p><b>This option is experimental and only available if pdfgrep is compiled with unac support.</b></p> <h2>EXIT STATUS</h2>
<p>Normally, the exit status is 0 if at least one match is found, 1 if no match is found and 2 if an error occurred. But if the <b>--quiet</b> or <b>-q</b> option is used and a match was found, <b>pdfgrep</b> will return 0 regardless of errors.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The behavior of <b>pdfgrep</b> is affected by the following environment variable.</p>
<p><b>GREP_COLORS</b></p>
<p>Specifies the colors and other attributes used to highlight various parts of the output. The syntax and values are like <b>GREP_COLORS</b> of <b>grep</b>. See <i><a href="/docs/linux/man/1-grep/">grep</a></i>(1) for more details. Currently only the capabilities <b>mt</b>, <b>ms</b>, <b>mc</b>, <b>fn</b>, <b>ln</b> and <b>se</b> are used by <b>pdfgrep</b>, where <b>mt</b>, <b>ms</b> and <b>mc</b> have the same effect.</p> <h2>FILES</h2>
<p><b>${XDG_CACHE_HOME}/pdfgrep/</b>*</p>
<p>Cache files written and used when <b>--cache</b> is enabled. At most 200 cache entries older than a day are retained.</p> <h2>EXAMPLES</h2>
<p><b>Print the first ten lines matching </b><b></b><i>pattern</i><b> and print their page number:</b></p>  <pre>pdfgrep -n --max-count 10 pattern foo.pdf</pre> <p><b>Search all .pdf files whose names begin with </b><b></b><i>foo</i><b> recursively in the current directory:</b></p>  <pre>pdfgrep -r --include &quot;foo*.pdf&quot; pattern</pre> <p><b>Search all PDFs in the current directory for </b><b></b><i>foo</i><b> that also contain </b><b></b><i>bar</i><b>:</b></p>  <pre>pdfgrep -Z --files-with-matches &quot;bar&quot; *.pdf | xargs -0 pdfgrep -H foo</pre> <p><b>Search all .pdf files that are smaller than 12M recursively in the current directory:</b></p>  <pre>find . -name &quot;*.pdf&quot; -size -12M -print0 | xargs -0 pdfgrep pattern</pre> <p>Note that in contrast to the previous examples, this task could not be solved with pdfgrep alone, but the Unix tools <b><a href="/docs/linux/man/1-find/">find</a>(1)</b> and <b><a href="/docs/linux/man/1-xargs/">xargs</a>(1)</b> had to be used. That’s because pdfgrep itself doesn’t include options to exclude files by their size. But as you see, it doesn’t have to!</p> <p><b>Search all .pdf files in the current directory in parallel on a multcore CPU</b></p>  <pre>find . -name &quot;*.pdf&quot; -print0 | parallel -q0 pdfgrep -H foobar</pre> <p>This uses GNU <b><a href="/docs/linux/man/1-parallel/">parallel</a>(1)</b> in addition fo <b><a href="/docs/linux/man/1-find/">find</a>(1)</b> to search multiple files in parallel on multicore processors. Doing this can lead to a good speedup if you have multiple files to search and an underused CPU.</p> <h2>BUGS</h2> <h3>Reporting Bugs</h3>
<p>Bugs can either be reportet to the mailing list (pdfgrep-users@pdfgrep.org) or to the bugtracker on gitlab (https://gitlab.com/pdfgrep/pdfgrep/issues).</p> <h2>AUTHORS</h2>
<p><b>pdfgrep</b> is maintained by Hans-Peter Deifel.</p>
<p>See the <i>AUTHORS</i> file in the source for a full list of contributors.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grep/">grep</a>(1), <a href="/docs/linux/man/3-pcre2/">pcre2</a>(3), <a href="/docs/linux/man/7-regex/">regex</a>(7)</p>
<p>See pdfgrep’s website https://pdfgrep.org for more information, downloads, git repository and more.</p>
