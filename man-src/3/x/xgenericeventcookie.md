---
title: "xgenericeventcookie(3)"
name: "xgenericeventcookie"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgenericeventcookie/"
description: "XGetEventData, XFreeEventData, XGenericEventCookie – retrieve and free additional event data through cookies."
---

<p>XGetEventData, XFreeEventData, XGenericEventCookie – retrieve and free additional event data through cookies.</p> <h2>SYNTAX</h2>
<p>Bool XGetEventData(Display *<i>display</i>, XGenericEventCookie *<i>cookie</i>);</p>
<p>void XFreeEventData(Display *<i>display</i>, XGenericEventCookie *<i>cookie</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>cookie</i></dt> 
<dd>Specifies the cookie to free or retrieve the data for.  </dd>
</dl> <h2>STRUCTURES</h2>
<pre>typedef struct {
        int type;
        unsigned long serial;
        Bool send_event;
        Display *display;
        int extension;
        int evtype;
        unsigned int cookie;
        void *data;
} XGenericEventCookie;
</pre>
 <h2>DESCRIPTION</h2>
<p>Some extension <b>XGenericEvents</b> require additional memory to store information. For these events, the library returns a <b>XGenericEventCookie</b> with a token ('cookie') unique to this event. The <b>XGenericEventCookie</b>'s data pointer is undefined until <b>XGetEventData</b> is called.</p>
<p>The <b>XGetEventData</b> function retrieves this extra data for the given cookie. No round-trip to the server is required. If the cookie is invalid or the event is not an event handled by cookie handlers, <b>False</b> is returned. If <b>XGetEventData</b> returns <b>True</b>, the cookie's data pointer points to the memory containing the event information. A client must call <b>XFreeEventData</b> to free this memory. <b>XGetEventData</b> returns <b>False</b> for multiple calls for the same event cookie.</p>
<p>The <b>XFreeEventData</b> function frees the data associated with a cookie. A client must call <b>XFreeEventData</b> for each cookie claimed with <b>XGetEventData</b>.</p>
 <h2>EXAMPLE CODE</h2>
<pre>XEvent event;
XGenericEventCookie *cookie = &amp;ev;
XNextEvent(display, &amp;event);
if (XGetEventData(display, cookie)) {
    handle_cookie_event(cookie-&gt;data);
} else
    handle_event(&amp;event);
}
XFreeEventData(display, cookie);
</pre>
 <h2>NOTES</h2>
<p>A cookie is defined as unclaimed if it has been returned to the client through <b>XNextEvent</b> but its data has not been retrieved via <b>XGetEventData</b>. Subsequent calls to <b>XNextEvent</b> may free memory associated with unclaimed cookies. Multi-threaded X clients must ensure that <b>XGetEventData</b> is called before the next call to <b>XNextEvent</b>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xnextevent/">XNextEvent</a></b>(3), <br/> <i>Xlib - C Language X Interface</i></p>
