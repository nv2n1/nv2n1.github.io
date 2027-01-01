---
title: "scope(3)"
name: "scope"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scope/"
description: "scope – capture the namespace context for a variable"
---

<p>scope – capture the namespace context for a variable</p> <h2>SYNOPSIS</h2>
<p>itcl::scope name</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Creates a scoped value for the specified <i>name</i>, which must be a variable name. If the <i>name</i> is an instance variable, then the scope command returns a string of the following form:</p> <pre>@itcl <i>object varName</i></pre><p>This is recognized in any context as an instance variable belonging to <i>object</i>. So with itcl3.0 and beyond, it is possible to use instance variables in conjunction with widgets. For example, if you have an object with a private variable x, and you can use x in conjunction with the -textvariable option of an entry widget. Before itcl3.0, only common variables could be used in this manner.</p><p>If the <i>name</i> is not an instance variable, then it must be a common variable or a global variable. In that case, the scope command returns the fully qualified name of the variable, e.g., ::foo::bar::x.</p>
<p>If the <i>name</i> is not recognized as a variable, the scope command returns an error.</p>
<p>Ordinary variable names refer to variables in the global namespace. A scoped value captures a variable name together with its namespace context in a way that allows it to be referenced properly later. It is needed, for example, to wrap up variable names when a Tk widget is used within a namespace:</p> <pre>namespace foo {
    private variable mode 1
    radiobutton .rb1 -text &quot;Mode #1&quot;         -variable [scope mode] -value 1
    pack .rb1
    radiobutton .rb2 -text &quot;Mode #2&quot;         -variable [scope mode] -value 2
    pack .rb2
}</pre><p>Radiobuttons .rb1 and .rb2 interact via the variable &quot;mode&quot; contained in the namespace &quot;foo&quot;. The <b>scope</b> command guarantees this by returning the fully qualified variable name ::foo::mode.</p><p>You should never use the @itcl syntax directly. For example, it is a bad idea to write code like this:</p> <pre>set {@itcl ::fred x} 3
puts &quot;value = ${@itcl ::fred x}&quot;</pre><p>Instead, you should always use the scope command to generate the variable name dynamically. Then, you can pass that name to a widget or to any other bit of code in your program.</p> <h2>KEYWORDS</h2>
<p>code, namespace, variable</p>
