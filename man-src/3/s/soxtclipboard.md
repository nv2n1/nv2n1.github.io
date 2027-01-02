---
title: "SoXtClipboard(3)"
name: "soxtclipboard"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtclipboard/"
description: "SoXtClipboard – Provides Inventor copy/paste support"
---

<p>SoXtClipboard – Provides Inventor copy/paste support</p> <h2>INHERITS FROM</h2>
<p>SoXtClipboard</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtClipboard.h&gt;
typedef void SoXtClipboardPasteCB(void *userData, SoPathList *pathList)
typedef void SoXtClipboardImportCB(void *userData, Atom dataType, void *data, uint32_t numBytes)
#define _XA_CLIPBOARD_ ((Atom) 0)</code></pre><p>Methods from class SoXtClipboard:</p><pre><code>SoXtClipboard(Widget w, Atom selectionAtom = _XA_CLIPBOARD_)
~SoXtClipboard()
void copy(SoNode *node, Time eventTime)
void copy(SoPath *path, Time eventTime)
void copy(SoPathList *pathList, Time eventTime)
void copy(Atom dataType, void *data, uint32_t numBytes, Time eventTime)
void paste(Time eventTime, SoXtClipboardPasteCB *pasteDoneFunc, void *userData = NULL)
void addPasteInterest(Atom dataType, SoXtClipboardImportCB *pasteImportFunc, void *userData = NULL)</code></pre><h2>DESCRIPTION</h2>
<p>This class manages data transfers for copy and paste. Transfers may occur within the same process, or between different processes. This uses the Xt selection mechanism to implement the ICCCM protocol for the transfer of data.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoXtClipboard</b><b>(Widget w, Atom selectionAtom = _XA_CLIPBOARD_)</b> <br/> <br/> <b>	</b><b></b><b>~SoXtClipboard</b><b>()</b> <br/> <br/> Constructor and destructor. <b>w</b> is the Xt widget for which this clipboard acts as an agent. <b>selectionAtom</b> is the X selection through which data should be transferred. For quick data transfers, this should be XA_PRIMARY. The default is _XA_CLIPBOARD_ which uses the X clipboard selection.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>copy</b><b>(SoNode *node, Time eventTime)</b> <br/> <br/> <b>void	</b><b></b><b>copy</b><b>(SoPath *path, Time eventTime)</b> <br/> <br/> <b>void	</b><b></b><b>copy</b><b>(SoPathList *pathList, Time eventTime)</b> <br/> <br/> This copies the passed scene graph object, and tells the X server that the clipboard now owns the selection which was specified by <b>selectionAtom</b> in the constructor. When a paste happens (in this window, another window, or another process), the X server will ask this clipboard for the data it copied here. The <b>eventTime</b> should be the time found in the X event structure which triggered the copy operation, and is used to ensure synchronization of copy and paste requests. Data targets supported for export are INVENTOR_2_1, INVENTOR_2_1_FILE, INVENTOR_2_0, INVENTOR_2_0_FILE, VRML_1_0, VRML_1_0_FILE. Also exported for backwards compatibility are INVENTOR and INVENTOR_FILE, which are equivalent to INVENTOR_2_0 and INVENTOR_2_0_FILE.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>copy</b><b>(Atom dataType, void *data, uint32_t numBytes, Time eventTime)</b> <br/> <br/> This behaves like the above copy routines, but the data can be in any format as specified by <b>dataType</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>paste</b><b>(Time eventTime, SoXtClipboardPasteCB *pasteDoneFunc, void *userData = NULL)</b> <br/> <br/> This makes a request to the X server for data to paste from the selection atom specified in the constructor (<b>selectionAtom</b>), then returns. When the data is retrieved from the selection owner, the <b>pasteDoneFunc</b> callback is invoked. The newly pasted data is passed as the callback function's <b>pathList</b> argument (an <b>SoPathList</b>). Data targets supported for import are INVENTOR_2_1, INVENTOR_2_1_FILE, INVENTOR_2_0, INVENTOR_2_0_FILE, VRML_1_0, VRML_1_0_FILE. Also imported for backwards compatibility are INVENTOR and INVENTOR_FILE, which are equivalent to INVENTOR_2_0 and INVENTOR_2_0_FILE.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addPasteInterest</b><b>(Atom dataType, SoXtClipboardImportCB *pasteImportFunc, void *userData = NULL)</b> <br/> <br/> This extends the paste interest to recognize an additional target as specified by <b>dataType</b>. It can be called multiple times to register interest in more than one extension. The <b>pasteImportFunc</b> will be called when data of the registered type is pasted. Passing NULL as the pasteImportFunc will remove paste interest for that data type (even if the data type is one of the defaults). This should be called before <b>paste()</b> so that <b>paste()</b> will accept pastes of data types that have been registered here. A dataType atom can be created with XmInternAtom, e.g.: XmInternAtom(XtDisplay(widget),&quot;INVENTOR&quot;,False);</p>
 <h2>SEE ALSO</h2>
<p><b>SoSelection, SoByteStream, SoXt, X Selections</b></p>
