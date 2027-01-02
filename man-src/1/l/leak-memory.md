---
title: "leak-memory(1)"
name: "leak-memory"
section: "1"
letter: "l"
url: "/docs/linux/man/1-leak-memory/"
description: "leak-memory – eat your memory like Obelix eats cake"
---

<p>leak-memory – eat your memory like Obelix eats cake</p> <h2>SYNOPSIS</h2>
<pre><code>leak-memory [max_memory_size]</code></pre><h2>DESCRIPTION</h2>
<p><b>leak-memory</b> will eat your memory like Obelix eats cake until it will eventually trigger the out of memory (OOM) killer. This program is useful to test configured cgroups memory limitations and the OOM killer behavior.</p>
<p><b>leak-memory</b> will use <i>malloc</i> to allocate 1 MiB blocks of memory in a loop until the given maximum memory size (by default 42 TiB) is reached. The allocated memory blocks will be filled with data to avoid optimization preventing the leak. The program will report its progress to make it easy to spot when <b>leak-memory</b> hits the OOM killer.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>max_memory_size</i></dt> 
<dd>Maximum memory size to allocate in MiB (42 TiB by default)</dd>
</dl> <h2>AUTHOR</h2>
<p>Benjamin Drung <a href="mailto:bdrung@posteo.de">bdrung@posteo.de</a></p>
