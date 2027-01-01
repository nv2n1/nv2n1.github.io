---
title: "function::assert(3)"
name: "function-assert"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-assert/"
description: "function::assert – evaluate assertion"
---

<p>function::assert – evaluate assertion</p> <h2>SYNOPSIS</h2>
<pre><code>1) assert(expression:long)
2) assert(expression:long,msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>expression</i></p>
<p>The expression to evaluate</p>
<p><i>msg</i></p>
<p>The formatted message string</p> <h2>DESCRIPTION</h2>
<p>1) This function checks the expression and aborts the current running probe if expression evaluates to zero. Uses<b>error</b> and may be caught by try{} catch{}. A default message will be displayed.</p>
<p>2) This function checks the expression and aborts the current running probe if expression evaluates to zero. Uses<b>error</b> and may be caught by try{} catch{}. The specified message will be displayed.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::logging</i>(3stap)</p>
