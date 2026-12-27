---
title: "break(3)"
name: "break"
section: "3"
letter: "b"
url: "/docs/linux/man/3-break/"
description: "break – Abort looping command"
---

<p>break – Abort looping command</p> <h2>SYNOPSIS</h2>
<p>break</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command is typically invoked inside the body of a looping command such as <b>for</b> or <b>foreach</b> or <b>while</b>. It returns a 3 (<b>TCL_BREAK</b>) result code, which causes a break exception to occur. The exception causes the current script to be aborted out to the innermost containing loop command, which then aborts its execution and returns normally. Break exceptions are also handled in a few other situations, such as the <b>catch</b> command, Tk event bindings, and the outermost scripts of procedure bodies.</p> <h2>EXAMPLE</h2>
<p>Print a line for each of the integers from 0 to 5:</p>
 <pre>for {set x 0} {$x&lt;10} {incr x} {
    if {$x &gt; 5} {
        <b>break</b>
    }
    puts &quot;x is $x&quot;
}</pre> <h2>SEE ALSO</h2>
<p>catch(3tcl), continue(3tcl), for(3tcl), foreach(3tcl), return(3tcl), while(3tcl)</p> <h2>KEYWORDS</h2>
<p>abort, break, loop</p>
