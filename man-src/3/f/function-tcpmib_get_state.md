---
title: "function::tcpmib_get_state(3)"
name: "function-tcpmib_get_state"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-tcpmib_get_state/"
description: "function::tcpmib_get_state – Get a socket's state"
---

<p>function::tcpmib_get_state – Get a socket's state</p> <h2>SYNOPSIS</h2>
<pre><code>    tcpmib_get_state:long(sk:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>sk</i></p>
<p>pointer to a struct sock</p> <h2>DESCRIPTION</h2>
<p>Returns the sk_state from a struct sock.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcpmib</i>(3stap)</p>
