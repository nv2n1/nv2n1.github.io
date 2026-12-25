---

title: "apply(3)"
name: "apply"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apply/"
description: "apply – Apply an anonymous function"
---

<pre></pre> <h2>NAME</h2>
<p>apply - Apply an anonymous function</p> <h2>SYNOPSIS</h2>
<p>apply func ?arg1 arg2 ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The command <b>apply</b> applies the function <i>func</i> to the arguments <i>arg1 arg2 ...</i> and returns the result.</p>
<p>The function <i>func</i> is a two element list <i>{args body}</i> or a three element list <i>{args body namespace}</i> (as if the <b>list</b> command had been used). The first element <i>args</i> specifies the formal arguments to <i>func</i>. The specification of the formal arguments <i>args</i> is shared with the <b>proc</b> command, and is described in detail in the corresponding manual page.</p>
<p>The contents of <i>body</i> are executed by the Tcl interpreter after the local variables corresponding to the formal arguments are given the values of the actual parameters <i>arg1 arg2 ...</i>. When <i>body</i> is being executed, variable names normally refer to local variables, which are created automatically when referenced and deleted when <b>apply</b> returns. One local variable is automatically created for each of the function's arguments. Global variables can only be accessed by invoking the <b>global</b> command or the <b>upvar</b> command. Namespace variables can only be accessed by invoking the <b>variable</b> command or the <b>upvar</b> command.</p>
<p>The invocation of <b>apply</b> adds a call frame to Tcl's evaluation stack (the stack of frames accessed via <b>uplevel</b>). The execution of <i>body</i> proceeds in this call frame, in the namespace given by <i>namespace</i> or in the global namespace if none was specified. If given, <i>namespace</i> is interpreted relative to the global namespace even if its name does not start with “::”.</p>
<p>The semantics of <b>apply</b> can also be described by:</p>
 <pre>proc apply {fun args} {
    set len [llength $fun]
    if {($len &lt; 2) || ($len &gt; 3)} {
         error &quot;can't interpret \&quot;$fun\&quot; as anonymous function&quot;
    }
    lassign $fun argList body ns
    set name ::$ns::[getGloballyUniqueName]
    set body0 {
         rename [lindex [info level 0] 0] {}
    }
    proc $name $argList ${body0}$body
    set code [catch {uplevel 1 $name $args} res opt]
    return -options $opt $res
}</pre> <h2>EXAMPLES</h2>
<p>This shows how to make a simple general command that applies a transformation to each element of a list.</p>
 <pre>proc map {lambda list} {
    set result {}
    foreach item $list {
        lappend result [<b>apply</b> $lambda $item]
    }
    return $result
}
map {x {return [string length $x]:$x}} {a bb ccc dddd}
      <i>→ 1:a 2:bb 3:ccc 4:dddd</i>
map {x {expr {$x**2 + 3*$x - 2}}} {-4 -3 -2 -1 0 1 2 3 4}
      <i>→ 2 -2 -4 -4 -2 2 8 16 26</i></pre> <p>The <b>apply</b> command is also useful for defining callbacks for use in the <b>trace</b> command:</p>
 <pre>set vbl &quot;123abc&quot;
trace add variable vbl write {<b>apply</b> {{v1 v2 op} {
    upvar 1 $v1 v
    puts &quot;updated variable to \&quot;$v\&quot;&quot;
}}}
set vbl 123
set vbl abc</pre> <h2>SEE ALSO</h2>
<p>proc(3tcl), uplevel(3tcl)</p> <h2>KEYWORDS</h2>
<p>anonymous function, argument, lambda, procedure</p>
