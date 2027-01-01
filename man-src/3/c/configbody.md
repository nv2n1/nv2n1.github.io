---
title: "configbody(3)"
name: "configbody"
section: "3"
letter: "c"
url: "/docs/linux/man/3-configbody/"
description: "configbody – change the \"config\" code for a public variable"
---

<p>configbody – change the &quot;config&quot; code for a public variable</p> <h2>SYNOPSIS</h2>
<p>itcl::configbody className::varName body</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>configbody</b> command is used outside of an <b>[incr Tcl]</b> class definition to define or redefine the configuration code associated with a public variable. Public variables act like configuration options for an object. They can be modified outside the class scope using the built-in <b>configure</b> method. Each variable can have a bit of &quot;config&quot; code associate with it that is automatically executed when the variable is configured. The <b>configbody</b> command can be used to define or redefine this body of code.</p>
<p>Like the <b>body</b> command, this facility allows a class definition to have separate &quot;interface&quot; and &quot;implementation&quot; parts. The &quot;interface&quot; part is a <b>class</b> command with declarations for methods, procs, instance variables and common variables. The &quot;implementation&quot; part is a series of <b>body</b> and <b>configbody</b> commands. If the &quot;implementation&quot; part is kept in a separate file, it can be sourced again and again as bugs are fixed, to support interactive development. When using the &quot;tcl&quot; mode in the <b>emacs</b> editor, the &quot;interface&quot; and &quot;implementation&quot; parts can be kept in the same file; as bugs are fixed, individual bodies can be highlighted and sent to the test application.</p>
<p>The name &quot;<i>className</i><b>::</b><i>varName</i>&quot; identifies the public variable being updated. If the <i>body</i> string starts with &quot;<b>@</b>&quot;, it is treated as the symbolic name for a C procedure. Otherwise, it is treated as a Tcl command script.</p>
<p>Symbolic names for C procedures are established by registering procedures via <b>Itcl_RegisterC()</b>. This is usually done in the <b>Tcl_AppInit()</b> procedure, which is automatically called when the interpreter starts up. In the following example, the procedure My_FooCmd() is registered with the symbolic name &quot;foo&quot;. This procedure can be referenced in the <b>configbody</b> command as &quot;@foo&quot;.</p> <pre>int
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
<p>In the following example, a &quot;File&quot; class is defined to represent open files. Whenever the &quot;-name&quot; option is configured, the existing file is closed, and a new file is opened. Note that the &quot;config&quot; code for a public variable is optional. The &quot;-access&quot; option, for example, does not have it.</p> <pre>itcl::class File {
    private variable fid &quot;&quot;
    public variable name &quot;&quot;
    public variable access &quot;r&quot;
    constructor {args} {
        eval configure $args
    }
    destructor {
        if {$fid != &quot;&quot;} {
            close $fid
        }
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
itcl::configbody File::name {
    if {$fid != &quot;&quot;} {
        close $fid
    }
    set fid [open $name $access]
}
#
# See the File class in action:
#
File x
x configure -name /etc/passwd
while {![x eof]} {
    puts &quot;=&gt; [x get]&quot;
}
itcl::delete object x</pre>  <h2>KEYWORDS</h2>
<p>class, object, variable, configure</p>
