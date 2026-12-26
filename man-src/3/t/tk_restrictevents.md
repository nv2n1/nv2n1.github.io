---
title: "tk_restrictevents(3)"
name: "tk_restrictevents"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_restrictevents/"
description: "Tk_RestrictEvents – filter and selectively delay X events"
---

<p>Tk_RestrictEvents – filter and selectively delay X events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_RestrictProc *
Tk_RestrictEvents(proc, arg, prevArgPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_RestrictProc <i>*proc</i> (in)</dt> 
<dd>Predicate procedure to call to filter incoming X events. NULL means do not restrict events at all.</dd> 
<dt>ClientData <i>arg</i> (in)</dt> 
<dd>Arbitrary argument to pass to <i>proc</i>.</dd> 
<dt>ClientData <i>*prevArgPtr</i> (out)</dt> 
<dd>Pointer to place to save argument to previous restrict procedure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure is useful in certain situations where applications are only prepared to receive certain X events. After <b>Tk_RestrictEvents</b> is called, <b>Tcl_DoOneEvent</b> (and hence <b>Tk_MainLoop</b>) will filter X input events through <i>proc</i>. <i>Proc</i> indicates whether a given event is to be processed immediately, deferred until some later time (e.g. when the event restriction is lifted), or discarded. <i>Proc</i> is a procedure with arguments and result that match the type <b>Tk_RestrictProc</b>:</p> <pre>typedef Tk_RestrictAction <b>Tk_RestrictProc</b>(
        ClientData <i>arg</i>,
        XEvent *<i>eventPtr</i>);</pre><p>The <i>arg</i> argument is a copy of the <i>arg</i> passed to <b>Tk_RestrictEvents</b>; it may be used to provide <i>proc</i> with information it needs to filter events. The <i>eventPtr</i> points to an event under consideration. <i>Proc</i> returns a restrict action (enumerated type <b>Tk_RestrictAction</b>) that indicates what <b>Tcl_DoOneEvent</b> should do with the event. If the return value is <b>TK_PROCESS_EVENT</b>, then the event will be handled immediately. If the return value is <b>TK_DEFER_EVENT</b>, then the event will be left on the event queue for later processing. If the return value is <b>TK_DISCARD_EVENT</b>, then the event will be removed from the event queue and discarded without being processed.</p><p><b>Tk_RestrictEvents</b> uses its return value and <i>prevArgPtr</i> to return information about the current event restriction procedure (a NULL return value means there are currently no restrictions). These values may be used to restore the previous restriction state when there is no longer any need for the current restriction.</p>
<p>There are very few places where <b>Tk_RestrictEvents</b> is needed. In most cases, the best way to restrict events is by changing the bindings with the <b>bind</b> Tcl command or by calling <b>Tk_CreateEventHandler</b> and <b>Tk_DeleteEventHandler</b> from C. The main place where <b>Tk_RestrictEvents</b> must be used is when performing synchronous actions (for example, if you need to wait for a particular event to occur on a particular window but you do not want to invoke any handlers for any other events). The “obvious” solution in these situations is to call <b>XNextEvent</b> or <b>XWindowEvent</b>, but these procedures cannot be used because Tk keeps its own event queue that is separate from the X event queue. Instead, call <b>Tk_RestrictEvents</b> to set up a filter, then call <b>Tcl_DoOneEvent</b> to retrieve the desired event(s).</p> <h2>KEYWORDS</h2>
<p>delay, event, filter, restriction</p>
