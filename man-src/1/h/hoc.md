---
title: "hoc(1)"
name: "hoc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hoc/"
description: "hoc – interactive floating point language"
---

<p>hoc – interactive floating point language</p> <h2>SYNOPSIS</h2>
<pre><code>hoc [ file ... ] [ -e expression ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Hoc</i> interprets a simple language for floating point arithmetic, at about the level of BASIC, with C-like syntax and functions.</p>
<p>The named <i>files</i> are read and interpreted in order. If no <i>file</i> is given or if <i>file</i> is <i>hoc</i> interprets the standard input. The <b>-e</b> option allows input to <i>hoc</i> to be specified on the command line, to be treated as if it appeared in a file.</p>
<p><i>Hoc</i> input consists of <i>expressions</i> and <i>statements</i>. Expressions are evaluated and their results printed. Statements, typically assignments and function or procedure definitions, produce no output unless they explicitly call <i>print</i>.</p>
<p>Variable names have the usual syntax, including the name by itself contains the value of the last expression evaluated. The variables <b>E</b>, <b>PI</b>, <b>PHI</b>, <b>GAMMA</b> and <b>DEG</b> are predefined; the last is 59.25..., degrees per radian.</p>
<p>Expressions are formed with these C-like operators, listed by decreasing precedence.</p>
<dl> 
<dt><b>^</b></dt> 
<dd>exponentiation</dd> 
<dt><b>! - ++ --</b></dt> 
 
<dt><b>* / %</b></dt> 
 
<dt><b>+ -</b></dt> 
 
<dt><b>&gt; &gt;= &lt; &lt;= == !=</b></dt> 
 
<dt><b>&amp;&amp;</b></dt> 
 
<dt><b>||</b></dt> 
 
<dt><b>= += -= *= /= %=</b></dt> 

</dl>
<p>Built in functions are <b>abs</b>, <b>acos</b>, <b>asin</b>, <b>atan</b> (one argument), <b>cos</b>, <b>cosh</b>, <b>exp</b>, <b>int</b>, <b>log</b>, <b>log10</b>, <b>sin</b>, <b>sinh</b>, <b>sqrt</b>, <b>tan</b>, and <b>tanh</b>. The function <b>read(x)</b> reads a value into the variable <b>x</b> and returns 0 at EOF; the statement <b>print</b> prints a list of expressions that may include string constants such as &quot;hello\n&quot;.</p>
<p>Control flow statements are <b>if</b>-<b>else</b>, <b>while</b>, and <b>for</b>, with braces for grouping. Newline ends a statement. Backslash-newline is equivalent to a space.</p>
<p>Functions and procedures are introduced by the words <b>func</b> and <b>proc</b>; <b>return</b> is used to return with a value from a function.</p> <h2>EXAMPLES</h2>
<pre>func gcd(a, b) {
	temp = abs(a) % abs(b)
	if(temp == 0) return abs(b)
	return gcd(b, temp)
}
for(i=1; i&lt;12; i++) print gcd(i,12)
</pre> <h2>SOURCE</h2>
<p><b>/src/cmd/hoc</b></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-bc/">bc</a></i>(1), <i><a href="/docs/linux/man/1-dc/">dc</a></i>(1) <br/> B. W. Kernighan and R. Pike, <i>The Unix Programming Environment,</i> Prentice-Hall, 1984</p> <h2>BUGS</h2>
<p>Error recovery is imperfect within function and procedure definitions.</p>
