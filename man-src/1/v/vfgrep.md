---
title: "vfgrep(1)"
name: "vfgrep"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfgrep/"
description: "vgrep, vegrep, vfgrep – print lines matching a pattern"
---

<p>vgrep, vegrep, vfgrep – print lines matching a pattern</p> <h2>SYNOPOSIS</h2>
<p><b>vgrep</b> [ <i>vbind-options</i> ] [ <b>-</b>[[<b>AB</b>] ]<i>num</i> ] [ <b>-</b>[<b>CEFGVBchilnsvwx</b>] ] [ <b>-e</b> ] <i>pattern</i> | <b>-f</b><i>file</i> ] [ <i>names...</i> ]</p> <h2>DESCRIPTION</h2>
<p><b>Vgrep</b> is GNU <b>grep</b> with a patch to access AtFS version objects. <i>Vgrep</i> searches the files and AtFS version objects listed in the arguments (or standard input if no names are given, or the name <b>-</b> is given) for lines containing a match to the given <i>pattern</i>. By default, <b>vgrep</b> prints the matching lines.</p>
<p>There are three major variants of <b>vgrep</b>, controlled by the following options.</p>
<dl> 
<dt><b>-G</b></dt> 
<dd>Interpret <i>pattern</i> as a basic regular expression (see below). This is the default.</dd> 
<dt><b>-E</b></dt> 
<dd>Interpret <i>pattern</i> as an extended regular expression (see below).</dd> 
<dt><b>-F</b></dt> 
<dd>Interpret <i>pattern</i> as a list of fixed strings, separated by newlines, any of which is to be matched.</dd>
</dl>
<p>In addition, two variant programs <b>vegrep</b> and <b>vfgrep</b> are available. <b>Vegrep</b> is similar (but not identical) to <b>vgrep -E</b>, and is compatible with the historical Unix <b>egrep</b>. <b>Vfgrep</b> is the same as <b>vgrep -F</b>.</p>
<p><i>Vgrep</i> understands the standard version binding options of the Shape toolkit. The <i>names</i> on the command line are replaced by the appropriate version IDs of the selected version object.</p>
<p>The <i>vbind-options</i> are shapeTools' standard options for version binding. A description of these options can be found in the manual page of <i>vbind</i>(1).</p>
<p>All variants of <b>vgrep</b> understand the following options:</p>
<dl> 
<dt><b>-</b><i>num</i></dt> 
<dd>Matches will be printed with <i>num</i> lines of leading and trailing context. However, <b>vgrep</b> will never print any given line more than once.</dd> 
<dt><b>-A</b><i> num</i></dt> 
<dd>Print <i>num</i> lines of trailing context after matching lines.</dd> 
<dt><b>-B</b><i> num</i></dt> 
<dd>Print <i>num</i> lines of leading context before matching lines.</dd> 
<dt><b>-C</b></dt> 
<dd>Equivalent to <b>-2</b>.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number of <b>vgrep</b> to standard error. This version number should be included in all bug reports (see below).</dd> 
<dt><b>-b</b></dt> 
<dd>Print the byte offset within the input file before each line of output.</dd> 
<dt><b>-c</b></dt> 
<dd>Suppress normal output; instead print a count of matching lines for each input file. With the <b>-v</b> option (see below), count non-matching lines.</dd> 
<dt><b>-e</b><i> pattern</i></dt> 
<dd>Use <i>pattern</i> as the pattern; useful to protect patterns beginning with <b>-</b>.</dd> 
<dt><b>-f</b><i> file</i></dt> 
<dd>Obtain the pattern from <i>file</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Suppress the prefixing of filenames on output when multiple files are searched.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore case distinctions in both the <i>pattern</i> and the input files.</dd> 
<dt><b>-L</b></dt> 
<dd>Suppress normal output; instead print the name of each input file from which no output would normally have been printed.</dd> 
<dt><b>-l</b></dt> 
<dd>Suppress normal output; instead print the name of each input file from which output would normally have been printed.</dd> 
<dt><b>-n</b></dt> 
<dd>Prefix each line of output with the line number within its input file.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet; suppress normal output.</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress error messages about nonexistent or unreadable files.</dd> 
<dt><b>-v</b></dt> 
<dd>Invert the sense of matching, to select non-matching lines.</dd> 
<dt><b>-w</b></dt> 
<dd>Select only those lines containing matches that form whole words. The test is that the matching substring must either be at the beginning of the line, or preceded by a non-word constituent character. Similarly, it must be either at the end of the line or followed by a non-word constituent character. Word-constituent characters are letters, digits, and the underscore.</dd> 
<dt><b>-x</b></dt> 
<dd>Select only those matches that exactly match the whole line.</dd>
</dl> <h2>REGULAR EXPRESSIONS</h2>
<p>A regular expression is a pattern that describes a set of strings. Regular expressions are constructed analagously to arithmetic expressions, by using various operators to combine smaller expressions.</p>
<p><b>Vgrep</b> understands two different versions of regular expression syntax: ``basic'' and ``extended.'' In GNU <b>grep</b>, there is no difference in available functionality using either syntax. In other implementations, basic regular expressions are less powerful. The following description applies to extended regular expressions; differences for basic regular expressions are summarized afterwards.</p>
<p>The fundamental building blocks are the regular expressions that match a single character. Most characters, including all letters and digits, are regular expressions that match themselves. Any metacharacter with special meaning may be quoted by preceding it with a backslash.</p>
<p>A list of characters enclosed by <b>[</b> and <b>]</b> matches any single character in that list; if the first character of the list is the caret <b>^</b> then it matches any character <i>not</i> in the list. For example, the regular expression <b>[0123456789]</b> matches any single digit. A range of ASCII characters may be specified by giving the first and last characters, separated by a hyphen. Finally, certain named classes of characters are predefined. Their names are self explanatory, and they are <b>[:alnum:]</b>, <b>[:alpha:]</b>, <b>[:cntrl:]</b>, <b>[:digit:]</b>, <b>[:graph:]</b>, <b>[:lower:]</b>, <b>[:print:]</b>, <b>[:punct:]</b>, <b>[:space:]</b>, <b>[:upper:]</b>, and <b>[:xdigit:].</b> For example, <b>[[:alnum:]]</b> means <b>[0-9A-Za-z]</b>, except the latter form is dependent upon the ASCII character encoding, whereas the former is portable. (Note that the brackets in these class names are part of the symbolic names, and must be included in addition to the brackets delimiting the bracket list.) Most metacharacters lose their special meaning inside lists. To include a literal <b>]</b> place it first in the list. Similarly, to include a literal <b>^</b> place it anywhere but first. Finally, to include a literal <b>-</b> place it last.</p>
<p>The period <b>.</b> matches any single character. The symbol <b>\w</b> is a synonym for <b>[[:alnum:]]</b> and <b>\W</b> is a synonym for <b>[^[:alnum]]</b>.</p>
<p>The caret <b>^</b> and the dollar sign <b>$</b> are metacharacters that respectively match the empty string at the beginning and end of a line. The symbols <b>\&lt;</b> and <b>\&gt;</b> respectively match the empty string at the beginning and end of a word. The symbol <b>\b</b> matches the empty string at the edge of a word, and <b>\B</b> matches the empty string provided it's <i>not</i> at the edge of a word.</p>
<p>A regular expression matching a single character may be followed by one of several repetition operators:</p>
<dl> 
<dt><b>?</b></dt> 
<dd>The preceding item is optional and matched at most once.</dd> 
<dt><b>*</b></dt> 
<dd>The preceding item will be matched zero or more times.</dd> 
<dt><b>+</b></dt> 
<dd>The preceding item will be matched one or more times.</dd> 
<dt><b>{</b><i>n</i><b>}</b></dt> 
<dd>The preceding item is matched exactly <i>n</i> times.</dd> 
<dt><b>{</b><i>n</i><b>,}</b></dt> 
<dd>The preceding item is matched <i>n</i> or more times.</dd> 
<dt><b>{,</b><i>m</i><b>}</b></dt> 
<dd>The preceding item is optional and is matched at most <i>m</i> times.</dd> 
<dt><b>{</b><i>n</i><b>,</b><i>m</i><b>}</b></dt> 
<dd>The preceding item is matched at least <i>n</i> times, but not more than <i>m</i> times.</dd>
</dl>
<p>Two regular expressions may be concatenated; the resulting regular expression matches any string formed by concatenating two substrings that respectively match the concatenated subexpressions.</p>
<p>Two regular expressions may be joined by the infix operator <b>|</b>; the resulting regular expression matches any string matching either subexpression.</p>
<p>Repetition takes precedence over concatenation, which in turn takes precedence over alternation. A whole subexpression may be enclosed in parentheses to override these precedence rules.</p>
<p>The backreference <b>\</b><i>n</i>, where <i>n</i> is a single digit, matches the substring previously matched by the <i>n</i>th parenthesized subexpression of the regular expression.</p>
<p>In basic regular expressions the metacharacters <b>?</b>, <b>+</b>, <b>{</b>, <b>|</b>, <b>(</b>, and <b>)</b> lose their special meaning; instead use the backslashed versions <b>\?</b>, <b>\+</b>, <b>\{</b>, <b>\|</b>, <b>\(</b>, and <b>\)</b>.</p>
<p>In <b>vegrep</b> the metacharacter <b>{</b> loses its special meaning; instead use <b>\{</b>.</p> <h2>DIAGNOSTICS</h2>
<p>Normally, exit status is 0 if matches were found, and 1 if no matches were found. (The <b>-v</b> option inverts the sense of the exit status.) Exit status is 2 if there were syntax errors in the pattern, inaccessible input files, or other system errors.</p> <h2>EXAMPLES</h2>
<p>Grep for ``foo'' in version 1.43 of smile.c:</p>
<dl> 
 
<dd>vgrep foo smile.c[1.43]</dd>
</dl>
<p>Grep for ``foo'' in the last version of smile.c (last saved version or busy file, if available):</p>
<dl> 
 
<dd>vgrep -last foo smile.c</dd>
</dl>
<p>Grep for ``foo'' in all versions of C files that have been created since February 14 1993:</p>
<dl> 
 
<dd>vgrep -since 14.2.93 foo \∗.c</dd>
</dl>
<p>Grep for ``foo'' in all versions carrying the symbolic name ``Release-2.3'':</p>
<dl> 
 
<dd>vgrep foo \∗[Release-2.3]</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-emacs/">emacs</a>(1), <a href="/docs/linux/man/1-ed/">ed</a>(1), <a href="/docs/linux/man/1-sh/">sh</a>(1), vbind(1), atread(3), <i>GNU Emacs Manual</i></p> <h2>BUGS</h2>
<p>Email bug reports to <b>bug-gnu-utils@prep.ai.mit.edu</b>. Be sure to include the word ``grep'' somewhere in the ``Subject:'' field.</p>
<p>Large repetition counts in the <b>{</b><i>m</i><b>,</b><i>n</i><b>}</b> construct may cause vgrep to use lots of memory. In addition, certain other obscure regular expressions require exponential time and space, and may cause <b>vgrep</b> to run out of memory.</p>
<p>Backreferences are very slow, and may require exponential time.</p>
