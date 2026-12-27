---
title: "upvar(3)"
name: "upvar"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upvar/"
description: "upvar – Create link to variable in a different stack frame"
---

<p>upvar – Create link to variable in a different stack frame</p> <h2>SYNOPSIS</h2>
<p>upvar ?level? otherVar myVar ?otherVar myVar ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command arranges for one or more local variables in the current procedure to refer to variables in an enclosing procedure call or to global variables. <i>Level</i> may have any of the forms permitted for the <b>uplevel</b> command, and may be omitted (it defaults to <b>1</b>). For each <i>otherVar</i> argument, <b>upvar</b> makes the variable by that name in the procedure frame given by <i>level</i> (or at global level, if <i>level</i> is <b>#0</b>) accessible in the current procedure by the name given in the corresponding <i>myVar</i> argument. The variable named by <i>otherVar</i> need not exist at the time of the call; it will be created the first time <i>myVar</i> is referenced, just like an ordinary variable. There must not exist a variable by the name <i>myVar</i> at the time <b>upvar</b> is invoked. <i>MyVar</i> is always treated as the name of a variable, not an array element. An error is returned if the name looks like an array element, such as <b>a(b)</b>. <i>OtherVar</i> may refer to a scalar variable, an array, or an array element. <b>Upvar</b> returns an empty string.</p>
<p>The <b>upvar</b> command simplifies the implementation of call-by-name procedure calling and also makes it easier to build new control constructs as Tcl procedures. For example, consider the following procedure:</p>
 <pre>proc <i>add2</i> name {
    <b>upvar</b> $name x
    set x [expr {$x + 2}]
}</pre> <p>If <i>add2</i> is invoked with an argument giving the name of a variable, it adds two to the value of that variable. Although <i>add2</i> could have been implemented using <b>uplevel</b> instead of <b>upvar</b>, <b>upvar</b> makes it simpler for <i>add2</i> to access the variable in the caller's procedure frame.</p>
<p><b>namespace eval</b> is another way (besides procedure calls) that the Tcl naming context can change. It adds a call frame to the stack to represent the namespace context. This means each <b>namespace eval</b> command counts as another call level for <b>uplevel</b> and <b>upvar</b> commands. For example, <b>info level</b> <b>1</b> will return a list describing a command that is either the outermost procedure call or the outermost <b>namespace eval</b> command. Also, <b>uplevel #0</b> evaluates a script at top-level in the outermost namespace (the global namespace).</p>
<p>If an upvar variable is unset (e.g. <b>x</b> in <b>add2</b> above), the <b>unset</b> operation affects the variable it is linked to, not the upvar variable. There is no way to unset an upvar variable except by exiting the procedure in which it is defined. However, it is possible to retarget an upvar variable by executing another <b>upvar</b> command.</p> <h2>TRACES AND UPVAR</h2>
<p>Upvar interacts with traces in a straightforward but possibly unexpected manner. If a variable trace is defined on <i>otherVar</i>, that trace will be triggered by actions involving <i>myVar</i>. However, the trace procedure will be passed the name of <i>myVar</i>, rather than the name of <i>otherVar</i>. Thus, the output of the following code will be “<i>localVar</i>” rather than “<i>originalVar</i>”:</p>
 <pre>proc <i>traceproc</i> { name index op } {
    puts $name
}
proc <i>setByUpvar</i> { name value } {
    <b>upvar</b> $name localVar
    set localVar $value
}
set originalVar 1
trace variable originalVar w <i>traceproc</i>
<i>setByUpvar</i> originalVar 2</pre> <p>If <i>otherVar</i> refers to an element of an array, then variable traces set for the entire array will not be invoked when <i>myVar</i> is accessed (but traces on the particular element will still be invoked). In particular, if the array is <b>env</b>, then changes made to <i>myVar</i> will not be passed to subprocesses correctly.</p> <h2>EXAMPLE</h2>
<p>A <b>decr</b> command that works like <b>incr</b> except it subtracts the value from the variable instead of adding it:</p>
 <pre>proc decr {varName {decrement 1}} {
    <b>upvar</b> 1 $varName var
    incr var [expr {-$decrement}]
}</pre> <h2>SEE ALSO</h2>
<p>global(3tcl), namespace(3tcl), uplevel(3tcl), variable(3tcl)</p> <h2>KEYWORDS</h2>
<p>context, frame, global, level, namespace, procedure, upvar, variable</p>
