---
title: "SoDebugError(3)"
name: "sodebugerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodebugerror/"
description: "SoDebugError – debug error handling"
---

<p>SoDebugError – debug error handling</p> <h2>INHERITS FROM</h2>
<p>SoError &gt; SoDebugError</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/errors/SoDebugError.h&gt;</code></pre><p>enum Severity { SoDebugError::ERROR Error SoDebugError::WARNING Just a warning SoDebugError::INFO No error, just information }</p><p>Methods from class SoDebugError:</p><p>static void setHandlerCallback(SoErrorCB *cb, void *data) static SoErrorCB * getHandlerCallback() static void * getHandlerData() static SoType getClassTypeId() SoDebugError::Severity getSeverity() const</p><p>Methods from class SoError:</p><p>const SbString &amp; getDebugString() const virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p><b>SoDebugError</b> is used for all errors reported from the debugging version of the Inventor library. These errors are typically programmer errors, such as passing a NULL pointer or an out-of-range index. The <b>post()</b> method takes the name of the Inventor method that detected the error, to aid the programmer in debugging.</p> <h2>METHODS</h2><p><b>static void	</b><b></b><b>setHandlerCallback</b><b>(SoErrorCB *cb, void *data)</b> <br/> <br/> <b>static SoErrorCB *	</b><b></b><b>getHandlerCallback</b><b>()</b> <br/> <br/> <b>static void *	</b><b></b><b>getHandlerData</b><b>()</b> <br/> <br/> Sets/returns handler callback for <b>SoDebugError</b> class.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for <b>SoDebugError</b> class.</p>
<p> <br/> <br/> <b>SoDebugError::Severity	</b><b></b><b>getSeverity</b><b>() const</b> <br/> <br/> Returns severity of error (for use by handlers).</p>
 <h2>SEE ALSO</h2>
<p><b>SoMemoryError, SoReadError</b></p>
