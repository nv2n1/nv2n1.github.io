---

title: "ginsh(1)"
name: "ginsh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ginsh/"
description: "ginsh – GiNaC Interactive Shell"
---

<p>ginsh – GiNaC Interactive Shell</p> <h2>SYNPOSIS</h2>
<p><b>ginsh</b> [<i>file...</i>]</p> <h2>DESCRIPTION</h2>
<p><b>ginsh</b> is an interactive frontend for the GiNaC symbolic computation framework. It is intended as a tool for testing and experimenting with GiNaC's features, not as a replacement for traditional interactive computer algebra systems. Although it can do many things these traditional systems can do, ginsh provides no programming constructs like loops or conditional expressions. If you need this functionality you are advised to write your program in C++, using the &quot;native&quot; GiNaC class framework.</p> <h2>USAGE</h2> <h3>INPUT FORMAT</h3>
<p>After startup, ginsh displays a prompt (&quot;&gt; &quot;) signifying that it is ready to accept your input. Acceptable input are numeric or symbolic expressions consisting of numbers (e.g. <b>42</b>, <b>2/3</b> or <b>0.17</b>), symbols (e.g. <b>x</b> or <b>result</b>), mathematical operators like <b>+</b> and <b>*</b>, and functions (e.g. <b>sin</b> or <b>normal</b>). Every input expression must be terminated with either a semicolon (<b>;</b>) or a colon (<b>:</b>). If terminated with a semicolon, ginsh will evaluate the expression and print the result to stdout. If terminated with a colon, ginsh will only evaluate the expression but not print the result. It is possible to enter multiple expressions on one line. Whitespace (spaces, tabs, newlines) can be applied freely between tokens. To quit ginsh, enter <b>quit</b> or <b>exit</b>, or type an EOF (Ctrl-D) at the prompt.</p> <h3>COMMENTS</h3>
<p>Anything following a double slash (<b>//</b>) up to the end of the line, and all lines starting with a hash mark (<b>#</b>) are treated as a comment and ignored.</p> <h3>NUMBERS</h3>
<p>ginsh accepts numbers in the usual decimal notations. This includes arbitrary precision integers and rationals as well as floating point numbers in standard or scientific notation (e.g. <b>1.2E6</b>). The general rule is that if a number contains a decimal point (<b>.</b>), it is an (inexact) floating point number; otherwise it is an (exact) integer or rational. Integers can be specified in binary, octal, hexadecimal or arbitrary (2-36) base by prefixing them with <b>#b</b>, <b>#o</b>, <b>#x</b>, or <b>#</b><i>n</i><b>R</b> , respectively.</p> <h3>SYMBOLS</h3>
<p>Symbols are made up of a string of alphanumeric characters and the underscore (<b>_</b>), with the first character being non-numeric. E.g. <b>a</b> and <b>mu_1</b> are acceptable symbol names, while <b>2pi</b> is not. It is possible to use symbols with the same names as functions (e.g. <b>sin</b>); ginsh is able to distinguish between the two.</p>
<p>Symbols can be assigned values by entering</p>
<p><i>symbol</i><b> = </b><i>expression</i><b>;</b></p>
<p>To unassign the value of an assigned symbol, type</p>
<p><b>unassign('</b><i>symbol</i><b>');</b></p>
<p>Assigned symbols are automatically evaluated (= replaced by their assigned value) when they are used. To refer to the unevaluated symbol, put single quotes (<b>'</b>) around the name, as demonstrated for the &quot;unassign&quot; command above.</p>
<p>Symbols are considered to be in the complex domain by default, i.e. they are treated as if they stand in for complex numbers. This behavior can be changed by using the keywords <b>real_symbols</b> and <b>complex_symbols</b> and affects all newly created symbols.</p>
<p>The following symbols are pre-defined constants that cannot be assigned a value by the user:</p> <dl> 
<dt><b>Pi</b></dt> 
<dd>Archimedes' Constant</dd> 
<dt><b>Catalan</b></dt> 
<dd>Catalan's Constant</dd> 
<dt><b>Euler</b></dt> 
<dd>Euler-Mascheroni Constant</dd> 
<dt><b>I</b></dt> 
<dd>sqrt(-1)</dd> 
<dt><b>FAIL</b></dt> 
<dd>an object of the GiNaC &quot;fail&quot; class</dd>
</dl> <p>There is also the special</p>
<p><b>Digits</b></p><p>symbol that controls the numeric precision of calculations with inexact numbers. Assigning an integer value to digits will change the precision to the given number of decimal places.</p><h3>WILDCARDS</h3>
<p>The has(), find(), match() and subs() functions accept wildcards as placeholders for expressions. These have the syntax</p>
<p><b>$</b><i>number</i></p><p>for example $0, $1 etc.</p><h3>LAST PRINTED EXPRESSIONS</h3>
<p>ginsh provides the three special symbols</p>
<p>%, %% and %%%</p><p>that refer to the last, second last, and third last printed expression, respectively. These are handy if you want to use the results of previous computations in a new expression.</p><h3>OPERATORS</h3>
<p>ginsh provides the following operators, listed in falling order of precedence:</p> <dl> 
<dt><b>!</b></dt> 
<dd>postfix factorial</dd> 
<dt><b>^</b></dt> 
<dd>powering</dd> 
<dt><b>+</b></dt> 
<dd>unary plus</dd> 
<dt><b>-</b></dt> 
<dd>unary minus</dd> 
<dt><b>*</b></dt> 
<dd>multiplication</dd> 
<dt><b>/</b></dt> 
<dd>division</dd> 
<dt><b>+</b></dt> 
<dd>addition</dd> 
<dt><b>-</b></dt> 
<dd>subtraction</dd> 
<dt><b>&lt;</b></dt> 
<dd>less than</dd> 
<dt><b>&gt;</b></dt> 
<dd>greater than</dd> 
<dt><b>&lt;=</b></dt> 
<dd>less or equal</dd> 
<dt><b>&gt;=</b></dt> 
<dd>greater or equal</dd> 
<dt><b>==</b></dt> 
<dd>equal</dd> 
<dt><b>!=</b></dt> 
<dd>not equal</dd> 
<dt><b>=</b></dt> 
<dd>symbol assignment  </dd>
</dl> <p>All binary operators are left-associative, with the exception of <b>^</b> and <b>=</b> which are right-associative. The result of the assignment operator (<b>=</b>) is its right-hand side, so it's possible to assign multiple symbols in one expression (e.g. <b>a = b = c = 2;</b>).</p> <h3>LISTS</h3>
<p>Lists are used by the <b>subs</b> and <b>lsolve</b> functions. A list consists of an opening curly brace (<b>{</b>), a (possibly empty) comma-separated sequence of expressions, and a closing curly brace (<b>}</b>).</p> <h3>MATRICES</h3>
<p>A matrix consists of an opening square bracket (<b>[</b>), a non-empty comma-separated sequence of matrix rows, and a closing square bracket (<b>]</b>). Each matrix row consists of an opening square bracket (<b>[</b>), a non-empty comma-separated sequence of expressions, and a closing square bracket (<b>]</b>). If the rows of a matrix are not of the same length, the width of the matrix becomes that of the longest row and shorter rows are filled up at the end with elements of value zero.</p> <h3>FUNCTIONS</h3>
<p>A function call in ginsh has the form</p>
<p><i>name</i><b>(</b><i>arguments</i><b>)</b></p><p>where <i>arguments</i> is a comma-separated sequence of expressions. ginsh provides a couple of built-in functions and also &quot;imports&quot; all symbolic functions defined by GiNaC and additional libraries. There is no way to define your own functions other than linking ginsh against a library that defines symbolic GiNaC functions.</p><p>ginsh provides Tab-completion on function names: if you type the first part of a function name, hitting Tab will complete the name if possible. If the part you typed is not unique, hitting Tab again will display a list of matching functions. Hitting Tab twice at the prompt will display the list of all available functions.</p>
<p>A list of the built-in functions follows. They nearly all work as the respective GiNaC methods of the same name, so I will not describe them in detail here. Please refer to the GiNaC documentation.</p>
 <p><b>charpoly(</b><i>matrix</i><b>, </b><i>symbol</i><b>)</b> - characteristic polynomial of a matrix <br/> <b>coeff(</b><i>expression</i><b>, </b><i>object</i><b>, </b><i>number</i><b>)</b> - extracts coefficient of object^number from a polynomial <br/> <b>collect(</b><i>expression</i><b>, </b><i>object-or-list</i><b>)</b> - collects coefficients of like powers (result in recursive form) <br/> <b>collect_distributed(</b><i>expression</i><b>, </b><i>list</i><b>)</b> - collects coefficients of like powers (result in distributed form) <br/> <b>collect_common_factors(</b><i>expression</i><b>)</b> - collects common factors from the terms of sums <br/> <b>conjugate(</b><i>expression</i><b>)</b> - complex conjugation <br/> <b>content(</b><i>expression</i><b>, </b><i>symbol</i><b>)</b> - content part of a polynomial <br/> <b>decomp_rational(</b><i>expression</i><b>, </b><i>symbol</i><b>)</b> - decompose rational function into polynomial and proper rational function <br/> <b>degree(</b><i>expression</i><b>, </b><i>object</i><b>)</b> - degree of a polynomial <br/> <b>denom(</b><i>expression</i><b>)</b> - denominator of a rational function <br/> <b>determinant(</b><i>matrix</i><b>)</b> - determinant of a matrix <br/> <b>diag(</b><i>expression...</i><b>)</b> - constructs diagonal matrix <br/> <b>diff(</b><i>expression</i><b>, </b><i>symbol [</i><b>, </b><i>number]</i><b>)</b> - partial differentiation <br/> <b>divide(</b><i>expression</i><b>, </b><i>expression</i><b>)</b> - exact polynomial division <br/> <b>evalf(</b><i>expression</i><b>)</b> - evaluates an expression to a floating point number <br/> <b>evalm(</b><i>expression</i><b>)</b> - evaluates sums, products and integer powers of matrices <br/> <b>expand(</b><i>expression</i><b>)</b> - expands an expression <br/> <b>factor(</b><i>expression</i><b>)</b> - factorizes an expression (univariate) <br/> <b>find(</b><i>expression</i><b>, </b><i>pattern</i><b>)</b> - returns a list of all occurrences of a pattern in an expression <br/> <b>fsolve(</b><i>expression</i><b>, </b><i>symbol</i><b>, </b><i>number</i><b>, </b><i>number</i><b>)</b> - numerically find root of a real-valued function within an interval <br/> <b>gcd(</b><i>expression</i><b>, </b><i>expression</i><b>)</b> - greatest common divisor <br/> <b>has(</b><i>expression</i><b>, </b><i>pattern</i><b>)</b> - returns &quot;1&quot; if the first expression contains the pattern as a subexpression, &quot;0&quot; otherwise <br/> <b>integer_content(</b><i>expression</i><b>)</b> - integer content of a polynomial <br/> <b>inverse(</b><i>matrix</i><b>)</b> - inverse of a matrix <br/> <b>is(</b><i>relation</i><b>)</b> - returns &quot;1&quot; if the relation is true, &quot;0&quot; otherwise (false or undecided) <br/> <b>lcm(</b><i>expression</i><b>, </b><i>expression</i><b>)</b> - least common multiple <br/> <b>lcoeff(</b><i>expression</i><b>, </b><i>object</i><b>)</b> - leading coefficient of a polynomial <br/> <b>ldegree(</b><i>expression</i><b>, </b><i>object</i><b>)</b> - low degree of a polynomial <br/> <b>lsolve(</b><i>equation-list</i><b>, </b><i>symbol-list</i><b>)</b> - solve system of linear equations <br/> <b>map(</b><i>expression</i><b>, </b><i>pattern</i><b>)</b> - apply function to each operand; the function to be applied is specified as a pattern with the &quot;$0&quot; wildcard standing for the operands <br/> <b>match(</b><i>expression</i><b>, </b><i>pattern</i><b>)</b> - check whether expression matches a pattern; returns a list of wildcard substitutions or &quot;FAIL&quot; if there is no match <br/> <b>nops(</b><i>expression</i><b>)</b> - number of operands in expression <br/> <b>normal(</b><i>expression</i><b>)</b> - rational function normalization <br/> <b>numer(</b><i>expression</i><b>)</b> - numerator of a rational function <br/> <b>numer_denom(</b><i>expression</i><b>)</b> - numerator and denumerator of a rational function as a list <br/> <b>op(</b><i>expression</i><b>, </b><i>number</i><b>)</b> - extract operand from expression <br/> <b>power(</b><i>expr1</i><b>, </b><i>expr2</i><b>)</b> - exponentiation (equivalent to writing expr1^expr2) <br/> <b>prem(</b><i>expression</i><b>, </b><i>expression</i><b>, </b><i>symbol</i><b>)</b> - pseudo-remainder of polynomials <br/> <b>primpart(</b><i>expression</i><b>, </b><i>symbol</i><b>)</b> - primitive part of a polynomial <br/> <b>quo(</b><i>expression</i><b>, </b><i>expression</i><b>, </b><i>symbol</i><b>)</b> - quotient of polynomials <br/> <b>rank(</b><i>matrix</i><b>)</b> - rank of a matrix <br/> <b>rem(</b><i>expression</i><b>, </b><i>expression</i><b>, </b><i>symbol</i><b>)</b> - remainder of polynomials <br/> <b>resultant(</b><i>expression</i><b>, </b><i>expression</i><b>, </b><i>symbol</i><b>)</b> - resultant of two polynomials with respect to symbol s <br/> <b>series(</b><i>expression</i><b>, </b><i>relation-or-symbol</i><b>, </b><i>order</i><b>)</b> - series expansion <br/> <b>series_to_poly(</b><i>series</i><b>)</b> - convert a series into a polynomial by dropping the Order() term <br/> <b>sprem(</b><i>expression</i><b>, </b><i>expression</i><b>, </b><i>symbol</i><b>)</b> - sparse pseudo-remainder of polynomials <br/> <b>sqrfree(</b><i>expression [</i><b>, </b><i>symbol-list]</i><b>)</b> - square-free factorization of a polynomial <br/> <b>sqrfree_parfrac(</b><i>expression</i><b>, </b><i>symbol</i><b>)</b> - square-free partial fraction decomposition of rational function <br/> <b>sqrt(</b><i>expression</i><b>)</b> - square root <br/> <b>subs(</b><i>expression</i><b>, </b><i>relation-or-list</i><b>)</b> <br/> <b>subs(</b><i>expression</i><b>, </b><i>look-for-list</i><b>, </b><i>replace-by-list</i><b>)</b> - substitute subexpressions (you may use wildcards) <br/> <b>tcoeff(</b><i>expression</i><b>, </b><i>object</i><b>)</b> - trailing coefficient of a polynomial <br/> <b>time(</b><i>expression</i><b>)</b> - returns the time in seconds needed to evaluate the given expression <br/> <b>trace(</b><i>matrix</i><b>)</b> - trace of a matrix <br/> <b>transpose(</b><i>matrix</i><b>)</b> - transpose of a matrix <br/> <b>unassign(</b><i>'symbol'</i><b>)</b> - unassign an assigned symbol (mind the quotes, please!) <br/> <b>unit(</b><i>expression</i><b>, </b><i>symbol</i><b>)</b> - unit part of a polynomial</p>
 <h3>SPECIAL COMMANDS</h3>
<p>To exit ginsh, enter</p>
<p><b>quit</b></p><p>or</p><p><b>exit</b></p>
<p>ginsh can display a (short) help for a given topic (mostly about functions and operators) by entering</p>
<p><b>?</b><i>topic</i></p><p>Typing</p><p><b>??</b></p><p>will display a list of available help topics.</p><p>The command</p>
<p><b>print(</b><i>expression</i><b>);</b></p><p>will print a dump of GiNaC's internal representation for the given <i>expression</i>. This is useful for debugging and for learning about GiNaC internals.</p><p>The command</p>
<p><b>print_latex(</b><i>expression</i><b>);</b></p><p>prints a LaTeX representation of the given <i>expression</i>.</p><p>The command</p>
<p><b>print_csrc(</b><i>expression</i><b>);</b></p><p>prints the given <i>expression</i> in a way that can be used in a C or C++ program.</p><p>The command</p>
<p><b>iprint(</b><i>expression</i><b>);</b></p><p>prints the given <i>expression</i> (which must evaluate to an integer) in decimal, octal, and hexadecimal representations.</p><p>Finally, the shell escape</p>
<p><b>!</b> [<i>command </i>[<i>arguments</i>]]</p><p>passes the given <i>command</i> and optionally <i>arguments</i> to the shell for execution. With this method, you can execute shell commands from within ginsh without having to quit.</p><h2>EXAMPLES</h2>
<pre>&gt; a = x^2-x-2;
-2-x+x^2
&gt; b = (x+1)^2;
(x+1)^2
&gt; s = a/b;
(x+1)^(-2)*(-2-x+x^2)
&gt; diff(s, x);
(2*x-1)*(x+1)^(-2)-2*(x+1)^(-3)*(-x+x^2-2)
&gt; normal(s);
(x-2)*(x+1)^(-1)
&gt; x = 3^50;
717897987691852588770249
&gt; s;
717897987691852588770247/717897987691852588770250
&gt; Digits = 40;
40
&gt; evalf(s);
0.999999999999999999999995821133292704384960990679
&gt; unassign('x');
x
&gt; s;
(x+1)^(-2)*(-x+x^2-2)
&gt; series(sin(x),x==0,6);
1*x+(-1/6)*x^3+1/120*x^5+Order(x^6)
&gt; lsolve({3*x+5*y == 7}, {x, y});
{x==-5/3*y+7/3,y==y}
&gt; lsolve({3*x+5*y == 7, -2*x+10*y == -5}, {x, y});
{x==19/8,y==-1/40}
&gt; M = [ [a, b], [c, d] ];
[[-x+x^2-2,(x+1)^2],[c,d]]
&gt; determinant(M);
-2*d-2*x*c-x^2*c-x*d+x^2*d-c
&gt; collect(%, x);
(-d-2*c)*x+(d-c)*x^2-2*d-c
&gt; solve quantum field theory;
parse error at quantum
&gt; quit</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>parse error at <i>foo</i></dt> 
<dd>You entered something which ginsh was unable to parse. Please check the syntax of your input and try again.</dd> 
<dt>argument <i>num</i> to <i>function</i> must be a <i>type</i></dt> 
<dd>The argument number <i>num</i> to the given <i>function</i> must be of a certain type (e.g. a symbol, or a list). The first argument has number 0, the second argument number 1, etc.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>The GiNaC maintainers &lt;https://www.ginac.de/&gt;.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>GiNaC Tutorial - An open framework for symbolic computation within the C++ programming language</p>
<p>CLN - A Class Library for Numbers, Bruno Haible</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2026 Johannes Gutenberg Universität Mainz, Germany</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p>
