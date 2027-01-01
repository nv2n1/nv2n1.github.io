---
title: "vmgen(1)"
name: "vmgen"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vmgen/"
description: "vmgen – a tool for writing fast and efficient interpreters"
---

<p>vmgen – a tool for writing fast and efficient interpreters</p> <h2>SYNOPSIS</h2>
<pre><code>vmgen INPUTFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>Vmgen</b> is a tool for writing efficient interpreters. It takes a simple virtual machine description and generates efficient C code for dealing with the virtual machine code in various ways (in particular, executing it). The run-time efficiency of the resulting interpreters is usually within a factor of 10 of machine code produced by an optimizing compiler.</p>
<p>The main documentation for vmgen is in info format. Please use info vmgen for the complete documentation on vmgen.</p>
 <h2>SEE ALSO</h2>
<p>The Vmgen manual in info format</p>
<p>https://www.complang.tuwien.ac.at/projects/forth.html.</p> <h2>AUTHORS</h2>
<p><b>Vmgen</b> was written by Anton Ertl, Bernd Paysan, Jens Wilke and others. This manpage was created for the Debian GNU/Linux project by Eric Schwartz. Any problems with it are entirely his fault.</p>
