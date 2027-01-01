---
title: "SoError(3)"
name: "soerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soerror/"
description: "SoError – error handling base class"
---

<p>SoError – error handling base class</p> <h2>INHERITS FROM</h2>
<p>SoError</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/errors/SoError.h&gt;
typedef void SoErrorCB(const SoError *error, void *data)</code></pre><p>Methods from class SoError:</p><p>static void setHandlerCallback(SoErrorCB *cb, void *data) static SoErrorCB * getHandlerCallback() static void * getHandlerData() const SbString &amp; getDebugString() const static SoType getClassTypeId() virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p><b>SoError</b> is the base class for all error classes, which provide error handling for applications. There are two facets to errors: posting and handling. An error is posted when some bad condition occurs. Posting is done primarily by the Inventor library itself, but extenders can post their own errors. Posting an error creates an instance of the appropriate error class (or subclass) and then passes it to the active error handler. The default handler just prints an appropriate message to stderr. Applications can override this behavior by supplying a different handler (by specifying a callback function).</p>
<p>Each subclass of SoError supports the <b>setHandlerCallback()</b> method, which is used to set the callback function to handle errors. The callback function for a specfic error class is always used in preference to that of any base classes when handling errors. The error instance passed to a callback is deleted immediately after the callback is called; an application that wishes to save information from the instance has to copy it out first.</p>
<p>Each error class contains a run-time class type id (<b>SoType</b>) that can be used to determine the type of an instance. The base class defines a character string that represents a detailed error message that is printed by the default handler. All handlers are called by the <b>SoError::handleError()</b> method. When debugging, you can set a breakpoint on this method to stop right before an error is handled.</p> <h2>METHODS</h2><p><b>static void	</b><b></b><b>setHandlerCallback</b><b>(SoErrorCB *cb, void *data)</b> <br/> <br/> <b>static SoErrorCB *	</b><b></b><b>getHandlerCallback</b><b>()</b> <br/> <br/> <b>static void *	</b><b></b><b>getHandlerData</b><b>()</b> <br/> <br/> Sets/returns handler callback for <b>SoError</b> class.</p>
<p> <br/> <br/> <b>const SbString &amp;	</b><b></b><b>getDebugString</b><b>() const</b> <br/> <br/> Returns debug string containing full error information from instance.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for SoError class.</p>
<p> <br/> <br/> <b>virtual SoType	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns type identifier for error instance.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isOfType</b><b>(SoType type) const</b> <br/> <br/> Returns TRUE if instance is of given type or is derived from it.</p>
 <h2>SEE ALSO</h2>
<p><b>SoDebugError, SoMemoryError, SoReadError</b></p>
