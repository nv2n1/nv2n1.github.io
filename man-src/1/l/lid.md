---

title: "lid(1)"
name: "lid"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lid/"
description: "lid – Query ID database and report results"
---

<p>lid – Query ID database and report results</p> <h2>SYNOPSIS</h2>
<pre><code>lid [OPTION]... PATTERN...</code></pre><h2>DESCRIPTION</h2>
<p>Query ID database and report results. By default, output consists of multiple lines, each line containing the matched identifier followed by the list of file names in which it occurs.</p>
<dl> 
<dt><b>-f</b>, <b>--file</b>=<i>FILE</i></dt> 
<dd>file name of ID database</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>match PATTERN case insensitively</dd> 
<dt><b>-l</b>, <b>--literal</b></dt> 
<dd>match PATTERN as a literal string</dd> 
<dt><b>-r</b>, <b>--regexp</b></dt> 
<dd>match PATTERN as a regular expression</dd> 
<dt><b>-w</b>, <b>--word</b></dt> 
<dd>match PATTERN as a delimited word</dd> 
<dt><b>-s</b>, <b>--substring</b></dt> 
<dd>match PATTERN as a substring</dd>
<dd>Note: If PATTERN contains extended regular expression metacharacters, it is interpreted as a regular expression substring. Otherwise, PATTERN is interpreted as a literal word.</dd></dl>
<dl> 
<dt><b>-k</b>, <b>--key</b>=<i>STYLE</i></dt> 
<dd>STYLE is one of `token', `pattern' or `none'</dd> 
<dt><b>-R</b>, <b>--result</b>=<i>STYLE</i></dt> 
<dd>STYLE is one of `filenames', `grep', `edit' or `none'</dd> 
<dt><b>-S</b>, <b>--separator</b>=<i>STYLE</i></dt> 
<dd>STYLE is one of `braces', `space' or `newline' and only applies to file names when `--result=filenames'</dd>
<dd>The above STYLE options control how query results are presented. Defaults are <b>--key</b>=<i>token</i> <b>--result</b>=<i>filenames</i> <b>--separator</b>=<i>space</i></dd></dl>
<dl> 
<dt><b>-F</b>, <b>--frequency</b>=<i>FREQ</i></dt> 
<dd>find tokens that occur FREQ times, where FREQ is a range expressed as `N..M'. If N is omitted, it defaults to 1, if M is omitted it defaults to MAX_USHRT</dd> 
<dt><b>-a</b>, <b>--ambiguous</b>=<i>LEN</i></dt> 
<dd>find tokens whose names are ambiguous for LEN chars</dd> 
<dt><b>-x</b>, <b>--hex</b></dt> 
<dd>only find numbers expressed as hexadecimal</dd> 
<dt><b>-d</b>, <b>--decimal</b></dt> 
<dd>only find numbers expressed as decimal</dd> 
<dt><b>-o</b>, <b>--octal</b></dt> 
<dd>only find numbers expressed as octal</dd>
<dd>By default, searches match numbers of any radix.</dd></dl>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-idutils@gnu.org</p> <h2>SEE ALSO</h2>
<p>The full documentation for the <b>id-utils</b> package is maintained as a Texinfo manual. If the <b>info</b> and <b>id-utils</b> packages are properly installed, the command</p>
<dl> 
 
<dd><b>info 'ID database'</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
