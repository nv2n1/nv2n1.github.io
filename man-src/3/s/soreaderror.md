---
title: "SoReadError(3)"
name: "soreaderror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soreaderror/"
description: "SoReadError – read error handling"
---

<p>SoReadError – read error handling</p> <h2>INHERITS FROM</h2>
<p>SoError &gt; SoReadError</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/errors/SoReadError.h&gt;</code></pre><p>Methods from class SoReadError:</p><pre><code>static void setHandlerCallback(SoErrorCB *cb, void *data)
static SoErrorCB * getHandlerCallback()
static void * getHandlerData()
static SoType getClassTypeId()</code></pre><p>Methods from class SoError:</p><p>const SbString &amp; getDebugString() const virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p><b>SoReadError</b> is used for errors reported while reading Inventor data files.</p> <h2>METHODS</h2><p><b>static void	</b><b></b><b>setHandlerCallback</b><b>(SoErrorCB *cb, void *data)</b> <br/> <br/> <b>static SoErrorCB *	</b><b></b><b>getHandlerCallback</b><b>()</b> <br/> <br/> <b>static void *	</b><b></b><b>getHandlerData</b><b>()</b> <br/> <br/> Sets/returns handler callback for <b>SoReadError</b> class.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for SoReadError class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoDebugError, SoMemoryError</b></p>
