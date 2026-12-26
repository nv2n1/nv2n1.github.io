---
title: "xvisibilityevent(3)"
name: "xvisibilityevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvisibilityevent/"
description: "XVisibilityEvent – VisibilityNotify event structure"
---

<p>XVisibilityEvent – VisibilityNotify event structure</p> <h2>STRUCTURES</h2>
<p>The structure for <b>VisibilityNotify</b> events contains:</p>

<pre>typedef struct {
        int type;       /* VisibilityNotify */
        unsigned long serial;   /* # of last request processed by server */
        Bool send_event;        /* true if this came from a SendEvent request */
        Display *display;       /* Display the event was read from */
        Window window;
        int state;
} XVisibilityEvent;
</pre>
<p>When you receive this event, the structure members are set as follows.</p>
<p>The type member is set to the event type constant name that uniquely identifies it. For example, when the X server reports a <b>GraphicsExpose</b> event to a client application, it sends an <b>XGraphicsExposeEvent</b> structure with the type member set to <b>GraphicsExpose</b>. The display member is set to a pointer to the display the event was read on. The send_event member is set to <b>True</b> if the event came from a <b>SendEvent</b> protocol request. The serial member is set from the serial number reported in the protocol but expanded from the 16-bit least-significant bits to a full 32-bit value. The window member is set to the window that is most useful to toolkit dispatchers.</p>
<p>The window member is set to the window whose visibility state changes. The state member is set to the state of the window's visibility and can be <b>VisibilityUnobscured</b>, <b>VisibilityPartiallyObscured</b>, or <b>VisibilityFullyObscured</b>. The X server ignores all of a window's subwindows when determining the visibility state of the window and processes <b>VisibilityNotify</b> events according to the following:</p>
<ul> <li>When the window changes state from partially obscured, fully obscured, or not viewable to viewable and completely unobscured, the X server generates the event with the state member of the <b>XVisibilityEvent</b> structure set to <b>VisibilityUnobscured</b>.</li> <li>When the window changes state from viewable and completely unobscured or not viewable to viewable and partially obscured, the X server generates the event with the state member of the <b>XVisibilityEvent</b> structure set to <b>VisibilityPartiallyObscured</b>.</li> <li>When the window changes state from viewable and completely unobscured, viewable and partially obscured, or not viewable to viewable and fully obscured, the X server generates the event with the state member of the <b>XVisibilityEvent</b> structure set to <b>VisibilityFullyObscured</b>.</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xanyevent/">XAnyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xbuttonevent/">XButtonEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindowevent/">XCreateWindowEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcirculateevent/">XCirculateEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcirculaterequestevent/">XCirculateRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcolormapevent/">XColormapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xconfigureevent/">XConfigureEvent</a></b>(3), <b><a href="/docs/linux/man/3-xconfigurerequestevent/">XConfigureRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcrossingevent/">XCrossingEvent</a></b>(3), <b><a href="/docs/linux/man/3-xdestroywindowevent/">XDestroyWindowEvent</a></b>(3), <b><a href="/docs/linux/man/3-xerrorevent/">XErrorEvent</a></b>(3), <b><a href="/docs/linux/man/3-xexposeevent/">XExposeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xfocuschangeevent/">XFocusChangeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xgraphicsexposeevent/">XGraphicsExposeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xgravityevent/">XGravityEvent</a></b>(3), <b><a href="/docs/linux/man/3-xkeymapevent/">XKeymapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xmapevent/">XMapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xmaprequestevent/">XMapRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xpropertyevent/">XPropertyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xreparentevent/">XReparentEvent</a></b>(3), <b><a href="/docs/linux/man/3-xresizerequestevent/">XResizeRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionclearevent/">XSelectionClearEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionevent/">XSelectionEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionrequestevent/">XSelectionRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xunmapevent/">XUnmapEvent</a></b>(3), <br/> <i>Xlib - C Language X Interface</i></p>
