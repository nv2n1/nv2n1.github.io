---
title: "function::ftrace(3)"
name: "function-ftrace"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ftrace/"
description: "function::ftrace – Send a message to the ftrace ring-buffer"
---

<p>function::ftrace – Send a message to the ftrace ring-buffer</p> <h2>SYNOPSIS</h2>
<pre><code>    ftrace(msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>msg</i></p>
<p>The formatted message string</p> <h2>DESCRIPTION</h2>
<p>If the ftrace ring-buffer is configured &amp; available, see /debugfs/tracing/trace for the message. Otherwise, the message may be quietly dropped. An implicit end-of-line is added.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::logging</i>(3stap)</p>
