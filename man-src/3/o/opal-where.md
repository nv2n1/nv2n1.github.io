---
title: "OpaL::where(3)"
name: "opal-where"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opal-where/"
description: "OpaL::where – Perl extension for locating system resources."
---

<p>OpaL::where – Perl extension for locating system resources.</p> <h2>SYNOPSIS</h2>
<pre><code>  use OpaL::where qw(which);</code></pre><h2>DESCRIPTION</h2>
<p>OpaL::where is a module for locating system resources.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>which</b></dt> 
<dd>Which takes a program name and searches for that in the PATH environment variable and returns the path to the executable. If no program is found with that name undef is returned instead. <p>This is similar to the program with the same name. See <b><a href="/docs/linux/man/1-which/">which</a></b>(1).</p> <p>USAGE: <br/> $t = &quot;which&quot;(&quot;perl&quot;);</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ola Lundqvist &lt;ola@inguza.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-which/">which</a></b>(1).</p>
