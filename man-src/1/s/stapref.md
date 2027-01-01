---

title: "stapref(1)"
name: "stapref"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stapref/"
description: "stapref – systemtap language reference"
---

<p>stapref – systemtap language reference</p>

 <h2>SYNOPSIS</h2>
<pre><code>stapref</code></pre><h2>DESCRIPTION</h2>
<p>The reference for the systemtap scripting language.</p>
 <h2>LANGUAGE</h2>
<p>Keywords <br/>
</p> <pre>• <b>break</b>
• <b>continue</b>
• <b>delete</b>
• <b>else</b>
• <b>exit</b>
• <b>foreach</b>
• <b>for</b>
• <b>function</b>
• <b>global</b>
• <b>private</b>
• <b>if</b>
• <b>in</b>
• <b>next</b>
• <b>probe</b>
• <b>return</b>
• <b>try/catch</b>
• <b>while</b></pre>
<p>Data Types and Operators <br/>
</p> <pre>Integers
• var1 = 5
• <b>global</b> var2 = 10
Strings
• var1 = &quot;string1&quot;
• <b>global</b> var2 = &quot;string2&quot;
Associative Arrays
• <b>global</b> array1[]
• <b>global</b> array2[SIZE]
• array[index] = 5
Context Variables
• <b>$</b>var
• <b>$</b>var<b>$</b>  <i>(pretty printed string form)</i>
Binary numeric operators
• <b>* / % + - &lt;&lt; &gt;&gt; &gt;&gt;&gt; &amp; ^ | &amp;&amp; ||</b>
Binary string operators
• <b>.</b> <i>(string concatenation)</i>
Numeric assignment operators
• <b>= += -= *= /= %= &gt;&gt;= &lt;&lt;= &amp;= ^= |= </b>
String assignment operators
• <b>= .= </b>
Unary numeric operators
• <b>+ - ! ~ ++ -- </b>
Numeric &amp; string comparison operators
• <b>&lt; &gt; &lt;= &gt;= == != </b>
Regular expression matching operators
• <b>=~ !~ </b>
Ternary operator
• cond <b>?</b> exp1 <b>:</b> exp2
Grouping operator
• <b>(</b> expression <b>)</b>
Array operators
• array<b>[</b>index<b>]</b> <i>(array read/write)</i>
• [index] <b>in</b> array
Aggregation operator
• var <b>&lt;&lt;&lt;</b> value</pre>
<p>Statements <br/>
</p> <pre>Jump Statements
• <b>continue</b>
• <b>break</b>
• <b>next</b>  <i>(early return from a probe)</i>
• <b>return</b> expression <i>(from a function)</i>
• <b>try</b> statement <b>catch</b> (message) statement</pre> <pre>Selection Statements
• <b>if</b> (expression) statement 
• <b>else</b> statement</pre> <pre>Iteration Statements
• <b>foreach</b> (variable <b>in</b> array) statement
• <b>foreach</b> ([var1,var2,...] <b>in</b> array) statement
• <b>for</b> (expression; expression; expression) statement
• <b>while</b> (expression) statement</pre> <pre>Declaration Statements
• <b>function</b> name (variable : type, ...) { statement }
• <b>function</b> name : type (variable : type, ...) { statement }
• <b>function</b> name : type (variable : type, ...) %{ c_statement %}
• <b>probe</b> probepoint { statement }
• <b>probe</b> label = probepoint { statement }</pre>
<p>Lexical Structure <br/>
</p> <pre>Comments
• <b>#</b> ... comment
• <b>//</b> ... comment
• <b>/*</b> ... comment ... <b>*/</b></pre> <pre>Preprocessor
• <b>%(</b> expression <b>%?</b> true_tokens <b>%:</b> false_tokens <b>%)</b>
• <b>@define</b> label (variable, ...) %{ statement %}</pre>
<p>Builtin Functions <br/>
</p> <pre>Aggregation Builtin Functions
• <b>@avg</b> (variable)
• <b>@count</b> (variable)
• <b>@hist_linear</b> (variable, N, N, N)
• <b>@hist_log</b> (variable)
• <b>@max</b> (variable)
• <b>@min</b> (variable)
• <b>@sum</b> (variable)</pre> <pre>Output Builtin Functions
• <b>print</b> (variable)
• <b>printf</b> (format:string, variable, ...) 
  where format is of the form: %[flags][width][.precision][length]specifier
• <b>printd</b> (delimiter:string, variable, ...)
• <b>printdln</b> (delimiter:string, variable, ...)
• <b>println</b> ()
• <b>sprint</b>:string (variable)
• <b>sprintf</b>:string (format:string, variable, ...)</pre> <pre>Variable Access Builtin Functions
• <b>@var</b> (&quot;varname[@src/FILE.c]&quot;[, &quot;module&quot;]) <i>(static or global)</i>
• <b>@cast</b> (variable, &quot;type_name&quot;[, &quot;module&quot;])
• <b>@defined</b> (variable)
• <b>@probewrite</b> (variable)</pre>
<p>Probepoints <br/>
</p> <pre>Some of the more commonly used probepoints
• kernel.function(PATTERN) kernel.function(PATTERN).call
• kernel.function(PATTERN).return
• kernel.FUNCTION (PATTERN).return.maxactive(VALUE)
• kernel.FUNCTION (PATTERN).inline
• kernel.FUNCTION (PATTERN).label(LPATTERN)
• module(MPATTERN).FUNCTION (PATTERN)
• module(MPATTERN).FUNCTION (PATTERN).call
• module(MPATTERN).FUNCTION (PATTERN).return.maxactive(VALUE)
• module(MPATTERN).FUNCTION (PATTERN).inline
• kernel.statement(PATTERN)
• kernel.statement(ADDRESS).absolute
• module(MPATTERN).statement(PATTERN)
• kprobe.FUNCTION (FUNCTION)
• kprobe.FUNCTION (FUNCTION).return
• kprobe.module(NAME).FUNCTION (FUNCTION)
• kprobe.module(NAME).FUNCTION (FUNCTION).return
• kprobe.statement(ADDRESS).absolute
• process.begin process(&quot;PATH&quot;).begin
• process(PID).begin process.thread.begin
• process(&quot;PATH&quot;).thread.begin
• process(PID).thread.begin
• process.end
• process(&quot;PATH&quot;).end
• process(PID).end
• process.thread.end
• process(&quot;PATH&quot;).thread.end
• process(PID).thread.end
• process(&quot;PATH&quot;).syscall
• process(PID).syscall
• process.syscall.return
• process(&quot;PATH&quot;).syscall.return
• process(PID).syscall.return
• process(&quot;PATH&quot;).FUNCTION (&quot;NAME&quot;)
• process(&quot;PATH&quot;).statement(&quot;*@FILE.c:123&quot;)
• process(&quot;PATH&quot;).FUNCTION (&quot;*&quot;).return
• process(&quot;PATH&quot;).FUNCTION (&quot;myfun&quot;).label(&quot;foo&quot;)
• process(&quot;PATH&quot;).mark(&quot;LABEL&quot;)
• java(&quot;PNAME&quot;).class(&quot;CLASSNAME&quot;).method(&quot;PATTERN&quot;)
• java(&quot;PNAME&quot;).class(&quot;CLASSNAME&quot;).method(&quot;PATTERN&quot;).return
• java(PID).class(&quot;CLASSNAME&quot;).method(&quot;PATTERN&quot;)
• java(PID).class(&quot;CLASSNAME&quot;).method(&quot;PATTERN&quot;).return
• python2.module(&quot;MODULENAME&quot;).function(&quot;PATTERN&quot;)
• python2.module(&quot;MODULENAME&quot;).function(&quot;PATTERN&quot;).return
• python3.module(&quot;MODULENAME&quot;).function(&quot;PATTERN&quot;)
• python3.module(&quot;MODULENAME&quot;).function(&quot;PATTERN&quot;).return</pre>
<p>Tapset Functions <br/>
</p> <pre>Some of the more commonly used tapset functions
• addr:long ()
• backtrace:string ()
• caller:string ()
• caller_addr:long ()
• cmdline_arg:string (N:long)
• cmdline_args:string (N:long,m:long,delim:string)
• cmdline_str:string ()
• env_var:string (name:string)
• execname:string ()
• int_arg:long (N:long)
• isinstr:long(s1:string,s2:string)
• long_arg:long (N:long)
• modname:string ()
• module_name:string ()
• pid:long ()
• pn:string ()
• pointer_arg:string (N:long)
• pp:string ()
• print_backtrace ()
• probefunc:string ()
• register:long(name:string)
• str_replace:string(prnt_str:string,srch_str:string,rplc_str:string)
• stringat:long(str:string,pos:long)
• strlen:long(str:string)
• strtol:long(str:string,base:long)
• substr:string(str:string,start:long,length:long)
• user_long:long(addr:long)
• user_string:string(addr:long)</pre>
 <h2>SEE ALSO</h2>
<pre><i>stap</i>(1)
</pre> <h2>BUGS</h2>
<p>Use the Bugzilla link of the project web page or our mailing list. <b>http://sourceware.org/systemtap/</b>,<b>&lt;systemtap@sourceware.org&gt;</b>.</p>
