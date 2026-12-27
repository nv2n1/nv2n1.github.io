---
title: "my(3)"
name: "my"
section: "3"
letter: "m"
url: "/docs/linux/man/3-my/"
description: "my – invoke any method of current object"
---

<p>my – invoke any method of current object</p> <h2>SYNOPSIS</h2>
<pre><code>package require TclOO
my methodName ?arg ...?
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>my</b> command is used to allow methods of objects to invoke any method of the object (or its class). In particular, the set of valid values for <i>methodName</i> is the set of all methods supported by an object and its superclasses, including those that are not exported. The object upon which the method is invoked is always the one that is the current context of the method (i.e. the object that is returned by <b>self object</b>) from which the <b>my</b> command is invoked.</p>
<p>Each object has its own <b>my</b> command, contained in its instance namespace.</p> <h2>EXAMPLES</h2>
<p>This example shows basic use of <b>my</b> to use the <b>variables</b> method of the <b>oo::object</b> class, which is not publicly visible by default:</p>
 <pre>oo::class create c {
    method count {} {
        <b>my</b> variable counter
        puts [incr counter]
    }
}
c create o
o count              <i>→ prints &quot;1&quot;</i>
o count              <i>→ prints &quot;2&quot;</i>
o count              <i>→ prints &quot;3&quot;</i></pre> <h2>SEE ALSO</h2>
<p>next(3tcl), oo::object(3tcl), self(3tcl)</p> <h2>KEYWORDS</h2>
<p>method, method visibility, object, private method, public method</p>
