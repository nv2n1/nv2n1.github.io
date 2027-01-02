---
title: "__set_liberror(3)"
name: "__set_liberror"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__set_liberror/"
description: "__set_liberror – modify error handling for publib"
---

<p>__set_liberror – modify error handling for publib</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void __set_liberror(enum __liberror);</code></pre><h2>DESCRIPTION</h2>
<p>Unless the documentation for the function specifies otherwise, the default action when a library function notices an error is to abort whatever it was doing and return an error indication. It is possible to change this behaviour with <i>__set_liberror(3)</i>. The argument should be a bitwise OR of the following values:</p>

<pre>	__abort_on_error
	__exit_on_error
	__complain_on_error

Note that <i>__abort_on_error</i> and <i>__exit_on_error</i> are
mutually exclusive, only use one.</pre> <h2>SEE ALSO</h2>
<p>publib(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
