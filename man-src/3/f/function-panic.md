---
title: "function::panic(3)"
name: "function-panic"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-panic/"
description: "function::panic – trigger a panic"
---

<p>function::panic – trigger a panic</p> <h2>SYNOPSIS</h2>
<pre><code>    panic(msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>msg</i></p>
<p>message to pass to kernel's <b>panic</b> function</p> <h2>DESCRIPTION</h2>
<p>This function triggers an immediate panic of the running kernel with a user-specified panic message. It requires guru mode.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::panic</i>(3stap)</p>
