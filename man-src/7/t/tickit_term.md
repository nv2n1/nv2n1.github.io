---
title: "tickit_term(7)"
name: "tickit_term"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tickit_term/"
description: "TickitTerm – abstraction of an interactive terminal"
---

<p>TickitTerm – abstraction of an interactive terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef struct TickitTerm;</code></pre><h2>DESCRIPTION</h2>
<p>A <b>TickitTerm</b> instance represents an interactive user terminal. It provides functions to draw content to the terminal, and to accept input and other events from it. It supports a variety of modes of operation; allowing both synchronous and asynchronous filehandle IO, and working abstractly via byte buffers.</p> <h2>FUNCTIONS</h2>
<p>A new <b>TickitTerm</b> instance is created using the <b>tickit_term_build</b>(3). A terminal instance stores a reference count to make it easier for applications to manage the lifetime of terminals. A new terminal starts with reference count of one, and it can be adjusted using <b>tickit_term_ref</b>(3) and <b>tickit_term_unref</b>(3). When the count reaches zero the instance is destroyed.</p>
<p>The <b>tickit_term_open_stdio</b>(3) function offers a convenient shortcut to creating a new instance set up to represent the standard input and output streams of the process.</p>
<p>Once built the terminal startup actions are performed, and the <b>tickit_term_await_started_msec</b>(3) function can be used to wait until this is complete. A running instance can be paused using <b>tickit_term_pause</b>(3) and resumed using <b>tickit_term_resume</b>(3). It can be stopped entirely ahead of application termination by <b>tickit_term_teardown</b>(3).</p>
<p>It supports <small>UTF-8</small> if enabled; either by detection of a <small>UTF-8</small> locale, explicitly by calling <b>tickit_term_set_utf8</b>(3).</p>
<p>The size of the terminal can be queried using <b>tickit_term_get_size</b>(3), or forced to a given size by <b>tickit_term_set_size</b>(3). If the application is aware that the size of a terminal represented by a <b>tty</b>(7) filehandle has changed (for example due to receipt of a <b>SIGWINCH</b> signal), it can call <b>tickit_term_refresh_size</b>(3) to update it. The type of the terminal is set at construction time but can be queried later using <b>tickit_term_get_termtype</b>(3).</p> <h2>OUTPUT</h2>
<p>A terminal instance can be used for outputting drawing and other commands. For drawing, the functions <b>tickit_term_print</b>(3), <b>tickit_term_goto</b>(3), <b>tickit_term_move</b>(3), <b>tickit_term_scrollrect</b>(3), <b>tickit_term_chpen</b>(3), <b>tickit_term_setpen</b>(3), <b>tickit_term_clear</b>(3) and <b>tickit_term_erasech</b>(3) can be used. Additionally for setting modes, the function <b>tickit_term_setctl_int</b>(3) can be used. If an output buffer is defined it will need to be flushed when drawing is complete by calling <b>tickit_term_flush</b>(3).</p> <h2>INPUT</h2>
<p>Input via a filehandle can be received either synchronously by calling <b>tickit_term_input_wait_msec</b>(3), or asynchronously by calling <b>tickit_term_input_readable</b>(3) and <b>tickit_term_input_check_timeout_msec</b>(3). Any of these functions may cause one or more events to be raised by invoking event handler functions.</p> <h2>EVENTS</h2>
<p>A terminal instance stores a list of event handlers. Each event handler is associated with one event type and stores a function pointer, and an arbitrary pointer containing user data. Event handlers may be installed using <b>tickit_term_bind_event</b>(3) and removed using <b>tickit_term_unbind_event_id</b>(3).</p>
<p>Fake events can be artificially injected into the event handler chain, as if they had been received from the controlling terminal, by <b>tickit_term_emit_key</b>(3) and <b>tickit_term_emit_mouse</b>(3). These may be useful for testing, event capture-and-replay, or other specialised cases.</p>
<p>The event types recognised are:</p>
<dl> 
<dt><b>TICKIT_TERM_ON_DESTROY</b></dt> 
<dd>The terminal instance is being destroyed.</dd> 
<dt><b>TICKIT_TERM_ON_RESIZE</b></dt> 
<dd>The terminal has been resized. <i>info</i> will point to a structure defined as:  <pre><b>typedef struct {</b>
<b>    int </b><i>lines</i><b>;</b>
<b>    int </b><i>cols</i><b>;</b>
<b>} </b><i>TickitResizeEventInfo</i><b>;</b>
    </pre> </dd> 
<dt><b>TICKIT_TERM_ON_KEY</b></dt> 
<dd>A key has been pressed on the keyboard. <i>info</i> will point to a structure defined as:  <pre><b>typedef struct {</b>
<b>    TickitKeyEventType </b><i>type</i><b>;</b>
<b>    int </b><i>mod</i><b>;</b>
<b>    const char *</b><i>str</i><b>;</b>
<b>} </b><i>TickitKeyEventInfo</i><b>;</b>
    </pre> </dd>
<dd><i>type</i> is an enumeration that gives the specific type of key event.</dd></dl> <dl> 
<dt><b>TICKIT_KEYEV_KEY</b></dt> 
<dd>a cursor control, arrow key, or function key. i.e. any of the keys that don't directly produce text.</dd> 
<dt><b>TICKIT_KEYEV_TEXT</b></dt> 
<dd>regular Unicode characters.</dd>
</dl> <p><i>str</i> will contain the name of the special key, including any applied modifiers, or a <small>UTF-8</small> string of the Unicode character.</p>
<p><i>mod</i> will contain a bitmask of <b>TICKIT_MOD_SHIFT</b>, <b>TICKIT_MOD_ALT</b> and <b>TICKIT_MOD_CTRL</b>.</p>
<p>This event only runs until a bound function returns a true value; this prevents later handler functions from observing it.</p>
<dl> 
<dt><b>TICKIT_TERM_ON_MOUSE</b></dt> 
<dd>A mouse button has been pressed or released, the mouse cursor moved while dragging a button, or the wheel has been scrolled. <i>info</i> will point to a structure defined as:  <pre><b>typedef struct {</b>
<b>    TickitMouseEventType </b><i>type</i><b>;</b>
<b>    int </b><i>button</i><b>;</b>
<b>    int </b><i>mod</i><b>;</b>
<b>    int </b><i>line</i><b>;</b>
<b>    int </b><i>col</i><b>;</b>
<b>} </b><i>TickitMouseEventInfo</i><b>;</b>
    </pre> </dd>
<dd><i>type</i> is an enumeration that gives the specific type of mouse event.</dd></dl> <dl> 
<dt><b>TICKIT_MOUSEEV_PRESS</b></dt> 
<dd>A mouse button has been pressed.</dd> 
<dt><b>TICKIT_MOUSEEV_DRAG</b></dt> 
<dd>The mouse has been moved while a button is being held down.</dd> 
<dt><b>TICKIT_MOUSEEV_RELEASE</b></dt> 
<dd>A mouse button has been released.</dd> 
<dt><b>TICKIT_MOUSEEV_WHEEL</b></dt> 
<dd>The wheel has been rolled.</dd>
</dl> <p><i>button</i> gives the button index for button events, or one of <b>TICKIT_MOUSEWHEEL_UP</b> or <b>TICKIT_MOUSEWHEEL_DOWN</b> for wheel events.</p>
<p><i>line</i> and <i>col</i> give the position of the mouse cursor for this event.</p>
<p><i>mod</i> will contain a bitmask of <b>TICKIT_MOD_SHIFT</b>, <b>TICKIT_MOD_ALT</b> and <b>TICKIT_MOD_CTRL</b>.</p>
<p>This event only runs until a bound function returns a true value; this prevents later handler functions from observing it.</p> <h2>CONTROLS</h2>
<p>A terminal instance has a number of runtime-configuration control options that affect its behaviour. These can be set using <b>tickit_term_setctl_int</b>(3) and <b>tickit_term_setctl_str</b>(3), and queried using <b>tickit_term_getctl_int</b>(3). The individual controls have human-readable string names that can be obtained by <b>tickit_termctl_name</b>(3) and searched by name using <b>tickit_termctl_lookup</b>(3). The type of a control option can be queried using <b>tickit_termctl_type</b>(3).</p>
<p>The options are given in an enumeration called <b>TickitTermCtl</b>. The following control values are recognised: <br/>
</p>
<dl> 
<dt><b>TICKIT_TERMCTL_ALTSCREEN (bool)</b></dt> 
<dd>The value is a boolean indicating whether the terminal alternate buffer mode should be enabled. When enabled, a temporary buffer is used for drawing, preserving the original contents of the screen. This mode is usually used by full-screen applications to preserve the shell's scrollback state.</dd> 
<dt><b>TICKIT_TERMCTL_COLORS (int, read-only)</b></dt> 
<dd>The value indicates how many colors are available. This value is read-only; it can be requested but not set.</dd>
<dd>On terminfo-driven terminals this will likely be 8, 16, or 256. On <i>xterm</i>-like terminals this will be 16,777,216 (i.e. 1 &lt;&lt; 24<i>) if the driver detects that the terminal supports 24-bit RGB8 (&quot;true-color&quot;) palettes, or 256 if not.</i></dd></dl>
<dl> 
<dt><b>TICKIT_TERMCTL_CURSORBLINK (bool)</b></dt> 
<dd>The value is a boolean indicating whether the terminal text cursor should blink. When disabled, the cursor will appear in a steady state, if visible. When enabled, the cursor will appear blinking, if visible. If the cursor is invisible, this should not have any effect.</dd> 
<dt><b>TICKIT_TERMCTL_CURSORSHAPE (int)</b></dt> 
<dd>The value is an integer from the <b>TickitCursorShape</b> enumeration indicating what shape the terminal's text cursor should be. Values are:</dd>
</dl> <dl> 
<dt><b>TICKIT_CURSORSHAPE_BLOCK</b></dt> 
<dd>A solid block filling the entire cell.</dd> 
<dt><b>TICKIT_CURSORSHAPE_UNDER</b></dt> 
<dd>An underline below the character.</dd> 
<dt><b>TICKIT_CURSORSHAPE_LEFT_BAR</b></dt> 
<dd>A vertical bar to the left of the character.</dd>
<dd>Note that not all terminals support setting this option, nor to all of the possible values.</dd></dl>
<dl> 
<dt><b>TICKIT_TERMCTL_CURSORVIS (bool)</b></dt> 
<dd>The value is a boolean indicating whether the terminal text cursor should be visible. When disabled the cursor position is not visible. Typically applications will hide the cursor while performing redrawing operations so as not to show a flickering effect as the cursor moves, and show it again when drawing is complete.</dd> 
<dt><b>TICKIT_TERMCTL_ICON_TEXT (str)</b></dt> 
<dd>The value is a string for the terminal to use as its minimised icon text.</dd> 
<dt><b>TICKIT_TERMCTL_ICONTITLE_TEXT (str)</b></dt> 
<dd>The value is a string for the terminal to use as its minimised icon text and main window title.</dd> 
<dt><b>TICKIT_TERMCTL_KEYPAD_APP (bool)</b></dt> 
<dd>The value is a boolean controlling the terminal's keypad mode. When enabled, the terminal is in keypad application mode; in this mode the numerical keypad will send different sequences that can be detected as distinct from regular <small>ASCII</small> text. When disabled, the keypad will send normal text.</dd> 
<dt><b>TICKIT_TERMCTL_MOUSE (int)</b></dt> 
<dd>The value is an integer from the <b>TickitTermMouseMode</b> enumeration indicating what mouse events should be sent. Values are:</dd>
</dl> <dl> 
<dt><b>BTICKIT_TERM_MOUSEMODE_CLICK</b></dt> 
<dd>Report button press and release events.</dd> 
<dt><b>TICKIT_TERM_MOUSEMODE_DRAG</b></dt> 
<dd>Report button press and release events, and movement while a button is held.</dd> 
<dt><b>TICKIT_TERM_MOUSEMODE_MOVE</b></dt> 
<dd>Report all button press, release and motion events even with no buttons held.</dd> 
<dt><b>TICKIT_TERM_MOUSEMODE_OFF</b></dt> 
<dd>Report nothing.</dd>
</dl> <dl> 
<dt><b>TICKIT_TERMCTL_TITLE_TEXT (str)</b></dt> 
<dd>The value is a string for the terminal to use as its main window title.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tickit</b>(7), <b>tickit_renderbuffer</b>(7)</p>
