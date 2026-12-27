---
title: "while(3)"
name: "while"
section: "3"
letter: "w"
url: "/docs/linux/man/3-while/"
description: "while – Execute script repeatedly as long as a condition is met"
---

<p>while – Execute script repeatedly as long as a condition is met</p> <h2>SYNOPSIS</h2>
<p>while test body</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>while</b> command evaluates <i>test</i> as an expression (in the same way that <b>expr</b> evaluates its argument). The value of the expression must a proper boolean value; if it is a true value then <i>body</i> is executed by passing it to the Tcl interpreter. Once <i>body</i> has been executed then <i>test</i> is evaluated again, and the process repeats until eventually <i>test</i> evaluates to a false boolean value. <b>Continue</b> commands may be executed inside <i>body</i> to terminate the current iteration of the loop, and <b>break</b> commands may be executed inside <i>body</i> to cause immediate termination of the <b>while</b> command. The <b>while</b> command always returns an empty string.</p>
<p>Note: <i>test</i> should almost always be enclosed in braces. If not, variable substitutions will be made before the <b>while</b> command starts executing, which means that variable changes made by the loop body will not be considered in the expression. This is likely to result in an infinite loop. If <i>test</i> is enclosed in braces, variable substitutions are delayed until the expression is evaluated (before each loop iteration), so changes in the variables will be visible. For an example, try the following script with and without the braces around <b>$x&lt;10</b>:</p>
 <pre>set x 0
<b>while</b> {$x&lt;10} {
    puts &quot;x is $x&quot;
    incr x
}</pre> <h2>EXAMPLE</h2>
<p>Read lines from a channel until we get to the end of the stream, and print them out with a line-number prepended:</p>
 <pre>set lineCount 0
<b>while</b> {[gets $chan line] &gt;= 0} {
    puts &quot;[incr lineCount]: $line&quot;
}</pre> <h2>SEE ALSO</h2>
<p>break(3tcl), continue(3tcl), for(3tcl), foreach(3tcl)</p> <h2>KEYWORDS</h2>
<p>boolean, loop, test, while</p>
