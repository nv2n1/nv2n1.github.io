---

title: "expr(1)"
name: "expr"
section: "1"
letter: "e"
url: "/docs/linux/man/1-expr/"
description: "expr – evaluate expressions"
---

<p>expr – evaluate expressions</p> <h2>SYNOPSIS</h2>
<pre><code>expr EXPRESSION
  
  expr OPTION</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Print the value of EXPRESSION to standard output. A blank line below separates increasing precedence groups. EXPRESSION may be:</p>
<dl> 
<dt>ARG1 | ARG2</dt> 
<dd>ARG1 if it is neither null nor 0, otherwise ARG2</dd> 
<dt>ARG1 &amp; ARG2</dt> 
<dd>ARG1 if neither argument is null or 0, otherwise 0</dd> 
<dt>ARG1 &lt; ARG2</dt> 
<dd>ARG1 is less than ARG2</dd> 
<dt>ARG1 &lt;= ARG2</dt> 
<dd>ARG1 is less than or equal to ARG2</dd> 
<dt>ARG1 = ARG2</dt> 
<dd>ARG1 is equal to ARG2</dd> 
<dt>ARG1 != ARG2</dt> 
<dd>ARG1 is unequal to ARG2</dd> 
<dt>ARG1 &gt;= ARG2</dt> 
<dd>ARG1 is greater than or equal to ARG2</dd> 
<dt>ARG1 &gt; ARG2</dt> 
<dd>ARG1 is greater than ARG2</dd> 
<dt>ARG1 + ARG2</dt> 
<dd>arithmetic sum of ARG1 and ARG2</dd> 
<dt>ARG1 - ARG2</dt> 
<dd>arithmetic difference of ARG1 and ARG2</dd> 
<dt>ARG1 * ARG2</dt> 
<dd>arithmetic product of ARG1 and ARG2</dd> 
<dt>ARG1 / ARG2</dt> 
<dd>arithmetic quotient of ARG1 divided by ARG2</dd> 
<dt>ARG1 % ARG2</dt> 
<dd>arithmetic remainder of ARG1 divided by ARG2</dd> 
<dt>STRING : REGEXP</dt> 
<dd>anchored pattern match of REGEXP in STRING</dd> 
<dt>match STRING REGEXP</dt> 
<dd>same as STRING : REGEXP</dd> 
<dt>substr STRING POS LENGTH</dt> 
<dd>substring of STRING, POS counted from 1</dd> 
<dt>index STRING CHARS</dt> 
<dd>index in STRING where any CHARS is found, or 0</dd> 
<dt>length STRING</dt> 
<dd>length of STRING</dd> 
<dt>+ TOKEN</dt> 
<dd>interpret TOKEN as a string, even if it is a keyword like 'match' or an operator like '/'</dd> 
<dt>( EXPRESSION )</dt> 
<dd>value of EXPRESSION</dd>
</dl>
<p>Beware that many operators need to be escaped or quoted for shells. Comparisons are arithmetic if both ARGs are numbers, else lexicographical. Pattern matches return the string matched between \( and \) or null; if \( and \) are not used, they return the number of characters matched or 0.</p>
<p>Exit status is 0 if EXPRESSION is neither null nor 0, 1 if EXPRESSION is null or 0, 2 if EXPRESSION is syntactically invalid, and 3 if an error occurred.</p> <h2>AUTHOR</h2>
<p>Written by Mike Parker, James Youngman, and Paul Eggert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/expr&gt; <br/> or available locally via: info '(coreutils) expr invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
