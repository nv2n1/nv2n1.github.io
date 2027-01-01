---
title: "function::cmdline_arg(3)"
name: "function-cmdline_arg"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-cmdline_arg/"
description: "function::cmdline_arg – Fetch a command line argument"
---

<p>function::cmdline_arg – Fetch a command line argument</p> <h2>SYNOPSIS</h2>
<pre><code>    cmdline_arg:string(n:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>Argument to get (zero is the program itself)</p> <h2>DESCRIPTION</h2>
<p>Returns argument the requested argument from the current process or the empty string when there are not that many arguments or there is a problem retrieving the argument. Argument zero is traditionally the command itself.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
