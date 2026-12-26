---
title: "xcrossingevent(3)"
name: "xcrossingevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcrossingevent/"
description: "XCrossingEvent – EnterNotify and LeaveNotify event structure"
---

<p>XCrossingEvent – EnterNotify and LeaveNotify event structure</p> <h2>STRUCTURES</h2>
<p>The structure for <b>EnterNotify</b> and <b>LeaveNotify</b> events contains:</p>

<pre>typedef struct {
        int type;       /* EnterNotify or LeaveNotify */
        unsigned long serial;   /* # of last request processed by server */
        Bool send_event;        /* true if this came from a SendEvent request */
        Display *display;       /* Display the event was read from */
        Window window;  /* “event” window reported relative to */
        Window root;    /* root window that the event occurred on */
        Window subwindow;       /* child window */
        Time time;      /* milliseconds */
        int x, y;       /* pointer x, y coordinates in event window */
        int x_root, y_root;     /* coordinates relative to root */
        int mode;       /* NotifyNormal, NotifyGrab, NotifyUngrab */
        int detail;
                /*
                * NotifyAncestor, NotifyVirtual, NotifyInferior,
                * NotifyNonlinear,NotifyNonlinearVirtual
                */
        Bool same_screen;       /* same screen flag */
        Bool focus;     /* boolean focus */
        unsigned int state;     /* key or button mask */
} XCrossingEvent;
typedef XCrossingEvent XEnterWindowEvent;
typedef XCrossingEvent XLeaveWindowEvent;
</pre>
<p>When you receive these events, the structure members are set as follows.</p>
<p>The type member is set to the event type constant name that uniquely identifies it. For example, when the X server reports a <b>GraphicsExpose</b> event to a client application, it sends an <b>XGraphicsExposeEvent</b> structure with the type member set to <b>GraphicsExpose</b>. The display member is set to a pointer to the display the event was read on. The send_event member is set to <b>True</b> if the event came from a <b>SendEvent</b> protocol request. The serial member is set from the serial number reported in the protocol but expanded from the 16-bit least-significant bits to a full 32-bit value. The window member is set to the window that is most useful to toolkit dispatchers.</p>
<p>The window member is set to the window on which the <b>EnterNotify</b> or <b>LeaveNotify</b> event was generated and is referred to as the event window. This is the window used by the X server to report the event, and is relative to the root window on which the event occurred. The root member is set to the root window of the screen on which the event occurred.</p>
<p>For a <b>LeaveNotify</b> event, if a child of the event window contains the initial position of the pointer, the subwindow component is set to that child. Otherwise, the X server sets the subwindow member to <b>None</b>. For an <b>EnterNotify</b> event, if a child of the event window contains the final pointer position, the subwindow component is set to that child or <b>None</b>.</p>
<p>The time member is set to the time when the event was generated and is expressed in milliseconds. The x and y members are set to the coordinates of the pointer position in the event window. This position is always the pointer's final position, not its initial position. If the event window is on the same screen as the root window, x and y are the pointer coordinates relative to the event window's origin. Otherwise, x and y are set to zero. The x_root and y_root members are set to the pointer's coordinates relative to the root window's origin at the time of the event.</p>
<p>The same_screen member is set to indicate whether the event window is on the same screen as the root window and can be either <b>True</b> or <b>False</b>. If <b>True</b>, the event and root windows are on the same screen. If <b>False</b>, the event and root windows are not on the same screen.</p>
<p>The focus member is set to indicate whether the event window is the focus window or an inferior of the focus window. The X server can set this member to either <b>True</b> or <b>False</b>. If <b>True</b>, the event window is the focus window or an inferior of the focus window. If <b>False</b>, the event window is not the focus window or an inferior of the focus window.</p>
<p>The state member is set to indicate the state of the pointer buttons and modifier keys just prior to the event. The X server can set this member to the bitwise inclusive OR of one or more of the button or modifier key masks: <b>Button1Mask</b>, <b>Button2Mask</b>, <b>Button3Mask</b>, <b>Button4Mask</b>, <b>Button5Mask</b>, <b>ShiftMask</b>, <b>LockMask</b>, <b>ControlMask</b>, <b>Mod1Mask</b>, <b>Mod2Mask</b>, <b>Mod3Mask</b>, <b>Mod4Mask</b>, <b>Mod5Mask</b>.</p>
<p>The mode member is set to indicate whether the events are normal events, pseudo-motion events when a grab activates, or pseudo-motion events when a grab deactivates. The X server can set this member to <b>NotifyNormal</b>, <b>NotifyGrab</b>, or <b>NotifyUngrab</b>.</p>
<p>The detail member is set to indicate the notify detail and can be <b>NotifyAncestor</b>, <b>NotifyVirtual</b>, <b>NotifyInferior</b>, <b>NotifyNonlinear</b>, or <b>NotifyNonlinearVirtual</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xanyevent/">XAnyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xbuttonevent/">XButtonEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindowevent/">XCreateWindowEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcirculateevent/">XCirculateEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcirculaterequestevent/">XCirculateRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xcolormapevent/">XColormapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xconfigureevent/">XConfigureEvent</a></b>(3), <b><a href="/docs/linux/man/3-xconfigurerequestevent/">XConfigureRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xdestroywindowevent/">XDestroyWindowEvent</a></b>(3), <b><a href="/docs/linux/man/3-xerrorevent/">XErrorEvent</a></b>(3), <b><a href="/docs/linux/man/3-xexposeevent/">XExposeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xfocuschangeevent/">XFocusChangeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xgraphicsexposeevent/">XGraphicsExposeEvent</a></b>(3), <b><a href="/docs/linux/man/3-xgravityevent/">XGravityEvent</a></b>(3), <b><a href="/docs/linux/man/3-xkeymapevent/">XKeymapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xmapevent/">XMapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xmaprequestevent/">XMapRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xpropertyevent/">XPropertyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xreparentevent/">XReparentEvent</a></b>(3), <b><a href="/docs/linux/man/3-xresizerequestevent/">XResizeRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionclearevent/">XSelectionClearEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionevent/">XSelectionEvent</a></b>(3), <b><a href="/docs/linux/man/3-xselectionrequestevent/">XSelectionRequestEvent</a></b>(3), <b><a href="/docs/linux/man/3-xunmapevent/">XUnmapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xvisibilityevent/">XVisibilityEvent</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
