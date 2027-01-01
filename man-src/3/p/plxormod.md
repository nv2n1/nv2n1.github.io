---
title: "plxormod(3)"
name: "plxormod"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plxormod/"
description: "plxormod – Enter or leave xor mode"
---

<p><b>plxormod</b> - Enter or leave xor mode</p> <h2>SYNOPSIS</h2>
<pre><code>plxormod(mode, status)</code></pre><h2>DESCRIPTION</h2>
<p>Enter (when <i>mode</i> is true) or leave (when <i>mode</i> is false) xor mode for those drivers (e.g., the xwin driver) that support it. Enables erasing plots by drawing twice the same line, symbol, etc. If driver is not capable of xor operation it returns a <i>status</i> of false.</p>
<p>Redacted form: <b>plxormod(mode, status)</b></p>
<p>This function is used in examples 1 and 20.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mode</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd><i>mode</i> is true means enter xor mode and <i>mode</i> is false means leave xor mode.</dd> 
<dt><i>status</i> (<b>PLBOOL_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the status. <i>mode</i>status of true (false) means driver is capable (incapable) of xor mode.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
