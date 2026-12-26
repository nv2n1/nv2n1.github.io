---
title: "xunlockdisplay(3)"
name: "xunlockdisplay"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xunlockdisplay/"
description: "XInitThreads, XLockDisplay, XUnlockDisplay – multi-threading support"
---

<p>XInitThreads, XLockDisplay, XUnlockDisplay – multi-threading support</p> <h2>SYNTAX</h2>
<p>Status XInitThreads(void);</p>
<p>Status XFreeThreads(void);</p>
<p>void XLockDisplay(Display *<i>display</i>);</p>
<p>void XUnlockDisplay(Display *<i>display</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XInitThreads</b> function initializes Xlib support for concurrent threads. This function must be the first Xlib function a multi-threaded program calls, and it must complete before any other Xlib call is made. This function returns a nonzero status if initialization was successful; otherwise, it returns zero. On systems that do not support threads, this function always returns zero.</p>
<p>It is only necessary to call this function if multiple threads might use Xlib concurrently. If all calls to Xlib functions are protected by some other access mechanism (for example, a mutual exclusion lock in a toolkit or through explicit client programming), Xlib thread initialization is not required. It is recommended that single-threaded programs not call this function.</p>
<p>The <b>XFreeThreads</b> function frees the memory allocated by <b>XInitThreads</b>.</p>
<p>The <b>XLockDisplay</b> function locks out all other threads from using the specified display. Other threads attempting to use the display will block until the display is unlocked by this thread. Nested calls to <b>XLockDisplay</b> work correctly; the display will not actually be unlocked until <b>XUnlockDisplay</b> has been called the same number of times as <b>XLockDisplay</b>. This function has no effect unless Xlib was successfully initialized for threads using <b>XInitThreads</b>.</p>
<p>The <b>XUnlockDisplay</b> function allows other threads to use the specified display again. Any threads that have blocked on the display are allowed to continue. Nested locking works correctly; if <b>XLockDisplay</b> has been called multiple times by a thread, then <b>XUnlockDisplay</b> must be called an equal number of times before the display is actually unlocked. This function has no effect unless Xlib was successfully initialized for threads using <b>XInitThreads</b>.</p> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
