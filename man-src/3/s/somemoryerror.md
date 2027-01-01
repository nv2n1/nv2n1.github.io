---
title: "SoMemoryError(3)"
name: "somemoryerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somemoryerror/"
description: "SoMemoryError – memory error handling"
---

<p>SoMemoryError – memory error handling</p> <h2>INHERITS FROM</h2>
<p>SoError &gt; SoMemoryError</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/errors/SoMemoryError.h&gt;</code></pre><p>Methods from class SoMemoryError:</p><pre><code>static void setHandlerCallback(SoErrorCB *cb, void *data)
static SoErrorCB * getHandlerCallback()
static void * getHandlerData()
static SoType getClassTypeId()</code></pre><p>Methods from class SoError:</p><p>const SbString &amp; getDebugString() const virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p><b>SoMemoryError</b> is used for errors reported due to lack of memory.</p> <h2>METHODS</h2><p><b>static void	</b><b></b><b>setHandlerCallback</b><b>(SoErrorCB *cb, void *data)</b> <br/> <br/> <b>static SoErrorCB *	</b><b></b><b>getHandlerCallback</b><b>()</b> <br/> <br/> <b>static void *	</b><b></b><b>getHandlerData</b><b>()</b> <br/> <br/> Sets/returns handler callback for <b>SoMemoryError</b> class.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for SoMemoryError class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoDebugError, SoReadError</b></p>
