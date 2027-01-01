---
title: "function::printk(3)"
name: "function-printk"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-printk/"
description: "function::printk – Send a message to the kernel trace buffer"
---

<p>function::printk – Send a message to the kernel trace buffer</p> <h2>SYNOPSIS</h2>
<pre><code>    printk(level:long,msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>level</i></p>
<p>an integer for the severity level (0=KERN_EMERG ... 7=KERN_DEBUG)</p>
<p><i>msg</i></p>
<p>The formatted message string</p> <h2>DESCRIPTION</h2>
<p>Print a line of text to the kernel dmesg/console with the given severity. An implicit end-of-line is added. This function may not be safely called from all kernel probe contexts, so is restricted to guru mode only.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::logging</i>(3stap)</p>
