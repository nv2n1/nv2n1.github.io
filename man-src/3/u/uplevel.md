---
title: "uplevel(3)"
name: "uplevel"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uplevel/"
description: "uplevel – Execute a script in a different stack frame"
---

<p>uplevel – Execute a script in a different stack frame</p> <h2>SYNOPSIS</h2>
<p>uplevel ?level? arg ?arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>All of the <i>arg</i> arguments are concatenated as if they had been passed to <b>concat</b>; the result is then evaluated in the variable context indicated by <i>level</i>. <b>Uplevel</b> returns the result of that evaluation.</p>
<p>If <i>level</i> is an integer then it gives a distance (up the procedure calling stack) to move before executing the command. If <i>level</i> consists of <b>#</b> followed by a number then the number gives an absolute level number. If <i>level</i> is omitted then it defaults to <b>1</b>. <i>Level</i> cannot be defaulted if the first <i>command</i> argument starts with a digit or <b>#</b>.</p>
<p>For example, suppose that procedure <b>a</b> was invoked from top-level, and that it called <b>b</b>, and that <b>b</b> called <b>c</b>. Suppose that <b>c</b> invokes the <b>uplevel</b> command. If <i>level</i> is <b>1</b> or <b>#2</b> or omitted, then the command will be executed in the variable context of <b>b</b>. If <i>level</i> is <b>2</b> or <b>#1</b> then the command will be executed in the variable context of <b>a</b>. If <i>level</i> is <b>3</b> or <b>#0</b> then the command will be executed at top-level (only global variables will be visible).</p>
<p>The <b>uplevel</b> command causes the invoking procedure to disappear from the procedure calling stack while the command is being executed. In the above example, suppose <b>c</b> invokes the command</p>
 <pre><b>uplevel</b> 1 {set x 43; d}</pre> <p>where <b>d</b> is another Tcl procedure. The <b>set</b> command will modify the variable <b>x</b> in <b>b</b>'s context, and <b>d</b> will execute at level 3, as if called from <b>b</b>. If it in turn executes the command</p>
 <pre><b>uplevel</b> {set x 42}</pre> <p>then the <b>set</b> command will modify the same variable <b>x</b> in <b>b</b>'s context: the procedure <b>c</b> does not appear to be on the call stack when <b>d</b> is executing. The <b>info level</b> command may be used to obtain the level of the current procedure.</p>
<p><b>Uplevel</b> makes it possible to implement new control constructs as Tcl procedures (for example, <b>uplevel</b> could be used to implement the <b>while</b> construct as a Tcl procedure).</p>
<p>The <b>namespace eval</b> and <b>apply</b> commands offer other ways (besides procedure calls) that the Tcl naming context can change. They add a call frame to the stack to represent the namespace context. This means each <b>namespace eval</b> command counts as another call level for <b>uplevel</b> and <b>upvar</b> commands. For example, <b>info level 1</b> will return a list describing a command that is either the outermost procedure call or the outermost <b>namespace eval</b> command. Also, <b>uplevel #0</b> evaluates a script at top-level in the outermost namespace (the global namespace).</p> <h2>EXAMPLE</h2>
<p>As stated above, the <b>uplevel</b> command is useful for creating new control constructs. This example shows how (without error handling) it can be used to create a <b>do</b> command that is the counterpart of <b>while</b> except for always performing the test after running the loop body:</p>
 <pre>proc do {body while condition} {
    if {$while ne &quot;while&quot;} {
        error &quot;required word missing&quot;
    }
    set conditionCmd [list expr $condition]
    while {1} {
        <b>uplevel</b> 1 $body
        if {![<b>uplevel</b> 1 $conditionCmd]} {
            break
        }
    }
}</pre> <h2>SEE ALSO</h2>
<p>apply(3tcl), namespace(3tcl), upvar(3tcl)</p> <h2>KEYWORDS</h2>
<p>context, level, namespace, stack frame, variable</p>
