---
title: "xinternalconnectionnumbers(3)"
name: "xinternalconnectionnumbers"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xinternalconnectionnumbers/"
description: "XAddConnectionWatch, XRemoveConnectionWatch, XProcessInternalConnection, XInternalConnectionNumbers – handle Xlib internal connections"
---

<p>XAddConnectionWatch, XRemoveConnectionWatch, XProcessInternalConnection, XInternalConnectionNumbers – handle Xlib internal connections</p> <h2>SYNTAX</h2>
<p>typedef void (*XConnectionWatchProc)(Display *<i>display</i>, XPointer <i>client_data</i>, int <i>fd</i>, Bool <i>opening</i>, XPointer *<i>watch_data</i>);</p>
<p>Status XAddConnectionWatch(Display *<i>display</i>, XConnectionWatchProc <i>procedure</i>, XPointer <i>client_data</i>);</p>
<p>void XRemoveConnectionWatch(Display *<i>display</i>, XConnectionWatchProc <i>procedure</i>, XPointer <i>client_data</i>);</p>
<p>void XProcessInternalConnection(Display *<i>display</i>, int <i>fd</i>);</p>
<p>Status XInternalConnectionNumbers(Display *<i>display</i>, int **<i>fd_return</i>, int *<i>count_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>client_data</i></dt> 
<dd>Specifies the additional client data.</dd> 
<dt><i>count_return</i></dt> 
<dd>Returns the number of file descriptors.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>fd</i></dt> 
<dd>Specifies the file descriptor.</dd> 
<dt><i>fd_return</i></dt> 
<dd>Returns the file descriptors.</dd> 
<dt><i>procedure</i></dt> 
<dd>Specifies the procedure to be called.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XAddConnectionWatch</b> function registers a procedure to be called each time Xlib opens or closes an internal connection for the specified display. The procedure is passed the display, the specified client_data, the file descriptor for the connection, a Boolean indicating whether the connection is being opened or closed, and a pointer to a location for private watch data. If opening is <b>True</b>, the procedure can store a pointer to private data in the location pointed to by watch_data; when the procedure is later called for this same connection and opening is <b>False</b>, the location pointed to by watch_data will hold this same private data pointer.</p>
<p>This function can be called at any time after a display is opened. If internal connections already exist, the registered procedure will immediately be called for each of them, before <b>XAddConnectionWatch</b> returns. <b>XAddConnectionWatch</b> returns a nonzero status if the procedure is successfully registered; otherwise, it returns zero.</p>
<p>The registered procedure should not call any Xlib functions. If the procedure directly or indirectly causes the state of internal connections or watch procedures to change, the result is not defined. If Xlib has been initialized for threads, the procedure is called with the display locked and the result of a call by the procedure to any Xlib function that locks the display is not defined unless the executing thread has externally locked the display using <b>XLockDisplay</b>.</p>
<p>The <b>XRemoveConnectionWatch</b> function removes a previously registered connection watch procedure. The client_data must match the client_data used when the procedure was initially registered.</p>

<p>The <b>XProcessInternalConnection</b> function processes input available on an internal connection. This function should be called for an internal connection only after an operating system facility (for example, <b>select</b> or <b>poll</b>) has indicated that input is available; otherwise, the effect is not defined.</p>
<p>The <b>XInternalConnectionNumbers</b> function returns a list of the file descriptors for all internal connections currently open for the specified display. When the allocated list is no longer needed, free it by using <b>XFree</b>. This functions returns a nonzero status if the list is successfully allocated; otherwise, it returns zero.</p> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
