---
title: "function::cmdline_args(3)"
name: "function-cmdline_args"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-cmdline_args/"
description: "function::cmdline_args – Fetch command line arguments from current process"
---

<p>function::cmdline_args – Fetch command line arguments from current process</p> <h2>SYNOPSIS</h2>
<pre><code>    cmdline_args:string(n:long,m:long,delim:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>First argument to get (zero is normally the program itself)</p>
<p><i>m</i></p>
<p>Last argument to get (or minus one for all arguments after n)</p>
<p><i>delim</i></p>
<p>String to use to separate arguments when more than one.</p> <h2>DESCRIPTION</h2>
<p>Returns arguments from the current process starting with argument number n, up to argument m. If there are less than n arguments, or the arguments cannot be retrieved from the current process, the empty string is returned. If m is smaller than n then all arguments starting from argument n are returned. Argument zero is traditionally the command itself.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
