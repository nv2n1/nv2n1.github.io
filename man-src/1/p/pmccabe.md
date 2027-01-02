---
title: "pmccabe(1)"
name: "pmccabe"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmccabe/"
description: "pmccabe – calculate McCabe cyclomatic complexity or non-commented line counts for C and C++ programs"
---

<p>pmccabe – calculate McCabe cyclomatic complexity or non-commented line counts for C and C++ programs</p> <h2>SYNOPSIS</h2>
<pre><code>pmccabe [-bCdfFntTvVxX?] [file(s)]</code></pre><h2>DESCRIPTION</h2>
<p><i>pmccabe</i> processes the named files, or standard input if none are named. In default mode it calculates statistics including McCabe cyclomatic complexity for each function. The files are expected to be either C (ANSI or K&amp;R) or C++.</p>
<dl> 
<dt><b>-?</b></dt> 
<dd>Print an informative usage message.</dd> 
<dt><b>-v</b></dt> 
<dd>Print column headers</dd> 
<dt><b>-V</b></dt> 
<dd>Print <i>pmccabe</i> version number  </dd>
</dl> <h3>De-commenting mode</h3>
<dl> 
<dt><b>-d</b></dt> 
<dd>Intended to help count non-commented source lines via something like:</dd>
<dd>pmccabe -d *.c | grep -v '^[&lt;blank&gt;&lt;tab&gt;]*$' | wc -l <p>Comments are removed, <i>cpp</i> directives are replaced by <b>cpp</b>, string literals are replaced by <b>STRINGLITERAL</b>, character constants are replaced by <b>CHARLITERAL</b>. The resulting source code is much easier to parse. This is the first step performed by <i>pmccabe</i> so that its parser can be simpler.</p> </dd></dl>
<p>Only <b>-X</b> and <b>-x</b> work sensibly with <b>-d</b>.</p>

<dl> 
<dt><b>-X</b></dt> 
<dd>instructs <i>pmccabe</i> to use a better approximation of the C preprocessor (courtesy of Matt Hargett) than the original one. <b>WARNING!</b> if you have archived results using the old algorithm, they may break because <b>-X</b> is now the default.  </dd> 
<dt><b>-x</b></dt> 
<dd><i>pmccabe</i> uses the original rudimentary approximation of the C preprocessor (described below). <b>WARNING!</b> This is no longer the default algorithm as of version 2.8 and may be removed after version 2.8.  </dd>
</dl> <h3>Line-counting mode</h3>
<dl> 
<dt><b>-n</b></dt> 
<dd>Counts non-commented source lines. The output format is identical to that of the <i>anac</i> program except that column headers and totals must be requested if desired. If you want column headers add <b>-v</b>. If you want totals add <b>-t</b>. If all you want is totals add <b>-T</b>.  </dd>
</dl> <h3>Complexity mode (default)</h3>
<dl> 
<dt><b>-C</b></dt> 
<dd>Custom output format - don't use it.</dd> 
<dt><b>-c</b></dt> 
<dd>Report non-commented, non-blank lines per function (and file) instead of the raw number of lines. <b>Note that pre-processor directives are NOT counted.</b></dd> 
<dt><b>-b</b></dt> 
<dd>Output format compatible with compiler error browsing tools which understand &quot;classic&quot; compiler errors. Numerical sorting on this format is possible using:</dd>
<dd>sort -n +1 -t%</dd></dl>
<dl> 
<dt><b>-t</b></dt> 
<dd>Print column totals. Note the total number of lines is *NOT* the number of non-commented source lines - it's the same as would be reported by &quot;wc -l&quot;.</dd> 
<dt><b>-T</b></dt> 
<dd>Print column totals *ONLY*.</dd> 
<dt><b>-f</b></dt> 
<dd>Include per-file totals along with the per-function totals.</dd> 
<dt><b>-F</b></dt> 
<dd>Print per-file totals but NOT per-function totals.  </dd>
</dl> <h3>Parsing</h3>
<p><i>pmccabe</i> ignores all <i>cpp</i> preprocessor directives - calculating the complexity of the appearance of the code rather than the complexity after the preprocessor mangles the code. This is especially important since simple things like <i><a href="/docs/linux/man/3-getchar/">getchar</a>(3)</i> expand into macros which increase complexity.</p>
 <h3>Output Format</h3>
<p>A line is written to standard output for each function found of the form:</p>
<dl> 
 
<dd> <pre>Modified McCabe Cyclomatic Complexity
|   Traditional McCabe Cyclomatic Complexity
|       |    # Statements in function
|       |        |   First line of function
|       |        |       |   # lines in function
|       |        |       |       |  filename(definition line number):function
|       |        |       |       |           |
5       6       11      34      27      gettoken.c(35): matchparen</pre> </dd>
</dl>
<p>Column 1 contains cyclomatic complexity calculated by adding 1 (for the function) to the occurrences of <b>for</b>, <b>if</b>, <b>while</b>, <b>switch</b>, <b>&amp;&amp;</b>, <b>||</b>, and <b>?</b>. Unlike &quot;normal&quot; McCabe cyclomatic complexity, each case in a switch statement is not counted as additional complexity. This treatment of switch statements and complexity may be more useful than the &quot;normal&quot; measure for judging maintenance effort and code difficulty.</p>
<p>Column 2 is the cyclomatic complexity calculated in the &quot;usual&quot; way with regard to switch statements. Specifically it is calculated as in column 1 but counting each <b>case</b> rather than the <b>switch</b> and may be more useful than column 1 for judging testing effort.</p>
<p>Column 3 contains a statement count. It is calculated by adding each occurrence of <b>for</b>,<b> if</b>,<b> while</b>, <b>switch</b>, <b>?</b>, and semicolon within the function. One possible surprise is that <b>for</b> statements have a minimum statement count of 3. This is realistic since <b>for(A; B; C){...}</b> is really shorthand for <b>A; while (B) { ... C;}</b>. The number of statements within a file is the sum of the number of statements for each function implemented within that file, plus one for each of those functions (because functions are statements too), plus one for each other file-scoped statement (usually declarations).</p>
<p>Column 4 contains the first line number in the function. This is not necessarily the same line on which the function name appears.</p>
<p>Column 5 is the number of lines of the function, from the number in column 4 through the line containing the closing curly brace.</p>
<p>The final column contains the file name, line number on which the function name occurs, and the name of the function.</p> <h2>APPLICATIONS</h2>
<p>The obvious application of <i>pmccabe</i> is illustrated by the following which gives a list of the &quot;top ten&quot; most complex functions:</p>
<dl> 
 
<dd> <pre>pmccabe *.c | sort -nr | head -10</pre> </dd>
</dl>
<p>Many files contain more than one C function and sometimes it would be useful to extract each function separately. <b>matchparen()</b> (see example output above) can be extracted from gettoken.c by extracting 27 lines starting with line 34. This can form the basis of tools which operate on functions instead of files (e.g., use as a front-end for <i><a href="/docs/linux/man/1-diff/">diff</a>(1)</i>).</p> <h2>DIAGNOSTICS</h2>
<p><i>pmccabe</i> returns a nonzero exit status if files could not be opened and upon encountering some parsing errors.</p>
<p>Error messages to standard error, usually explaining that the parser is confused about something, mimic classic C compiler error messages.</p> <h2>WARNINGS</h2>
<p><i>pmccabe</i> is confused by unmatched curly braces or parentheses which sometimes occur with hasty use of <i>cpp</i> directives. In these cases a diagnostic is printed and the complexity results for the files named may be unreliable. Most times the &quot;#ifdef&quot; directives may be modified such that the curly braces match. Note that if <i>pmccabe</i> is confused by a <i>cpp</i> directive, most pretty printers will be too. In some cases, preprocessing with <i>unifdef</i>(1) may be appropriate.</p>
<p>Statement counting could arguably be improved by: counting occurrences of the comma operator, multiple assignments, assignments within conditional tests, and logical conjunction. However since there is no crisp statement definition from the language or from people I've queried, statement counting will probably not be improved. If you have a crisp definition I'll be happy to consider it.</p>
<p>Templates cause <i>pmccabe</i>'s scanner to exit.</p>
<p>It's a shame that <i>ctags</i> output isn't provided.</p>
 <h2>AUTHOR</h2>
<p>Paul Bame</p>
 <h2>SEE ALSO</h2>
<p><i>codechanges</i>(1), <i>decomment</i>(1), <i>vifn</i>(1), <i><a href="/docs/linux/man/1-sort/">sort</a></i>(1), <i><a href="/docs/linux/man/1-diff/">diff</a></i>(1), <i><a href="/docs/linux/man/1-wc/">wc</a></i>(1), <i><a href="/docs/linux/man/1-grep/">grep</a></i>(1), <i>unifdef</i>(1), <i><a href="/docs/linux/man/1-head/">head</a></i>(1), <i>anac</i>(1)</p>
<p>https://gitlab.com/pmccabe/pmccabe</p>
