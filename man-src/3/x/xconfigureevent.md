---
title: "xconfigureevent(3)"
name: "xconfigureevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xconfigureevent/"
description: "XConfigureEvent – ConfigureNotify event structure"
---

<p>XConfigureEvent – ConfigureNotify event structure</p> <h2>STRUCTURES</h2>
<p>The structure for <b>ConfigureNotify</b> events contains:</p>

<pre>typedef struct {
        int type;       /* ConfigureNotify */
        unsigned long serial;   /* # of last request processed by server */
        Bool send_event;        /* true if this came from a SendEvent request */
        Display *display;       /* Display the event was read from */
        Window event;
        Window window;
        int x, y;
        int width, height;
        int border_width;
        Window above;
        Bool override_redirect;
} XConfigureEvent;
</pre>
<p>When you receive this event, the structure members are set as follows.</p>
<p>The type member is set to the event type constant name that uniquely identifies it. For example, when the X server reports a <b>GraphicsExpose</b> event to a client application, it sends an <b>XGraphicsExposeEvent</b> structure with the type member set to <b>GraphicsExpose</b>. The display member is set to a pointer to the display the event was read on. The send_event member is set to <b>True</b> if the event came from a <b>SendEvent</b> protocol request. The serial member is set from the serial number reported in the protocol but expanded from the 16-bit least-significant bits to a full 32-bit value. The window member is set to the window that is most useful to toolkit dispatchers.</p>
<p>The event member is set either to the reconfigured window or to its parent, depending on whether <b>StructureNotify</b> or <b>SubstructureNotify</b> was selected. The window member is set to the window whose size, position, border, and/or stacking order was changed.</p>
<p>The x and y members are set to the coordinates relative to the parent window's origin and indicate the position of the upper-left outside corner of the window. The width and height members are set to the inside size of the window, not including the border. The border_width member is set to the width of the window's border, in pixels.</p>
<p>The above member is set to the sibling window and is used for stacking operations. If the X server sets this member to <b>None</b>, the window whose state was changed is on the bottom of the stack with respect to sibling windows. However, if this member is set to a sibling window, the window whose state was changed is placed on top of this sibling window.</p>
<p>The override_redirect member is set to the override-redirect attribute of the window. Window manager clients normally should ignore this window if the override_redirect member is <b>True</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xanyevent/">XAnyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xbuttonevent/">XButtonEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindowevent/">XCreateWindowEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcirculateevent/">XCirculateEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcirculaterequestevent/">XCirculateRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcolormapevent/">XColormapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xconfigurerequestevent/">XConfigureRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcrossingevent/">XCrossingEvent</a></b>(3), <b><a href="/docs/linux/man/3-xdestroywindowevent/">XDestroyWindowEvent</a></b>(3), <b><a href="/docs/linux/man/3-xerrorevent/">XErrorEvent</a></b>(3), <b><a href="/docs/linux/man/3-xexposeevent/">XExposeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xfocuschangeevent/">XFocusChangeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xgraphicsexposeevent/">XGraphicsExposeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xgravityevent/">XGravityEvent</a></b>(3), <b><a href="/docs/linux/man/3-xkeymapevent/">XKeymapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xmapevent/">XMapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xmaprequestevent/">XMapRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xpropertyevent/">XPropertyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xreparentevent/">XReparentEvent</a></b>(3), <b><a href="/docs/linux/man/3-xresizerequestevent/">XResizeRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionclearevent/">XSelectionClearEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionevent/">XSelectionEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionrequestevent/">XSelectionRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xunmapevent/">XUnmapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xvisibilityevent/">XVisibilityEvent</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
