---
title: "CACA_EVENT_MOUSE_RELEASE(3)"
name: "caca_event_mouse_release"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_event_mouse_release/"
description: "caca_attr – libcaca attribute definitions"
---

<p>caca_attr – libcaca attribute definitions</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca basic functions</p><h3>Data Structures</h3><p>struct caca_event Handling of user events. struct caca_option Option parsing.</p><h3>Enumerations</h3><p>enum caca_color { CACA_BLACK = 0x00, CACA_BLUE = 0x01, CACA_GREEN = 0x02, CACA_CYAN = 0x03, CACA_RED = 0x04, CACA_MAGENTA = 0x05, CACA_BROWN = 0x06, CACA_LIGHTGRAY = 0x07, CACA_DARKGRAY = 0x08, CACA_LIGHTBLUE = 0x09, CACA_LIGHTGREEN = 0x0a, CACA_LIGHTCYAN = 0x0b, CACA_LIGHTRED = 0x0c, CACA_LIGHTMAGENTA = 0x0d, CACA_YELLOW = 0x0e, CACA_WHITE = 0x0f, CACA_DEFAULT = 0x10, CACA_TRANSPARENT = 0x20 } enum caca_style { CACA_BOLD = 0x01, CACA_ITALICS = 0x02, CACA_UNDERLINE = 0x04, CACA_BLINK = 0x08 } enum caca_event_type { CACA_EVENT_NONE = 0x0000, CACA_EVENT_KEY_PRESS = 0x0001, CACA_EVENT_KEY_RELEASE = 0x0002, CACA_EVENT_MOUSE_PRESS = 0x0004, CACA_EVENT_MOUSE_RELEASE = 0x0008, CACA_EVENT_MOUSE_MOTION = 0x0010, CACA_EVENT_RESIZE = 0x0020, CACA_EVENT_QUIT = 0x0040, CACA_EVENT_ANY = 0xffff } User event type enumeration. enum caca_key { CACA_KEY_UNKNOWN = 0x00, CACA_KEY_CTRL_A = 0x01, CACA_KEY_CTRL_B = 0x02, CACA_KEY_CTRL_C = 0x03, CACA_KEY_CTRL_D = 0x04, CACA_KEY_CTRL_E = 0x05, CACA_KEY_CTRL_F = 0x06, CACA_KEY_CTRL_G = 0x07, CACA_KEY_BACKSPACE = 0x08, CACA_KEY_TAB = 0x09, CACA_KEY_CTRL_J = 0x0a, CACA_KEY_CTRL_K = 0x0b, CACA_KEY_CTRL_L = 0x0c, CACA_KEY_RETURN = 0x0d, CACA_KEY_CTRL_N = 0x0e, CACA_KEY_CTRL_O = 0x0f, CACA_KEY_CTRL_P = 0x10, CACA_KEY_CTRL_Q = 0x11, CACA_KEY_CTRL_R = 0x12, CACA_KEY_PAUSE = 0x13, CACA_KEY_CTRL_T = 0x14, CACA_KEY_CTRL_U = 0x15, CACA_KEY_CTRL_V = 0x16, CACA_KEY_CTRL_W = 0x17, CACA_KEY_CTRL_X = 0x18, CACA_KEY_CTRL_Y = 0x19, CACA_KEY_CTRL_Z = 0x1a, CACA_KEY_ESCAPE = 0x1b, CACA_KEY_DELETE = 0x7f, CACA_KEY_UP = 0x111, CACA_KEY_DOWN = 0x112, CACA_KEY_LEFT = 0x113, CACA_KEY_RIGHT = 0x114, CACA_KEY_INSERT = 0x115, CACA_KEY_HOME = 0x116, CACA_KEY_END = 0x117, CACA_KEY_PAGEUP = 0x118, CACA_KEY_PAGEDOWN = 0x119, CACA_KEY_F1 = 0x11a, CACA_KEY_F2 = 0x11b, CACA_KEY_F3 = 0x11c, CACA_KEY_F4 = 0x11d, CACA_KEY_F5 = 0x11e, CACA_KEY_F6 = 0x11f, CACA_KEY_F7 = 0x120, CACA_KEY_F8 = 0x121, CACA_KEY_F9 = 0x122, CACA_KEY_F10 = 0x123, CACA_KEY_F11 = 0x124, CACA_KEY_F12 = 0x125, CACA_KEY_F13 = 0x126, CACA_KEY_F14 = 0x127, CACA_KEY_F15 = 0x128 } Special key values.</p><h2>Detailed Description</h2>
<p>Colours and styles that can be used with <b>caca_set_attr()</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>caca_color</b></h3>
<p><i>libcaca</i> colour keyword</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>CACA_BLACK </i></b></dt> 
<dd>The colour index for black.</dd> 
<dt><b><i>CACA_BLUE </i></b></dt> 
<dd>The colour index for blue.</dd> 
<dt><b><i>CACA_GREEN </i></b></dt> 
<dd>The colour index for green.</dd> 
<dt><b><i>CACA_CYAN </i></b></dt> 
<dd>The colour index for cyan.</dd> 
<dt><b><i>CACA_RED </i></b></dt> 
<dd>The colour index for red.</dd> 
<dt><b><i>CACA_MAGENTA </i></b></dt> 
<dd>The colour index for magenta.</dd> 
<dt><b><i>CACA_BROWN </i></b></dt> 
<dd>The colour index for brown.</dd> 
<dt><b><i>CACA_LIGHTGRAY </i></b></dt> 
<dd>The colour index for light gray.</dd> 
<dt><b><i>CACA_DARKGRAY </i></b></dt> 
<dd>The colour index for dark gray.</dd> 
<dt><b><i>CACA_LIGHTBLUE </i></b></dt> 
<dd>The colour index for blue.</dd> 
<dt><b><i>CACA_LIGHTGREEN </i></b></dt> 
<dd>The colour index for light green.</dd> 
<dt><b><i>CACA_LIGHTCYAN </i></b></dt> 
<dd>The colour index for light cyan.</dd> 
<dt><b><i>CACA_LIGHTRED </i></b></dt> 
<dd>The colour index for light red.</dd> 
<dt><b><i>CACA_LIGHTMAGENTA </i></b></dt> 
<dd>The colour index for light magenta.</dd> 
<dt><b><i>CACA_YELLOW </i></b></dt> 
<dd>The colour index for yellow.</dd> 
<dt><b><i>CACA_WHITE </i></b></dt> 
<dd>The colour index for white.</dd> 
<dt><b><i>CACA_DEFAULT </i></b></dt> 
<dd>The output driver's default colour.</dd> 
<dt><b><i>CACA_TRANSPARENT </i></b></dt> 
<dd>The transparent colour.</dd>
</dl> <h3>enum <b>caca_style</b></h3>
<p><i>libcaca</i> style keyword</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>CACA_BOLD </i></b></dt> 
<dd>The style mask for bold.</dd> 
<dt><b><i>CACA_ITALICS </i></b></dt> 
<dd>The style mask for italics.</dd> 
<dt><b><i>CACA_UNDERLINE </i></b></dt> 
<dd>The style mask for underline.</dd> 
<dt><b><i>CACA_BLINK </i></b></dt> 
<dd>The style mask for blink.</dd>
</dl> <h3>enum <b>caca_event_type</b></h3>
<p>This enum serves two purposes:</p>
<ul> <li>Build listening masks for <b>caca_get_event()</b>.</li> <li>Define the type of a <i></i><b>caca_event_t</b><i></i><b>.</b></li>
</ul>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>CACA_EVENT_NONE </i></b></dt> 
<dd>No event.</dd> 
<dt><b><i>CACA_EVENT_KEY_PRESS </i></b></dt> 
<dd>A key was pressed.</dd> 
<dt><b><i>CACA_EVENT_KEY_RELEASE </i></b></dt> 
<dd>A key was released.</dd> 
<dt><b><i>CACA_EVENT_MOUSE_PRESS </i></b></dt> 
<dd>A mouse button was pressed.</dd> 
<dt><b><i>CACA_EVENT_MOUSE_RELEASE </i></b></dt> 
<dd>A mouse button was released.</dd> 
<dt><b><i>CACA_EVENT_MOUSE_MOTION </i></b></dt> 
<dd>The mouse was moved.</dd> 
<dt><b><i>CACA_EVENT_RESIZE </i></b></dt> 
<dd>The window was resized.</dd> 
<dt><b><i>CACA_EVENT_QUIT </i></b></dt> 
<dd>The user requested to quit.</dd> 
<dt><b><i>CACA_EVENT_ANY </i></b></dt> 
<dd>Bitmask for any event.</dd>
</dl> <h3>enum <b>caca_key</b></h3>
<p>Special key values returned by <b>caca_get_event()</b> for which there is no printable ASCII equivalent.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>CACA_KEY_UNKNOWN </i></b></dt> 
<dd>Unknown key.</dd> 
<dt><b><i>CACA_KEY_CTRL_A </i></b></dt> 
<dd>The Ctrl-A key.</dd> 
<dt><b><i>CACA_KEY_CTRL_B </i></b></dt> 
<dd>The Ctrl-B key.</dd> 
<dt><b><i>CACA_KEY_CTRL_C </i></b></dt> 
<dd>The Ctrl-C key.</dd> 
<dt><b><i>CACA_KEY_CTRL_D </i></b></dt> 
<dd>The Ctrl-D key.</dd> 
<dt><b><i>CACA_KEY_CTRL_E </i></b></dt> 
<dd>The Ctrl-E key.</dd> 
<dt><b><i>CACA_KEY_CTRL_F </i></b></dt> 
<dd>The Ctrl-F key.</dd> 
<dt><b><i>CACA_KEY_CTRL_G </i></b></dt> 
<dd>The Ctrl-G key.</dd> 
<dt><b><i>CACA_KEY_BACKSPACE </i></b></dt> 
<dd>The backspace key.</dd> 
<dt><b><i>CACA_KEY_TAB </i></b></dt> 
<dd>The tabulation key.</dd> 
<dt><b><i>CACA_KEY_CTRL_J </i></b></dt> 
<dd>The Ctrl-J key.</dd> 
<dt><b><i>CACA_KEY_CTRL_K </i></b></dt> 
<dd>The Ctrl-K key.</dd> 
<dt><b><i>CACA_KEY_CTRL_L </i></b></dt> 
<dd>The Ctrl-L key.</dd> 
<dt><b><i>CACA_KEY_RETURN </i></b></dt> 
<dd>The return key.</dd> 
<dt><b><i>CACA_KEY_CTRL_N </i></b></dt> 
<dd>The Ctrl-N key.</dd> 
<dt><b><i>CACA_KEY_CTRL_O </i></b></dt> 
<dd>The Ctrl-O key.</dd> 
<dt><b><i>CACA_KEY_CTRL_P </i></b></dt> 
<dd>The Ctrl-P key.</dd> 
<dt><b><i>CACA_KEY_CTRL_Q </i></b></dt> 
<dd>The Ctrl-Q key.</dd> 
<dt><b><i>CACA_KEY_CTRL_R </i></b></dt> 
<dd>The Ctrl-R key.</dd> 
<dt><b><i>CACA_KEY_PAUSE </i></b></dt> 
<dd>The pause key.</dd> 
<dt><b><i>CACA_KEY_CTRL_T </i></b></dt> 
<dd>The Ctrl-T key.</dd> 
<dt><b><i>CACA_KEY_CTRL_U </i></b></dt> 
<dd>The Ctrl-U key.</dd> 
<dt><b><i>CACA_KEY_CTRL_V </i></b></dt> 
<dd>The Ctrl-V key.</dd> 
<dt><b><i>CACA_KEY_CTRL_W </i></b></dt> 
<dd>The Ctrl-W key.</dd> 
<dt><b><i>CACA_KEY_CTRL_X </i></b></dt> 
<dd>The Ctrl-X key.</dd> 
<dt><b><i>CACA_KEY_CTRL_Y </i></b></dt> 
<dd>The Ctrl-Y key.</dd> 
<dt><b><i>CACA_KEY_CTRL_Z </i></b></dt> 
<dd>The Ctrl-Z key.</dd> 
<dt><b><i>CACA_KEY_ESCAPE </i></b></dt> 
<dd>The escape key.</dd> 
<dt><b><i>CACA_KEY_DELETE </i></b></dt> 
<dd>The delete key.</dd> 
<dt><b><i>CACA_KEY_UP </i></b></dt> 
<dd>The up arrow key.</dd> 
<dt><b><i>CACA_KEY_DOWN </i></b></dt> 
<dd>The down arrow key.</dd> 
<dt><b><i>CACA_KEY_LEFT </i></b></dt> 
<dd>The left arrow key.</dd> 
<dt><b><i>CACA_KEY_RIGHT </i></b></dt> 
<dd>The right arrow key.</dd> 
<dt><b><i>CACA_KEY_INSERT </i></b></dt> 
<dd>The insert key.</dd> 
<dt><b><i>CACA_KEY_HOME </i></b></dt> 
<dd>The home key.</dd> 
<dt><b><i>CACA_KEY_END </i></b></dt> 
<dd>The end key.</dd> 
<dt><b><i>CACA_KEY_PAGEUP </i></b></dt> 
<dd>The page up key.</dd> 
<dt><b><i>CACA_KEY_PAGEDOWN </i></b></dt> 
<dd>The page down key.</dd> 
<dt><b><i>CACA_KEY_F1 </i></b></dt> 
<dd>The F1 key.</dd> 
<dt><b><i>CACA_KEY_F2 </i></b></dt> 
<dd>The F2 key.</dd> 
<dt><b><i>CACA_KEY_F3 </i></b></dt> 
<dd>The F3 key.</dd> 
<dt><b><i>CACA_KEY_F4 </i></b></dt> 
<dd>The F4 key.</dd> 
<dt><b><i>CACA_KEY_F5 </i></b></dt> 
<dd>The F5 key.</dd> 
<dt><b><i>CACA_KEY_F6 </i></b></dt> 
<dd>The F6 key.</dd> 
<dt><b><i>CACA_KEY_F7 </i></b></dt> 
<dd>The F7 key.</dd> 
<dt><b><i>CACA_KEY_F8 </i></b></dt> 
<dd>The F8 key.</dd> 
<dt><b><i>CACA_KEY_F9 </i></b></dt> 
<dd>The F9 key.</dd> 
<dt><b><i>CACA_KEY_F10 </i></b></dt> 
<dd>The F10 key.</dd> 
<dt><b><i>CACA_KEY_F11 </i></b></dt> 
<dd>The F11 key.</dd> 
<dt><b><i>CACA_KEY_F12 </i></b></dt> 
<dd>The F12 key.</dd> 
<dt><b><i>CACA_KEY_F13 </i></b></dt> 
<dd>The F13 key.</dd> 
<dt><b><i>CACA_KEY_F14 </i></b></dt> 
<dd>The F14 key.</dd> 
<dt><b><i>CACA_KEY_F15 </i></b></dt> 
<dd>The F15 key.</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
