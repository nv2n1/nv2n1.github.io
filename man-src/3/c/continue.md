---
title: "continue(3)"
name: "continue"
section: "3"
letter: "c"
url: "/docs/linux/man/3-continue/"
description: "continue – Skip to the next iteration of a loop"
---

<p>continue – Skip to the next iteration of a loop</p> <h2>SYNOPSIS</h2>
<p>continue</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command is typically invoked inside the body of a looping command such as <b>for</b> or <b>foreach</b> or <b>while</b>. It returns a 4 (<b>TCL_CONTINUE</b>) result code, which causes a continue exception to occur. The exception causes the current script to be aborted out to the innermost containing loop command, which then continues with the next iteration of the loop. Catch exceptions are also handled in a few other situations, such as the <b>catch</b> command and the outermost scripts of procedure bodies.</p> <h2>EXAMPLE</h2>
<p>Print a line for each of the integers from 0 to 10 <i>except</i> 5:</p>
 <pre>for {set x 0} {$x&lt;10} {incr x} {
    if {$x == 5} {
        <b>continue</b>
    }
    puts &quot;x is $x&quot;
}</pre> <h2>SEE ALSO</h2>
<p>break(3tcl), for(3tcl), foreach(3tcl), return(3tcl), while(3tcl)</p> <h2>KEYWORDS</h2>
<p>continue, iteration, loop</p>
