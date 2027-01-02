---
title: "xpaxt(7)"
name: "xpaxt"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xpaxt/"
description: "XPAXt – the XPA Interface to Xt (X Windows)"
---

<p><b>XPAXt - the XPA Interface to Xt (X Windows)</b></p> <h2>SYNOPSIS</h2>
<pre><code>Describes how XPA access points can be added to X Toolkit (Xt) programs.</code></pre><h2>DESCRIPTION</h2>
<p>XPA supports Xt programs: you can call <i>XPANew()</i>, <i>XPACmdNew()</i>, or <i>XPAInfoNew()</i> within any C routine to add XPA server callbacks to an Xt program. Since an Xt program has its own event loop call (i.e., <i>XtAppMainLoop()</i>), it therefore does not need or want to use the XPA even loop. Thus, in order to add XPA access points to the standard Xt event loop, the following routine should be called before entering the loop:</p>

<pre>  int XPAXtAddInput(XtAppContext app, XPA xpa)
</pre>
<p>The <i>XPAAddAddInput()</i> routine will add XPA access points to the Xt event loop by making calls to the standard <i>XtAppAddInput()</i> routine. (If the XtAppContext argument is NULL, then the alternate <i>XtAddInput()</i> routine is used instead.) If the xpa argument is NULL, then all active XPA access points are added to the loop. If xpa is not NULL, then only the specified access point is added. The latter type of call is used to add new access points from within a callback, after the program has entered the <i>XtAppMainLoop()</i> even loop.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
