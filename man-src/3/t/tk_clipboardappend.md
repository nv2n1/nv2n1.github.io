---
title: "tk_clipboardappend(3)"
name: "tk_clipboardappend"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_clipboardappend/"
description: "Tk_ClipboardClear, Tk_ClipboardAppend – Manage the clipboard"
---

<p>Tk_ClipboardClear, Tk_ClipboardAppend – Manage the clipboard</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_ClipboardClear(interp, tkwin)
int
Tk_ClipboardAppend(interp, tkwin, target, format, buffer)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for reporting errors.</dd> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Window that determines which display's clipboard to manipulate.</dd> 
<dt>Atom <i>target</i> (in)</dt> 
<dd>Conversion type for this clipboard item; has same meaning as <i>target</i> argument to <b>Tk_CreateSelHandler</b>.</dd> 
<dt>Atom <i>format</i> (in)</dt> 
<dd>Representation to use when data is retrieved; has same meaning as <i>format</i> argument to <b>Tk_CreateSelHandler</b>.</dd> 
<dt>const char <i>*buffer</i> (in)</dt> 
<dd>Null terminated string containing the data to be appended to the clipboard.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These two procedures manage the clipboard for Tk. The clipboard is typically managed by calling <b>Tk_ClipboardClear</b> once, then calling <b>Tk_ClipboardAppend</b> to add data for any number of targets.</p>
<p><b>Tk_ClipboardClear</b> claims the CLIPBOARD selection and frees any data items previously stored on the clipboard in this application. It normally returns <b>TCL_OK</b>, but if an error occurs it returns <b>TCL_ERROR</b> and leaves an error message in interpreter <i>interp</i>'s result. <b>Tk_ClipboardClear</b> must be called before a sequence of <b>Tk_ClipboardAppend</b> calls can be issued.</p>
<p><b>Tk_ClipboardAppend</b> appends a buffer of data to the clipboard. The first buffer for a given <i>target</i> determines the <i>format</i> for that <i>target</i>. Any successive appends for that <i>target</i> must have the same format or an error will be returned. <b>Tk_ClipboardAppend</b> returns <b>TCL_OK</b> if the buffer is successfully copied onto the clipboard. If the clipboard is not currently owned by the application, either because <b>Tk_ClipboardClear</b> has not been called or because ownership of the clipboard has changed since the last call to <b>Tk_ClipboardClear</b>, <b>Tk_ClipboardAppend</b> returns <b>TCL_ERROR</b> and leaves an error message in the result of interpreter <i>interp</i>.</p>
<p>In order to guarantee atomicity, no event handling should occur between <b>Tk_ClipboardClear</b> and the following <b>Tk_ClipboardAppend</b> calls (otherwise someone could retrieve a partially completed clipboard or claim ownership away from this application).</p>
<p><b>Tk_ClipboardClear</b> may invoke callbacks, including arbitrary Tcl scripts, as a result of losing the CLIPBOARD selection, so any calling function should take care to be re-entrant at the point <b>Tk_ClipboardClear</b> is invoked.</p> <h2>KEYWORDS</h2>
<p>append, clipboard, clear, format, type</p>
