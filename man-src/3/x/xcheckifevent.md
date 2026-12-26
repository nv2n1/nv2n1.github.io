---
title: "xcheckifevent(3)"
name: "xcheckifevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcheckifevent/"
description: "XIfEvent, XCheckIfEvent, XPeekIfEvent – check the event queue with a predicate procedure"
---

<p>XIfEvent, XCheckIfEvent, XPeekIfEvent – check the event queue with a predicate procedure</p> <h2>SYNTAX</h2>
<p>int XIfEvent(Display *<i>display</i>, XEvent *<i>event_return</i>, Bool (*<i>predicate</i>)(), XPointer <i>arg</i>);</p>
<p>Bool XCheckIfEvent(Display *<i>display</i>, XEvent *<i>event_return</i>, Bool (*<i>predicate</i>)(), XPointer <i>arg</i>);</p>
<p>int XPeekIfEvent(Display *<i>display</i>, XEvent *<i>event_return</i>, Bool (*<i>predicate</i>)(), XPointer <i>arg</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>arg</i></dt> 
<dd>Specifies the user-supplied argument that will be passed to the predicate procedure.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>event_return</i></dt> 
<dd>Returns either a copy of or the matched event's associated structure.</dd> 
<dt><i>predicate</i></dt> 
<dd>Specifies the procedure that is to be called to determine if the next event in the queue matches what you want.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XIfEvent</b> function completes only when the specified predicate procedure returns <b>True</b> for an event, which indicates an event in the queue matches. <b>XIfEvent</b> flushes the output buffer if it blocks waiting for additional events. <b>XIfEvent</b> removes the matching event from the queue and copies the structure into the client-supplied <b>XEvent</b> structure.</p>
<p>When the predicate procedure finds a match, <b>XCheckIfEvent</b> copies the matched event into the client-supplied <b>XEvent</b> structure and returns <b>True</b>. (This event is removed from the queue.) If the predicate procedure finds no match, <b>XCheckIfEvent</b> returns <b>False</b>, and the output buffer will have been flushed. All earlier events stored in the queue are not discarded.</p>
<p>The <b>XPeekIfEvent</b> function returns only when the specified predicate procedure returns <b>True</b> for an event. After the predicate procedure finds a match, <b>XPeekIfEvent</b> copies the matched event into the client-supplied <b>XEvent</b> structure without removing the event from the queue. <b>XPeekIfEvent</b> flushes the output buffer if it blocks waiting for additional events.</p>
<p>Each of these functions requires you to pass a predicate procedure that determines if an event matches what you want. Your predicate procedure must decide if the event is useful without calling any Xlib functions. If the predicate directly or indirectly causes the state of the event queue to change, the result is not defined. If Xlib has been initialized for threads, the predicate is called with the display locked and the result of a call by the predicate to any Xlib function that locks the display is not defined unless the caller has first called <b>XLockDisplay</b>.</p>
<p>The predicate procedure and its associated arguments are:</p>
<p>Bool (*<i>predicate</i>)(Display *<i>display</i>, XEvent *<i>event</i>, XPointer <i>arg</i>)</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>event</i></dt> 
<dd>Specifies the <b>XEvent</b> structure.</dd> 
<dt><i>arg</i></dt> 
<dd>Specifies the argument passed in from the <b>XIfEvent</b>, <b>XCheckIfEvent</b>, or <b>XPeekIfEvent</b> function.</dd>
</dl>
<p>The predicate procedure is called once for each event in the queue until it finds a match. After finding a match, the predicate procedure must return <b>True</b>. If it did not find a match, it must return <b>False</b>.</p>
<p>Note that the predicate procedure is called with the display locked, and thus is not allowed to call any function that would take the display lock again.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xanyevent/">XAnyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xnextevent/">XNextEvent</a></b>(3), <b><a href="/docs/linux/man/3-xputbackevent/">XPutBackEvent</a></b>(3) <b><a href="/docs/linux/man/3-xsendevent/">XSendEvent</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
