---
title: "rushwho(1)"
name: "rushwho"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rushwho/"
description: "rushwho – show who is logged on by rush(1)"
---

<p>rushwho – show who is logged on by rush(1)</p> <h2>SYNOPSIS</h2>
<pre><code>rushwho [-Hh] [-F STRING] [-f DIR] [--file=DIR] [--format=STRING] [--help] [--no-header] [--usage] [--version]</code></pre><h2>NOTE</h2>
<p>This manpage is a short description of <b>rushwho</b>. For a detailed discussion, including examples and usage recommendations, refer to the manual <b>GNU Rush -- a restricted user shell</b>, available in texinfo format. If the <b>info</b> reader and the rush documentation are properly installed on your system, the command</p>

<p><b>info rushwho</b></p>
<p>should give you access to the complete manual.</p>
<p>You can also view the manual using the info mode in <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1), or find it in various formats online at</p>

<p><b>http://www.gnu.org.ua/software/rush/manual</b></p>
<p>If any discrepancies occur between this manpage and the <b>Manual</b>, the later shall be considered the authoritative source.</p> <h2>DESCRIPTION</h2>
<p>Displays a list of users who are currently logged in by <b>rush</b>(1). The utility operates on the default accounting database, which is maintained if <b>rush</b>(1) runs in accounting mode.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b>, <b>--format=</b><i>STRING</i></dt> 
<dd>Use <i>STRING</i> instead of the default format. See the section <b>FORMAT</b>, for a detailed discussion of the format syntax. If the <i>STRING</i> begins with a <b>@</b>, then this character is removed from it, and the resulting string is regarded as a name of the file to read. The file is read literally, except that lines beginning with a semicolon are ignored.</dd> 
<dt><b>-f</b>, <b>--file=</b><i>DIR</i></dt> 
<dd>Look for database files in <i>DIR</i>.</dd> 
<dt><b>-n</b>, <b>--count=</b><i>NUMBER</i></dt> 
<dd>Show at most <i>NUMBER</i> records.</dd>
</dl>
<p>Other options</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Give this help list.</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>RUSHWHO_FORMAT</b></dt> 
<dd>When set, supplies a format string to use instead of the built-in format. If the value begins with a <b>@</b> sign, rest of characters is treated as the name of file to read the format from, similarly to the <b>--format</b> option, which see. <p>The precedence rule for format selection is:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The <b>--format</b> option.</dd> 
<dt>2.</dt> 
<dd>The <b>RUSHWHO_FORMAT</b> environment variable.</dd> 
<dt>3.</dt> 
<dd>Built-in format.</dd>
</dl> <h2>FORMAT</h2>
<p>The format string supplied with the <b>-F</b> (<b>--format</b>) option controls the output of every record from the GNU Rush accounting database. It consists of the following classes of objects:</p>
<dl> 
<dt><i>Ordinary characters</i></dt> 
<dd>These are copied to the output verbatim.</dd> 
<dt><i>Escapes</i></dt> 
<dd>An escape is a backslash, followed by a single character. It is interpreted according to the following table:  <pre>	Sequence	Replaced with
	\a	Audible bell character (ASCII 7)
	\b	Backspace character (ASCII 8)
	\e	Escape character (ASCII 27)
	\f	Form-feed character (ASCII 12)
	\n	Newline character (ASCII 10)
	\r	Carriage return character (ASCII 13)
	\t	Horizontal tabulation character (ASCII 9)
	\v	Vertical tabulation character (ASCII 11)
	\\	A single backslash
	\&quot;	A double-quote.</pre> <p>Any escape not listed in the table above results in its second character being output.</p> </dd> 
<dt><i>Quoted strings</i></dt> 
<dd>Strings are delimited by single or double quotes. Within a string escape sequences are interpreted as described above.</dd> 
<dt><i>Format specifications</i></dt> 
<dd>Format specification can be regarded as a kind of function, which outputs a particular piece of information from the database record. Syntactically, format specification starts with an opening brace and ends with a closing brace. The first word after the brace is the name of the specification. The rest of words are <i>positional arguments</i> followed by <i>keyword arguments</i>. Both are optional. A keyword argument begins with a colon.</dd>
</dl>
<p>The available format specifications are:</p>
<dl> 
<dt><b>(newline</b> [<i>COUNT</i>]<b>)</b></dt> 
<dd>Causes the newline character to be output. If the optional <i>count</i> is supplied, that many newlines will be printed</dd> 
<dt><b>(tab</b> [<i>COUNT</i>]<b>)</b></dt> 
<dd>Advance to the next tab stop in the output stream. If optional <i>COUNT</i> is present, then skip that many tab stops. Each tab stop is eight characters long.</dd>
</dl>
<p>The following specifications output particular fields of a database record. They all take two positional arguments: <i>WIDTH</i> and <i>TITLE</i>.</p>
<p>The first argument, <i>WIDTH</i> sets the maximum output length for this specification. If the number of characters actually output is less than the width, they will be padded with whitespace either to the left or to the right, depending on the presence of the <b>:right</b> keyword argument. If the number of characters is greater than <i>WIDTH</i>, they will be truncated to fit. If <i>WIDTH</i> is not given, the exact data are output as is.</p>
<p>The second argument, <i>TITLE</i>, gives the title of this column for the heading line. By default no title is output.</p>
<p>Every field specification accepts at least two keyword arguments. The keyword <b>:right</b> may be used to request alignment to the right for the data. This keyword is ignored if <i>WIDTH</i> is not given.</p>
<p>The keyword <b>:empty</b> followed by a string causes the program to output that string if the resulting value for this specification would otherwise be empty.</p>
<dl> 
<dt><b>(user </b><i>WIDTH</i> <i>TITLE</i> [<b>:empty</b> <i>REPL</i>][<b>:right</b>]<b>)</b></dt> 
<dd>Print the user login name.</dd> 
<dt><b>(time </b><i>WIDTH</i> <i>TITLE</i> [<b>:empty</b> <i>REPL</i>][<b>:right</b>][<b>:format</b><i> </i><i>DATE-FORMAT</i>]<b>)</b></dt> 
<dd>Date and time when the session started. The word <b>start-time</b> can be used instead of <b>time</b>. <p>The <b>:format</b> keyword introduces the <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) format string to be used when converting the date for printing. The default value is <b>&quot;%a %H:%M&quot;</b>.</p> </dd> 
<dt><b>(duration </b><i>WIDTH</i> <i>TITLE</i> [<b>:empty</b> <i>REPL</i>][<b>:right</b>]<b>)</b></dt> 
<dd>Total time of the session duration.</dd> 
<dt><b>(rule </b><i>WIDTH</i> <i>TITLE</i> [<b>:right</b>]<b>)</b></dt> 
<dd>The tag of the rule that was used to serve the user.</dd> 
<dt><b>(command </b><i>WIDTH</i> <i>TITLE</i> [<b>:empty</b> <i>REPL</i>][<b>:right</b>]<b>)</b></dt> 
<dd>Command line being executed.</dd> 
<dt><b>(pid </b><i>WIDTH</i> <i>TITLE</i> [<b>:right</b>]<b>)</b></dt> 
<dd>PID of the process.</dd>
</dl>
<p>For example, the following is the default format for <b>rushwho</b>. It is written in a form, suitable for use in a file supplied with the <b>--format=@<i>FILE</i></b> option:</p>

<pre>(user 10 Login)&quot; &quot;
(rule 8 Rule)&quot; &quot; 
(start-time 0 Start)&quot; &quot; 
(duration 9 Time)&quot; &quot;
(pid 10 PID)&quot; &quot;
(command 28 Command)
</pre> <h2>SEE ALSO</h2>
<p><b>rush</b>(1), <b>rushwho</b>(1).</p> <h2>AUTHORS</h2>
<p>Sergey Poznyakoff</p> <h2>BUG REPORTS</h2>
<p>Report bugs to &lt;bug-rush@gnu.org.ua&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 Sergey Poznyakoff <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
