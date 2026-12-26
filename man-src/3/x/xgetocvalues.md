---
title: "xgetocvalues(3)"
name: "xgetocvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetocvalues/"
description: "XCreateOC, XDestroyOC, XSetOCValues, XGetOCValues, XOMOfOC – create output contexts"
---

<p>XCreateOC, XDestroyOC, XSetOCValues, XGetOCValues, XOMOfOC – create output contexts</p> <h2>SYNTAX</h2>
<p>XOC XCreateOC(XOM <i>om</i>, ...);</p>
<p>void XDestroyOC(XOC <i>oc</i>);</p>
<p>char * XSetOCValues(XOC <i>oc</i>, ...);</p>
<p>char * XGetOCValues(XOC <i>oc</i>, ...);</p>
<p>XOM XOMOfOC(XOC <i>oc</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>oc</i></dt> 
<dd>Specifies the output context.</dd> 
<dt><i>om</i></dt> 
<dd>Specifies the output method.</dd> 
<dt>...</dt> 
<dd>Specifies the variable length argument list to set or get XOC values.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XCreateOC</b> function creates an output context within the specified output method.</p>
<p>The base font names argument is mandatory at creation time, and the output context will not be created unless it is provided. All other output context values can be set later.</p>
<p><b>XCreateOC</b> returns NULL if no output context could be created. NULL can be returned for any of the following reasons:</p>
<ul> <li>A required argument was not set.</li> <li>A read-only argument was set.</li> <li>An argument name is not recognized.</li> <li>The output method encountered an output method implementation-dependent error.</li>
</ul>
<p>The <b>XDestroyOC</b> function destroys the specified output context.</p>
<p>The <b>XSetOCValues</b> function returns NULL if no error occurred; otherwise, it returns the name of the first argument that could not be set. An argument might not be set for any of the following reasons:</p>
<ul> <li>The argument is read-only.</li> <li>The argument name is not recognized.</li> <li>An implementation-dependent error occurs.</li>
</ul>
<p>Each value to be set must be an appropriate datum, matching the data type imposed by the semantics of the argument.</p>
<p>The <b>XGetOCValues</b> function returns NULL if no error occurred; otherwise, it returns the name of the first argument that could not be obtained. An argument might not be obtained for any of the following reasons:</p>
<ul> <li>The argument name is not recognized.</li> <li>An implementation-dependent error occurs.</li>
</ul>
<p>Each argument value following a name must point to a location where the value is to be stored.</p>
<p>The <b>XOMOfOC</b> function returns the output method associated with the specified output context.</p> <h2>SEE ALSO</h2>
<p><b>XCreateOM</b>(3), <b><a href="/docs/linux/man/3-xcreatefontset/">XCreateFontSet</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
