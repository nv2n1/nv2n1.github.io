---
title: "xgraphicsexposeevent(3)"
name: "xgraphicsexposeevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgraphicsexposeevent/"
description: "XGraphicsExposeEvent, XNoExposeEvent – GraphicsExpose and NoExpose event structures"
---

<p>XGraphicsExposeEvent, XNoExposeEvent – GraphicsExpose and NoExpose event structures</p> <h2>STRUCTURES</h2>
<p>The structures for <b>GraphicsExpose</b> and <b>NoExpose</b> events contain:</p>

<pre>typedef struct {
        int type;       /* GraphicsExpose */
        unsigned long serial;   /* # of last request processed by server */
        Bool send_event;        /* true if this came from a SendEvent request */
        Display *display;       /* Display the event was read from */
        Drawable drawable;
        int x, y;
        int width, height;
        int count;      /* if nonzero, at least this many more */
        int major_code; /* core is CopyArea or CopyPlane */
        int minor_code; /* not defined in the core */
} XGraphicsExposeEvent;
</pre>

<pre>typedef struct {
        int type;       /* NoExpose */
        unsigned long serial;   /* # of last request processed by server */
        Bool send_event;        /* true if this came from a SendEvent request */
        Display *display;       /* Display the event was read from */
        Drawable drawable;
        int major_code; /* core is CopyArea or CopyPlane */
        int minor_code; /* not defined in the core */
} XNoExposeEvent;
</pre>
<p>When you receive these events, their structure members are set as follows.</p>
<p>The type member is set to the event type constant name that uniquely identifies it. For example, when the X server reports a <b>GraphicsExpose</b> event to a client application, it sends an <b>XGraphicsExposeEvent</b> structure with the type member set to <b>GraphicsExpose</b>. The display member is set to a pointer to the display the event was read on. The send_event member is set to <b>True</b> if the event came from a <b>SendEvent</b> protocol request. The serial member is set from the serial number reported in the protocol but expanded from the 16-bit least-significant bits to a full 32-bit value. The window member is set to the window that is most useful to toolkit dispatchers.</p>
<p>Both structures have these common members: drawable, major_code, and minor_code. The drawable member is set to the drawable of the destination region on which the graphics request was to be performed. The major_code member is set to the graphics request initiated by the client and can be either <b>X_CopyArea</b> or <b>X_CopyPlane</b>. If it is <b>X_CopyArea</b>, a call to <b>XCopyArea</b> initiated the request. If it is <b>X_CopyPlane</b>, a call to <b>XCopyPlane</b> initiated the request. These constants are defined in <b>X11/Xproto.h</b>. The minor_code member, like the major_code member, indicates which graphics request was initiated by the client. However, the minor_code member is not defined by the core X protocol and will be zero in these cases, although it may be used by an extension.</p>
<p>The <b>XGraphicsExposeEvent</b> structure has these additional members: x, y, width, height, and count. The x and y members are set to the coordinates relative to the drawable's origin and indicate the upper-left corner of the rectangle. The width and height members are set to the size (extent) of the rectangle. The count member is set to the number of <b>GraphicsExpose</b> events to follow. If count is zero, no more <b>GraphicsExpose</b> events follow for this window. However, if count is nonzero, at least that number of <b>GraphicsExpose</b> events (and possibly more) are to follow for this window.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xanyevent/">XAnyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xbuttonevent/">XButtonEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindowevent/">XCreateWindowEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcirculateevent/">XCirculateEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcirculaterequestevent/">XCirculateRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcolormapevent/">XColormapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xconfigureevent/">XConfigureEvent</a></b>(3), <b><a href="/docs/linux/man/3-xconfigurerequestevent/">XConfigureRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcopyarea/">XCopyArea</a></b>(3), <b><a href="/docs/linux/man/3-xcrossingevent/">XCrossingEvent</a></b>(3), <b><a href="/docs/linux/man/3-xdestroywindowevent/">XDestroyWindowEvent</a></b>(3), <b><a href="/docs/linux/man/3-xerrorevent/">XErrorEvent</a></b>(3), <b><a href="/docs/linux/man/3-xexposeevent/">XExposeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xfocuschangeevent/">XFocusChangeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xgravityevent/">XGravityEvent</a></b>(3), <b><a href="/docs/linux/man/3-xkeymapevent/">XKeymapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xmapevent/">XMapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xmaprequestevent/">XMapRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xpropertyevent/">XPropertyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xreparentevent/">XReparentEvent</a></b>(3), <b><a href="/docs/linux/man/3-xresizerequestevent/">XResizeRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionclearevent/">XSelectionClearEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionevent/">XSelectionEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionrequestevent/">XSelectionRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xunmapevent/">XUnmapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xvisibilityevent/">XVisibilityEvent</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
