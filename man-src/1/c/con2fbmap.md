---
title: "con2fbmap(1)"
name: "con2fbmap"
section: "1"
letter: "c"
url: "/docs/linux/man/1-con2fbmap/"
description: "con2fbmap – shows and sets mapping between consoles and framebuffer devices."
---

<p>con2fbmap – shows and sets mapping between consoles and framebuffer devices.</p> <h2>SYNOPSIS</h2>
<pre><code>con2fbmap console [framebuffer]</code></pre><h2>DESCRIPTION</h2>
<p><b>This documentation is not finished</b></p>
<p><b>con2fbmap</b> is a system utility to show or change the mapping of the consoles to the frame buffer device. The frame buffer device provides a simple and unique interface to access different kinds of graphic displays.</p>
<p>Frame buffer devices are accessed via special device nodes located in the /dev directory. The naming scheme for these nodes is always <i><b>fb</b></i><b>&lt;</b><i><b>n</b></i><b>&gt;,</b> <b>where</b> <i>n</i> is the number of the used frame buffer device.</p> <h2>OPTIONS</h2>
<p>The first option must be there, and identify the console on which to work. If the second option is not set, con2fbmap shows the current mapping of identified console. If the second argument is given (as a number) con2fbmap maps the identified console to said framebuffer device.</p>
<dl> 
<dt>Sven LUTHER &lt;luther@debian.org&gt;</dt> 

</dl>
