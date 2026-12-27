---
title: "mouseinterval(3)"
name: "mouseinterval"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouseinterval/"
description: "has_mouse, getmouse, ungetmouse, mousemask, wenclose, mouse_trafo, wmouse_trafo, mouseinterval, mmask_t, MEVENT – get mouse events in ncurses"
---

<p><b>has_mouse</b>, <b>getmouse</b>, <b>ungetmouse</b>, <b>mousemask</b>, <b>wenclose</b>, <b>mouse_trafo</b>, <b>wmouse_trafo</b>, <b>mouseinterval</b>, <b>mmask_t</b>, <b>MEVENT</b> - get mouse events in <i>ncurses</i></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
/* data types */
typedef unsigned long mmask_t;
typedef struct {
    short id;       /* ID to distinguish multiple devices */
    int x, y, z;    /* event coordinates */
    mmask_t bstate; /* button state bits */
} MEVENT;
/* functions */
bool has_mouse(void);
mmask_t mousemask(mmask_t new-mask, mmask_t * old-mask);
int getmouse(MEVENT * event);
int ungetmouse(MEVENT * event);
bool wenclose(const WINDOW * win, int y, int x);
bool mouse_trafo(int * pY, int * pX, bool to-screen);
bool wmouse_trafo(const WINDOW * win,
      int * pY, int * pX, bool to-screen);
int mouseinterval(int erval);</code></pre><h2>DESCRIPTION</h2>
<p><i>ncurses</i> provides an interface to the mouse or other pointing device. An application can register its interest in such events; the library then exposes the availability of a mouse event via an <i>input character reading function</i>: this is <b>wgetch</b>(3NCURSES) in the non-wide character <i>curses</i> API and <b>wget_wch</b>(3NCURSES) in the wide character API. A queue distinct from that used for keyboard events accumulates the details of mouse events. The input character reading function reports the <b>KEY_MOUSE</b> key code when a mouse event is available for collection. A single mouse event queue serves all windows associated with the screen.</p>
<p>The <i>MEVENT</i> structure describes a mouse event. Its <i>y</i> and <i>x</i> coordinates are screen-, not window-, relative. The <i>bstate</i> member has exactly one bit set indicating the event type.</p>
<p><i>ncurses</i> ignores mouse events when input is in canonical (“cooked”) mode, and produces an error beep when they occur while the library simulates canonical mode in a window, as with <b>getstr</b>(3NCURSES) (wide-character API users: <b>get_wstr</b>(3NCURSES)), which expects a line feed to terminate its input loop.</p> <h3>has_mouse</h3>
<p>The terminal type or operating system interface must support the encoding of mouse events. <b>has_mouse</b> returns <b>TRUE</b> if <i>ncurses</i>'s mouse driver initialized successfully, and <b>FALSE</b> otherwise.</p> <h3>mousemask</h3>
<p>Use <b>mousemask</b> to select the varieties of mouse event your application wishes to receive. By default, <i>ncurses</i> reports no mouse events.</p>
<dl> 
<dt>•</dt> 
<dd>The function returns an updated copy of <i>new-mask</i> indicating which event types of interest are reportable by the terminal's mouse protocol.</dd>
<dd>If the screen is not initialized, or the terminal interface does not report mouse events, <b>mousemask</b> returns 0.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If <i>old-mask</i> is not a null pointer, <b>mousemask</b> stores the previous value of the screen's mouse event mask there.</dd>
</dl>
<p>As a side effect, setting a zero mouse mask may turn off the mouse cursor; setting a nonzero mask may turn it on. Whether this happens is device-dependent.</p> <h3>Mouse Events</h3>
<p>Several mouse event types may be selected; construct a mask by logically “or”-ing their values.</p>

<table> <tr style="border-bottom-style: double;"> <td><b>Name</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>BUTTON1_PRESSED</b></td> <td>mouse button 1 down</td> </tr> <tr> <td><b>BUTTON1_RELEASED</b></td> <td>mouse button 1 up</td> </tr> <tr> <td><b>BUTTON1_CLICKED</b></td> <td>mouse button 1 clicked</td> </tr> <tr> <td><b>BUTTON1_DOUBLE_CLICKED</b></td> <td>mouse button 1 double clicked</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>BUTTON1_TRIPLE_CLICKED</b></td> <td>mouse button 1 triple clicked</td> </tr> <tr> <td><b>BUTTON2_PRESSED</b></td> <td>mouse button 2 down</td> </tr> <tr> <td><b>BUTTON2_RELEASED</b></td> <td>mouse button 2 up</td> </tr> <tr> <td><b>BUTTON2_CLICKED</b></td> <td>mouse button 2 clicked</td> </tr> <tr> <td><b>BUTTON2_DOUBLE_CLICKED</b></td> <td>mouse button 2 double clicked</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>BUTTON2_TRIPLE_CLICKED</b></td> <td>mouse button 2 triple clicked</td> </tr> <tr> <td><b>BUTTON3_PRESSED</b></td> <td>mouse button 3 down</td> </tr> <tr> <td><b>BUTTON3_RELEASED</b></td> <td>mouse button 3 up</td> </tr> <tr> <td><b>BUTTON3_CLICKED</b></td> <td>mouse button 3 clicked</td> </tr> <tr> <td><b>BUTTON3_DOUBLE_CLICKED</b></td> <td>mouse button 3 double clicked</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>BUTTON3_TRIPLE_CLICKED</b></td> <td>mouse button 3 triple clicked</td> </tr> <tr> <td><b>BUTTON4_PRESSED</b></td> <td>mouse button 4 down</td> </tr> <tr> <td><b>BUTTON4_RELEASED</b></td> <td>mouse button 4 up</td> </tr> <tr> <td><b>BUTTON4_CLICKED</b></td> <td>mouse button 4 clicked</td> </tr> <tr> <td><b>BUTTON4_DOUBLE_CLICKED</b></td> <td>mouse button 4 double clicked</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>BUTTON4_TRIPLE_CLICKED</b></td> <td>mouse button 4 triple clicked</td> </tr> <tr> <td><b>BUTTON5_PRESSED</b></td> <td>mouse button 5 down</td> </tr> <tr> <td><b>BUTTON5_RELEASED</b></td> <td>mouse button 5 up</td> </tr> <tr> <td><b>BUTTON5_CLICKED</b></td> <td>mouse button 5 clicked</td> </tr> <tr> <td><b>BUTTON5_DOUBLE_CLICKED</b></td> <td>mouse button 5 double clicked</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>BUTTON5_TRIPLE_CLICKED</b></td> <td>mouse button 5 triple clicked</td> </tr> <tr> <td><b>BUTTON_SHIFT</b></td> <td>a shift key was down during button state change</td> </tr> <tr> <td><b>BUTTON_CTRL</b></td> <td>a control key was down during button state change</td> </tr> <tr> <td><b>BUTTON_ALT</b></td> <td>an alt key was down during button state change</td> </tr> <tr> <td><b>ALL_MOUSE_EVENTS</b></td> <td>report all button state changes</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>REPORT_MOUSE_POSITION</b></td> <td>report mouse movement</td> </tr>
</table> <h3>getmouse</h3>
<p>When a window is configured to report a non-empty set of event types, calling the input character reading function on that window may return <b>KEY_MOUSE</b> to indicate availability of an enqueued mouse event. To read the event data and remove it from the queue, call <b>getmouse</b>, which returns <b>OK</b> if a mouse event is visible in the given window and <b>ERR</b> otherwise. When <b>getmouse</b> returns <b>OK</b>, it deposits data describing the mouse event in the <i>event</i> pointer you supply. A subsequent <b>getmouse</b> call retrieves the next older event from the queue.</p> <h3>ungetmouse</h3>
<p><b>ungetmouse</b> behaves analogously to <b>ungetch</b>(3NCURSES). It pushes a <b>KEY_MOUSE</b> event onto the screen's input queue, and <i>event</i> onto the mouse event queue.</p> <h3>wenclose</h3>
<p><b>wenclose</b> returns <b>TRUE</b> if the pair of screen-relative coordinates (<i>y</i>, <i>x</i>) is enclosed by the given window <i>win</i>, and <b>FALSE</b> otherwise. If <i>win</i> is a pad, <b>wenclose</b> uses its most recent screen coordinates as specified in a <b>prefresh</b>(3NCURSES) or <b>pnoutrefresh</b>(3NCURSES) call.</p>
<p><b>wenclose</b> is useful for determining what subset of the screen's windows encloses the location of a mouse event; it is otherwise independent of the <i>ncurses</i> mouse API.</p> <h3>wmouse_trafo</h3>
<p><b>wmouse_trafo</b> transforms the given pair of coordinate pointers (<i>pY</i>, <i>pX</i>) from a <i>win</i>-relative basis to a screen-relative one or <i>vice versa</i>, as <i>to-screen</i> is <b>TRUE</b> or <b>FALSE</b>, respectively. <b>stdscr</b>-relative coordinates are not always identical to screen coordinates: <i>curses</i> supports reservation of screen lines at the top and/or bottom for other purposes; see <b>ripoffline</b>(3NCURSES) and <b>slk_init</b>(3NCURSES).</p>
<p>If <i>to-screen is</i> <b>TRUE</b> and the pointers (<i>pY</i>, <i>pX</i>) reference coordinates inside <i>win</i>, <i>ncurses</i> updates their values to <b>stdscr</b>-relative coordinates and returns <b>TRUE</b>. If either <i>pY</i> or <i>pX</i> is a null pointer, or (<i>pY</i>, <i>pX</i>) is not inside <i>win</i>, <b>wmouse_trafo</b> returns <b>FALSE</b>.</p>
<p>If <i>to-screen is</i> <b>FALSE</b> and the pointers (<i>pY</i>, <i>pX</i>) reference coordinates inside <b>stdscr</b>, <i>ncurses</i> updates their values to <i>win</i>-relative coordinates and returns <b>TRUE</b>. If either <i>pY</i> or <i>pX</i> is a null pointer, or (<i>pY</i>, <i>pX</i>) is not inside <b>stdscr</b>, <b>wmouse_trafo</b> returns <b>FALSE</b>.</p> <h3>mouse_trafo</h3>
<p><b>mouse_trafo</b> applies the <b>wmouse_trafo</b> translation to <b>stdscr</b>. If no screen lines are reserved by <b>ripoffline</b>(3NCURSES) or <b>slk_init</b>(3NCURSES), this is the identity transformation.</p> <h3>mouseinterval</h3>
<p><b>mouseinterval</b> sets the maximum time (in thousandths of a second) that can elapse between press and release events for them to be resolved as a <i>click</i>. An application might interpret button press and release events separated by more than the mouse interval as a “long press”, or, with motion, as a “drag”.</p>
<p>When <i>ncurses</i> detects a mouse event, it awaits further input activity up to this interval, and then checks for a subsequent mouse event which can be combined with the first event. If the timeout expires without input activity, then no click resolution occurs. Calling <b>mouseinterval(0)</b> disables click resolution.</p>
<p><b>mouseinterval</b> returns the previous interval value. Use <b>mouseinterval(-1)</b> to obtain the interval without altering it.</p>
<p>The mouse interval is set to one sixth of a second when the corresponding screen is initialized, e.g., in <b>initscr</b>(3NCURSES) or <b>setupterm</b>(3NCURSES).</p> <h2>RETURN VALUE</h2>
<p><b>has_mouse</b>, <b>wenclose</b>, <b>mouse_trafo</b>, and <b>wmouse_trafo</b> return <b>TRUE</b> or <b>FALSE</b> as noted above.</p>
<p><b>getmouse</b> and <b>ungetmouse</b> return <b>ERR</b> upon failure and <b>OK</b> upon success.</p>
<p><b>getmouse</b> fails if:</p>
<ul> <li>no mouse driver was initialized,</li> <li>the mask of reportable events is zero,</li> <li>a mouse event was detected that does not match the mask, or</li> <li>no more events remain in the queue.</li>
</ul>
<p><b>ungetmouse</b> returns <b>ERR</b> if the event queue is full.</p>
<p><b>mousemask</b> returns the mask of reportable events.</p>
<p><b>mouseinterval</b> returns the previous interval value, unless the terminal was not initialized. In that case, it returns the maximum interval value (166).</p> <h2>NOTES</h2>
<p>The order of the <b>MEVENT</b> structure members is not guaranteed. Additional fields may be added to the structure in the future.</p>
<p>Under <i>ncurses</i>, these calls are implemented using either <i>xterm</i>'s built-in mouse-tracking API or platform-specific drivers including</p> <ul> <li>Alessandro Rubini's gpm server</li> <li>FreeBSD sysmouse</li> <li>OS/2 EMX</li>
</ul> <p>If you are using an unsupported configuration, mouse events are not visible to <i>ncurses</i> (and the <b>mousemask</b> function always returns <b>0</b>).</p>
<p>If the terminal type possesses the (nonstandard) <i>terminfo</i> string capability <b>XM</b>, <i>ncurses</i>'s <i>xterm</i> mouse driver uses it when initializing the terminal for mouse operation. The default, if <b>XM</b> is not found, corresponds to private mode 1000 of <i>xterm</i>.</p>
 <pre>\E[?1000%?%p1%{1}%=%th%el%;
</pre> <p><i>ncurses</i> also recognizes <i>xterm</i>'s newer private mode 1006.</p>
 <pre>\E[?1006;1000%?%p1%{1}%=%th%el%;
</pre> <p>The <i>id</i> member of the mouse event structure is not presently used; no terminal type or operating system interface supports reporting events from distinguishable pointing devices. If you synthesize an <i>MEVENT</i>, use an <i>id</i> of 0.</p>
<p>The <i>z</i> member of the mouse event structure is not presently used. It is intended for use with touch screens (which may be pressure-sensitive) or with 3D-mice/trackballs/power gloves.</p>
<p>The <b>ALL_MOUSE_EVENTS</b> class does not include <b>REPORT_MOUSE_POSITION</b>. They are distinct. For example, in <i>xterm</i>, wheel/scrolling mice send position reports as a sequence of presses of buttons 4 or 5 without matching button-releases.</p> <h2>EXTENSIONS</h2>
<p>These functions are <i>ncurses</i> extensions, and are not found in SVr4 <i>curses</i>, 4.4BSD <i>curses</i>, or any other previous <i>curses</i> implementation. (SVr4 <i>curses</i> did have a <i>getmouse</i> function, which took no argument and returned an <i>unsigned long</i>.)</p> <h2>PORTABILITY</h2>
<p>Applications employing the <i>ncurses</i> mouse extension should condition its use on the visibility of the <b>NCURSES_MOUSE_VERSION</b> preprocessor macro. When the interface changes, the macro's value increments. Multiple versions are available when <i>ncurses</i> is configured; see section “ALTERNATE CONFIGURATIONS” of <b>ncurses</b>(3NCURSES). The following values may be specified.</p> <dl> 
<dt><b>1</b></dt> 
<dd>has definitions for reserved events. The mask uses 28 bits.</dd> 
<dt><b>2</b></dt> 
<dd>adds definitions for button 5, removes the definitions for reserved events. The mask uses 29 bits.</dd>
</dl> <h2>HISTORY</h2>
<p>SVr4 (1989) added mouse support to its variant of <i><a href="/docs/linux/man/1-xterm/">xterm</a></i>(1). It is mentioned in a few places, with little supporting documentation.</p>
<dl> 
<dt>•</dt> 
<dd>Its “libcurses” manual page lists functions for this feature prototyped in <i>curses.h</i>.</dd>
</dl>
 <pre>extern int mouse_set(long int);
extern int mouse_on(long int);
extern int mouse_off(long int);
extern int request_mouse_pos(void);
extern int map_button(unsigned long);
extern void wmouse_position(WINDOW *, int *, int *);
extern unsigned long getmouse(void), getbmap(void);</pre> <dl> 
<dt>•</dt> 
<dd>Its “terminfo” manual page lists capabilities for the feature.</dd>
</dl>
 <table> <tr> <td><b>buttons</b></td> <td><b>btns</b></td> <td><b>BT</b></td> <td>Number of buttons on the mouse</td> </tr> <tr> <td><b>get_mouse</b></td> <td><b>getm</b></td> <td><b>Gm</b></td> <td>Curses should get button events</td> </tr> <tr> <td><b>key_mouse</b></td> <td><b>kmous</b></td> <td><b>Km</b></td> <td>0631, Mouse event has occurred</td> </tr> <tr> <td><b>mouse_info</b></td> <td><b>minfo</b></td> <td><b>Mi</b></td> <td>Mouse status information</td> </tr> <tr> <td><b>req_mouse_pos</b></td> <td><b>reqmp</b></td> <td><b>RQ</b></td> <td>Request mouse position report</td> </tr>
</table> <dl> 
<dt>•</dt> 
<dd>The interface made assumptions (as does <i>ncurses</i>) about the escape sequences sent to and received from the terminal.</dd>
<dd>For instance, the SVr4 <i>curses</i> library used the <b>get_mouse</b> (<b>getm</b>) capability to tell the terminal which mouse button events it should send, passing the mouse-button bit mask to the terminal. Also, it could ask the terminal where the mouse was using the <b>req_mouse_pos</b> (<b>reqmp</b>) capability.</dd> 
 
<dd>Those features required a terminal program that had been modified to work with SVr4 <i>curses</i>. They were not part of the X Consortium's <i>xterm</i>.</dd></dl>
<p>When developing the <i>xterm</i> mouse support for <i>ncurses</i> in September 1995, Eric Raymond was uninterested in using the same interface due to its lack of documentation. Later, in 1998, Mark Hesseling provided support in <i>PDCurses</i> 2.3 using the SVr4 interface. <i>PDCurses</i>, however, does not use video terminals, making it unnecessary to be concerned about compatibility with the escape sequences.</p> <h2>BUGS</h2>
<p>Mouse events from <i>xterm</i> are <i>not</i> ignored in canonical (“cooked”) mode if they have been enabled by <b>mousemask</b>. Instead, the <i>xterm</i> mouse report sequence appears in the string read.</p>
<p>An <i>ncurses</i> window must enable <b>keypad</b>(3NCURSES) to correctly receive mouse event reports from <i>xterm</i> since they are encoded like function keys. Set the terminal's <i>terminfo</i> capability <b>key_mouse</b> (<b>kmous</b>) to “\E[M” (the beginning of the response from <i>xterm</i> for mouse clicks). Other values of <b>key_mouse</b> are permitted under the same assumption — that is, a mouse report begins with the value of the <b>key_mouse</b> (<b>kmous</b>) string capability.</p>
<p>Because there are no standard response sequences that serve to identify terminals supporting the <i>xterm</i> mouse protocol, <i>ncurses</i> assumes that if <b>key_mouse</b> (<b>kmous</b>) is defined in the terminal description, or if the terminal type's primary name or aliases contain the string “xterm”, then the terminal may send mouse events. <i>ncurses</i> checks the <b>kmous</b> cap-code first, allowing use of newer <i>xterm</i> mouse protocols, such as its private mode 1006.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>inopts</b>(3NCURSES), <b>kernel</b>(3NCURSES), <b>pad</b>(3NCURSES), <b>slk</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>
