---
title: "for(3)"
name: "for"
section: "3"
letter: "f"
url: "/docs/linux/man/3-for/"
description: "for – 'For' loop"
---

<p>for – 'For' loop</p> <h2>SYNOPSIS</h2>
<p>for start test next body</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>For</b> is a looping command, similar in structure to the C <b>for</b> statement. The <i>start</i>, <i>next</i>, and <i>body</i> arguments must be Tcl command strings, and <i>test</i> is an expression string. The <b>for</b> command first invokes the Tcl interpreter to execute <i>start</i>. Then it repeatedly evaluates <i>test</i> as an expression; if the result is non-zero it invokes the Tcl interpreter on <i>body</i>, then invokes the Tcl interpreter on <i>next</i>, then repeats the loop. The command terminates when <i>test</i> evaluates to 0. If a <b>continue</b> command is invoked within <i>body</i> then any remaining commands in the current execution of <i>body</i> are skipped; processing continues by invoking the Tcl interpreter on <i>next</i>, then evaluating <i>test</i>, and so on. If a <b>break</b> command is invoked within <i>body</i> or <i>next</i>, then the <b>for</b> command will return immediately. The operation of <b>break</b> and <b>continue</b> are similar to the corresponding statements in C. <b>For</b> returns an empty string.</p>
<p>Note: <i>test</i> should almost always be enclosed in braces. If not, variable substitutions will be made before the <b>for</b> command starts executing, which means that variable changes made by the loop body will not be considered in the expression. This is likely to result in an infinite loop. If <i>test</i> is enclosed in braces, variable substitutions are delayed until the expression is evaluated (before each loop iteration), so changes in the variables will be visible. See below for an example:</p> <h2>EXAMPLES</h2>
<p>Print a line for each of the integers from 0 to 9:</p>
 <pre><b>for</b> {set x 0} {$x&lt;10} {incr x} {
    puts &quot;x is $x&quot;
}</pre> <p>Either loop infinitely or not at all because the expression being evaluated is actually the constant, or even generate an error! The actual behaviour will depend on whether the variable <i>x</i> exists before the <b>for</b> command is run and whether its value is a value that is less than or greater than/equal to ten, and this is because the expression will be substituted before the <b>for</b> command is executed.</p>
 <pre><b>for</b> {set x 0} $x&lt;10 {incr x} {
    puts &quot;x is $x&quot;
}</pre> <p>Print out the powers of two from 1 to 1024:</p>
 <pre><b>for</b> {set x 1} {$x&lt;=1024} {set x [expr {$x * 2}]} {
    puts &quot;x is $x&quot;
}</pre> <h2>SEE ALSO</h2>
<p>break(3tcl), continue(3tcl), foreach(3tcl), while(3tcl)</p> <h2>KEYWORDS</h2>
<p>boolean, for, iteration, loop</p>
