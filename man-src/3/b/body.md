---
title: "body(3)"
name: "body"
section: "3"
letter: "b"
url: "/docs/linux/man/3-body/"
description: "body – change the body for a class method/proc"
---

<p>body – change the body for a class method/proc</p> <h2>SYNOPSIS</h2>
<p>itcl::body className::function args body</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>body</b> command is used outside of an <b>[incr Tcl]</b> class definition to define or redefine the body of a class method or proc. This facility allows a class definition to have separate &quot;interface&quot; and &quot;implementation&quot; parts. The &quot;interface&quot; part is a <b>class</b> command with declarations for methods, procs, instance variables and common variables. The &quot;implementation&quot; part is a series of <b>body</b> and <b>configbody</b> commands. If the &quot;implementation&quot; part is kept in a separate file, it can be sourced again and again as bugs are fixed, to support interactive development. When using the &quot;tcl&quot; mode in the <b>emacs</b> editor, the &quot;interface&quot; and &quot;implementation&quot; parts can be kept in the same file; as bugs are fixed, individual bodies can be highlighted and sent to the test application.</p>
<p>The name &quot;<i>className</i><b>::</b><i>function</i>&quot; identifies the method/proc being changed.</p>
<p>If an <i>args</i> list was specified when the <i>function</i> was defined in the class definition, the <i>args</i> list for the <b>body</b> command must match in meaning. Variable names can change, but the argument lists must have the same required arguments and the same default values for optional arguments. The special <b>args</b> argument acts as a wildcard when included in the <i>args</i> list in the class definition; it will match zero or more arguments of any type when the body is redefined.</p>
<p>If the <i>body</i> string starts with &quot;<b>@</b>&quot;, it is treated as the symbolic name for a C procedure. The <i>args</i> list has little meaning for the C procedure, except to document the expected usage. (The C procedure is not guaranteed to use arguments in this manner.) If <i>body</i> does not start with &quot;<b>@</b>&quot;, it is treated as a Tcl command script. When the function is invoked, command line arguments are matched against the <i>args</i> list, and local variables are created to represent each argument. This is the usual behavior for a Tcl-style proc.</p>
<p>Symbolic names for C procedures are established by registering procedures via <b>Itcl_RegisterC()</b>. This is usually done in the <b>Tcl_AppInit()</b> procedure, which is automatically called when the interpreter starts up. In the following example, the procedure My_FooCmd() is registered with the symbolic name &quot;foo&quot;. This procedure can be referenced in the <b>body</b> command as &quot;@foo&quot;.</p> <pre>int
Tcl_AppInit(interp)
    Tcl_Interp *interp;     /* Interpreter for application. */
{
    if (Itcl_Init(interp) == TCL_ERROR) {
        return TCL_ERROR;
    }
    if (Itcl_RegisterC(interp, &quot;foo&quot;, My_FooCmd) != TCL_OK) {
        return TCL_ERROR;
    }
}</pre>  <h2>EXAMPLE</h2>
<p>In the following example, a &quot;File&quot; class is defined to represent open files. The method bodies are included below the class definition via the <b>body</b> command. Note that the bodies of the constructor/destructor must be included in the class definition, but they can be redefined via the <b>body</b> command as well.</p> <pre>itcl::class File {
    private variable fid &quot;&quot;
    constructor {name access} {
        set fid [open $name $access]
    }
    destructor {
        close $fid
    }
    method get {}
    method put {line}
    method eof {}
}
itcl::body File::get {} {
    return [gets $fid]
}
itcl::body File::put {line} {
    puts $fid $line
}
itcl::body File::eof {} {
    return [::eof $fid]
}
#
# See the File class in action:
#
File x /etc/passwd &quot;r&quot;
while {![x eof]} {
    puts &quot;=&gt; [x get]&quot;
}
itcl::delete object x</pre>  <h2>KEYWORDS</h2>
<p>class, object, procedure</p>
