---
title: "tcl2c++(1)"
name: "tcl2c"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcl2c/"
description: "tcl2c++ – converts tcl scripts into a C++ static character array"
---

<p>tcl2c++ – converts tcl scripts into a C++ static character array</p> <h2>SYNOPSIS</h2>
<pre><code>tcl2c++ name [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>tcl2c++</b> convert the script into an EmbeddedTcl object.</p>
<p>The lines below expand ns-lib.tcl and create the EmbeddedTcl object instance called et_ns_lib:</p>
<p>	tclsh bin/tcl-expand.tcl tcl/lib/ns-lib.tcl | \ <br/> ../Tcl/tcl2c++ et_ns_lib &gt; gen/ns_tcl.cc</p>
<p>The script, ~ns/bin/tcl-expand.tcl expands ns-lib.tcl by replacing all source lines with the corresponding source files.</p>
<p>The program, ~tclcl/tcl2cc.c, converts the OTcl code into an equivalent EmbeddedTcl object, et_ns_lib.</p>
<p>During initialization, invoking the method EmbeddedTcl::load explicitly evaluates the array. <br/> — ~tclcl/tcl-object.tcl is evaluated by the method Tcl::init(void); <br/> Tcl_AppInit() invokes Tcl::Init(). The exact command syntax for the <br/> load is: <br/> et_tclobject.load();</p>
<p> <br/> — Similarly, ~ns/tcl/lib/ns-lib.tcl is evaluated directly by <br/> Tcl_AppInit in ~ns/ns_tclsh.cc. <br/> et_ns_lib.load();</p>

 <h2>AUTHOR</h2>
<p>YunQiang Su &lt;wzssyqa@gmail.com&gt;</p>
