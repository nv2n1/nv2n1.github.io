---
title: "pltext(3)"
name: "pltext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pltext/"
description: "pltext – Switch to text screen"
---

<p><b>pltext</b> - Switch to text screen</p> <h2>SYNOPSIS</h2>
<pre><code>pltext()</code></pre><h2>DESCRIPTION</h2>
<p>Sets an interactive device to text mode, used in conjunction with <b>plgra</b>(3plplot) to allow graphics and text to be interspersed. On a device which supports separate text and graphics windows, this command causes control to be switched to the text window. This can be useful for printing diagnostic messages or getting user input, which would otherwise interfere with the plots. The program must switch back to the graphics window before issuing plot commands, as the text (or console) device will probably become quite confused otherwise. If already in text mode, this command is ignored. It is also ignored on devices which only support a single window or use a different method for shifting focus (see also <b>plgra</b>(3plplot)).</p>
<p>Redacted form: <b>pltext()</b></p>
<p>This function is used in example 1.</p> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
