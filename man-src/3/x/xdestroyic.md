---
title: "xdestroyic(3)"
name: "xdestroyic"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdestroyic/"
description: "XCreateIC, XDestroyIC, XIMOfIC – create, destroy, and obtain the input method of an input context"
---

<p>XCreateIC, XDestroyIC, XIMOfIC – create, destroy, and obtain the input method of an input context</p> <h2>SYNTAX</h2>
<p>XIC XCreateIC(XIM <i>im</i>, ...);</p>
<p>void XDestroyIC(XIC <i>ic</i>);</p>
<p>XIM XIMOfIC(XIC <i>ic</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ic</i></dt> 
<dd>Specifies the input context.</dd> 
<dt><i>im</i></dt> 
<dd>Specifies the input method.</dd> 
<dt>...</dt> 
<dd>Specifies the variable length argument list to set XIC values.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XCreateIC</b> function creates a context within the specified input method.</p>
<p>Some of the arguments are mandatory at creation time, and the input context will not be created if those arguments are not provided. The mandatory arguments are the input style and the set of text callbacks (if the input style selected requires callbacks). All other input context values can be set later.</p>
<p><b>XCreateIC</b> returns a NULL value if no input context could be created. A NULL value could be returned for any of the following reasons:</p>
<ul> <li>A required argument was not set.</li> <li>A read-only argument was set (for example, <b>XNFilterEvents</b>).</li> <li>The argument name is not recognized.</li> <li>The input method encountered an input method implementation-dependent error.</li>
</ul>
<p>The <b>XCreateIC</b> can generate <b>BadAtom</b>, <b>BadColor</b>, <b>BadPixmap</b>, and <b>BadWindow</b> errors.</p>
<p><b>XDestroyIC</b> destroys the specified input context.</p>
<p>The <b>XIMOfIC</b> function returns the input method associated with the specified input context.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAtom</b></dt> 
<dd>A value for an Atom argument does not name a defined Atom.</dd> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd> 
<dt><b>BadPixmap</b></dt> 
<dd>A value for a Pixmap argument does not name a defined Pixmap.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xopenim/">XOpenIM</a></b>(3), <b><a href="/docs/linux/man/3-xseticfocus/">XSetICFocus</a></b>(3), <b><a href="/docs/linux/man/3-xseticvalues/">XSetICValues</a></b>(3), <b><a href="/docs/linux/man/3-xmbresetic/">XmbResetIC</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
