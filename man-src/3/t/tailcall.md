---
title: "tailcall(3)"
name: "tailcall"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tailcall/"
description: "tailcall – Replace the current procedure with another command"
---

<p>tailcall – Replace the current procedure with another command</p> <h2>SYNOPSIS</h2>
<p>tailcall command ?arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tailcall</b> command replaces the currently executing procedure, lambda application, or method with another command. The <i>command</i>, which will have <i>arg ...</i> passed as arguments if they are supplied, will be looked up in the current namespace context, not in the caller's. Apart from that difference in resolution, it is equivalent to:</p>
 <pre>return [uplevel 1 [list <i>command</i> ?<i>arg ...</i>?]]</pre> <p>This command may not be invoked from within an <b>uplevel</b> into a procedure or inside a <b>catch</b> inside a procedure or lambda.</p> <h2>EXAMPLE</h2>
<p>Compute the factorial of a number.</p>
 <pre>proc factorial {n {accum 1}} {
    if {$n &lt; 2} {
        return $accum
    }
    <b>tailcall</b> factorial [expr {$n - 1}] [expr {$accum * $n}]
}</pre> <p>Print the elements of a list with alternating lines having different indentations.</p>
 <pre>proc printList {theList} {
    if {[llength $theList]} {
        puts &quot;&gt; [lindex $theList 0]&quot;
        <b>tailcall</b> printList2 [lrange $theList 1 end]
    }
}
proc printList2 {theList} {
    if {[llength $theList]} {
        puts &quot;&lt; [lindex $theList 0]&quot;
        <b>tailcall</b> printList [lrange $theList 1 end]
    }
}</pre> <h2>SEE ALSO</h2>
<p>apply(3tcl), proc(3tcl), uplevel(3tcl)</p> <h2>KEYWORDS</h2>
<p>call, recursion, tail recursion</p>
