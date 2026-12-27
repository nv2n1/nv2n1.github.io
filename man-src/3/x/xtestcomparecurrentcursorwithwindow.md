---
title: "XTestCompareCurrentCursorWithWindow(3)"
name: "xtestcomparecurrentcursorwithwindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtestcomparecurrentcursorwithwindow/"
description: "XTestQueryExtension, XTestCompareCursorWithWindow, XTestCompareCurrentCursorWithWindow, XTestFakeKeyEvent, XTestFakeButtonEvent, XTestFakeMotionEvent, XTestFakeRelativeMotionEvent, XTestGrabControl, XTestSetGContextOfGC, XTestSetVisualIDOfVisual, XTestDiscard – XTest extension functions"
---

<p>XTestQueryExtension, XTestCompareCursorWithWindow, XTestCompareCurrentCursorWithWindow, XTestFakeKeyEvent, XTestFakeButtonEvent, XTestFakeMotionEvent, XTestFakeRelativeMotionEvent, XTestGrabControl, XTestSetGContextOfGC, XTestSetVisualIDOfVisual, XTestDiscard - XTest extension functions</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXtst  [ library ... ]
#include &lt;X11/extensions/XTest.h&gt;
Bool XTestQueryExtension(display, event_base_return, error_base_return, major_version_return, minor_version_return);
 Display *display;
 int *event_base_return;
 int *error_base_return;
 int *major_version_return;
 int *minor_version_return;
Bool XTestCompareCursorWithWindow(display, window, cursor);
 Display *display;
 Window window;
 Cursor cursor;
Bool XTestCompareCurrentCursorWithWindow(display, window);
 Display *display;
 Window window;
int XTestFakeKeyEvent(display, keycode, is_press, delay);
 Display *display;
 unsigned int keycode;
 Bool is_press;
 unsigned long delay;
int XTestFakeButtonEvent(display, button, is_press, delay);
 Display *display;
 unsigned int button;
 Bool is_press;
 unsigned long delay;
int XTestFakeMotionEvent(display, screen_number, x, y, delay);
 Display *display;
 int screen_number;
 int x, y;
 unsigned long delay;
int XTestFakeRelativeMotionEvent(display, screen_number, x, y, delay);
 Display *display;
 int screen_number;
 int x, y;
 unsigned long delay;
int XTestGrabControl(display, impervious);
 Display *display;
 Bool impervious;
void XTestSetGContextOfGC(gc, gid);
 GC gc;
 GContext gid;
void XTestSetVisualIDOfVisual(visual, visualid);
 Visual *visual;
 VisualID visualid;
Status XTestDiscard(display);
 Display *display;</code></pre><h2>DESCRIPTION</h2>
<p>This extension is a minimal set of client and server extensions required to completely test the X11 server with no user intervention. This extension is not intended to support general journaling and playback of user actions.</p>
<p>The functions provided by this extension fall into two groups:</p>
<p><b>Client Operations</b></p>
<p>These routines manipulate otherwise hidden client-side behavior. The actual implementation will depend on the details of the actual language binding and what degree of request buffering, GContext caching, and so on, is provided. In the C binding, routines are provided to access the internals of two opaque data structures — GCs and Visuals — and to discard any requests pending within the output buffer of a connection. The exact details can be expected to differ for other language bindings.</p>
<p><b>Server Requests</b></p>
<p>The first of these requests is similar to that provided in most extensions: it allows a client to specify a major and minor version number to the server and for the server to respond with major and minor versions of its own. The remaining two requests allow the following:</p>
<p>•Access to an otherwise <i>write-only</i> server resource: the cursor associated with a given window</p>

<p>•Perhaps most importantly, limited synthesis of input device events, almost as if a cooperative user had moved the pointing device or pressed a key or button.</p> <p>All XTEST extension functions and procedures, and all manifest constants and macros, will start with the string <i>XTest</i>. All operations are classified as server/client (Server) or client-only (Client).</p>
<p><b>XTestQueryExtension</b> returns True if the specified display supports the XTEST extension, else False. If the extension is supported, *event_base would be set to the event number for the first event for this extension and *error_base would be set to the error number for the first error for this extension. As no errors or events are defined for this version of the extension, the values returned here are not defined (nor useful). If the extension is supported, *major_version and *minor_version are set to the major and minor version numbers of the extension supported by the display. Otherwise, none of the arguments are set.</p>
<p>If the extension is supported, <b>XTestCompareCursorWithWindow</b> performs a comparison of the cursor whose ID is specified by cursor (which may be <b>None</b>) with the cursor of the window specified by window returning True if they are the same and False otherwise. If the extension is not supported, then the request is ignored and zero is returned.</p>
<p>If the extension is supported, <b>XTestCompareCurrentCursorWithWindow</b> performs a comparison of the current cursor with the cursor of the specified window returning True if they are the same and False otherwise. If the extension is not supported, then the request is ignored and zero is returned.</p>
<p>If the extension is supported, <b>XTestFakeKeyEvent</b> requests the server to simulate either a <b>KeyPress</b> (if is_press is True) or a <b>KeyRelease</b> (if is_press is False) of the key with the specified keycode; otherwise, the request is ignored.</p>
<p>If the extension is supported, the simulated event will not be processed until delay milliseconds after the request is received (if delay is <b>CurrentTime</b>, then this is interpreted as no delay at all). No other requests from this client will be processed until this delay, if any, has expired and subsequent processing of the simulated event has been completed.</p>
<p>If the extension is supported, <b>XTestFakeButtonEvent</b> requests the server to simulate either a <b>ButtonPress</b> (if is_press is True) or a <b>ButtonRelease</b> (if is_press is False) of the logical button numbered by the specified button; otherwise, the request is ignored.</p>
<p>If the extension is supported, the simulated event will not be processed until delay milliseconds after the request is received (if delay is <b>CurrentTime</b>, then this is interpreted as no delay at all). No other requests from this client will be processed until this delay, if any, has expired and subsequent processing of the simulated event has been completed.</p>
<p>If the extension is supported, <b>XTestFakeMotionEvent</b> requests the server to simulate a movement of the pointer to the specified position (x, y) on the root window of screen_number; otherwise, the request is ignored. If screen_number is -1, the current screen (that the pointer is on) is used.</p>
<p>If the extension is supported, the simulated event will not be processed until delay milliseconds after the request is received (if delay is <b>CurrentTime</b>, then this is interpreted as no delay at all). No other requests from this client will be processed until this delay, if any, has expired and subsequent processing of the simulated event has been completed.</p>
<p>If the extension is supported, <b>XTestFakeRelativeMotionEvent</b> requests the server to simulate a movement of the pointer by the specified offsets (x, y) relative to the current pointer position on screen_number; otherwise, the request is ignored. If screen_number is -1, the current screen (that the pointer is on) is used.</p>
<p>If the extension is supported, the simulated event will not be processed until delay milliseconds after the request is received (if delay is <b>CurrentTime</b>, then this is interpreted as no delay at all). No other requests from this client will be processed until this delay, if any, has expired and subsequent processing of the simulated event has been completed.</p>
<p>If impervious is True, then the executing client becomes impervious to server grabs. If impervious is False, then the executing client returns to the normal state of being susceptible to server grabs.</p>
<p><b>XTestSetGContextOfGC</b> sets the GContext within the opaque datatype referenced by gc to be that specified by gid.</p>
<p><b>XTestSetVisualIDOfVisual</b> sets the VisualID within the opaque datatype referenced by visual to be that specified by visualid.</p>
<p><b>XTestDiscard</b> discards any requests within the output buffer for the specified display. It returns True if any requests were discarded; otherwise, it returns False.</p> <h2>RETURN VALUES</h2>
<p>All routines that have return type Status will return nonzero for success and zero for failure. Even if the XTEST extension is supported, the server may withdraw such facilities arbitrarily; in which case they will subsequently return zero.</p> <h2>AUTHOR</h2>
<p><b>Kieron Drake</b> <br/> UniSoft Ltd.</p>
<p>Author.</p>
