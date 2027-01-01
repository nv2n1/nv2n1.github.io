---
title: "function::sa_handler_str(3)"
name: "function-sa_handler_str"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-sa_handler_str/"
description: "function::sa_handler_str – Returns the string representation of an sa_handler"
---

<p>function::sa_handler_str – Returns the string representation of an sa_handler</p> <h2>SYNOPSIS</h2>
<pre><code>    sa_handler_str(handler:)</code></pre><h2>ARGUMENTS</h2>
<p><i>handler</i></p>
<p>the sa_handler to convert to string.</p> <h2>DESCRIPTION</h2>
<p>Returns the string representation of an sa_handler. If it is not SIG_DFL, SIG_IGN or SIG_ERR, it will return the address of the handler.</p>
