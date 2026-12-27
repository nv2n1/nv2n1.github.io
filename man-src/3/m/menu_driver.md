---
title: "menu_driver(3)"
name: "menu_driver"
section: "3"
letter: "m"
url: "/docs/linux/man/3-menu_driver/"
description: "menu_driver – command-processing loop of the menu system"
---

<p><b>menu_driver</b> - command-processing loop of the menu system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int menu_driver(MENU *menu, int c);</code></pre><h2>DESCRIPTION</h2>
<p>Once a menu has been posted (displayed), you should funnel input events to it through <b>menu_driver</b>. This routine has three major input cases:</p>
<ul> <li>The input is a menu navigation request. Navigation request codes are constants defined in <i>menu.h</i>, which are distinct from the key- and character codes returned by <b>wgetch</b>(3NCURSES).</li> <li>The input is a printable character. Printable characters (which must be positive, less than 256) are checked according to the program's locale settings.</li> <li>The input is the KEY_MOUSE special key associated with an mouse event.</li>
</ul>
<p>The menu driver requests are as follows:</p>
<dl> 
<dt>REQ_LEFT_ITEM</dt> 
<dd>Move left to an item.</dd> 
<dt>REQ_RIGHT_ITEM</dt> 
<dd>Move right to an item.</dd> 
<dt>REQ_UP_ITEM</dt> 
<dd>Move up to an item.</dd> 
<dt>REQ_DOWN_ITEM</dt> 
<dd>Move down to an item.</dd> 
<dt>REQ_SCR_ULINE</dt> 
<dd>Scroll up a line.</dd> 
<dt>REQ_SCR_DLINE</dt> 
<dd>Scroll down a line.</dd> 
<dt>REQ_SCR_DPAGE</dt> 
<dd>Scroll down a page.</dd> 
<dt>REQ_SCR_UPAGE</dt> 
<dd>Scroll up a page.</dd> 
<dt>REQ_FIRST_ITEM</dt> 
<dd>Move to the first item.</dd> 
<dt>REQ_LAST_ITEM</dt> 
<dd>Move to the last item.</dd> 
<dt>REQ_NEXT_ITEM</dt> 
<dd>Move to the next item.</dd> 
<dt>REQ_PREV_ITEM</dt> 
<dd>Move to the previous item.</dd> 
<dt>REQ_TOGGLE_ITEM</dt> 
<dd>Select/deselect an item.</dd> 
<dt>REQ_CLEAR_PATTERN</dt> 
<dd>Clear the menu pattern buffer.</dd> 
<dt>REQ_BACK_PATTERN</dt> 
<dd>Delete the previous character from the pattern buffer.</dd> 
<dt>REQ_NEXT_MATCH</dt> 
<dd>Move to the next item matching the pattern match.</dd> 
<dt>REQ_PREV_MATCH</dt> 
<dd>Move to the previous item matching the pattern match.</dd>
</dl>
<p>If the second argument is a printable character, the code appends it to the pattern buffer and attempts to move to the next item matching the new pattern. If there is no such match, <b>menu_driver</b> returns <b>E_NO_MATCH</b> and deletes the appended character from the buffer.</p>
<p>If the second argument is one of the above pre-defined requests, the corresponding action is performed.</p> <h3>Mouse Handling</h3>
<p>If the second argument is the KEY_MOUSE special key, the associated mouse event is translated into one of the above pre-defined requests. Currently only clicks in the user window (e.g., inside the menu display area or the decoration window) are handled.</p>
<p>If you click above the display region of the menu:</p>
<ul> <li>a REQ_SCR_ULINE is generated for a single click,</li> <li>a REQ_SCR_UPAGE is generated for a double-click and</li> <li>a REQ_FIRST_ITEM is generated for a triple-click.</li>
</ul>
<p>If you click below the display region of the menu:</p>
<ul> <li>a REQ_SCR_DLINE is generated for a single click,</li> <li>a REQ_SCR_DPAGE is generated for a double-click and</li> <li>a REQ_LAST_ITEM is generated for a triple-click.</li>
</ul>
<p>If you click at an item inside the display area of the menu:</p>
<ul> <li>the menu cursor is positioned to that item.</li> <li>If you double-click an item a REQ_TOGGLE_ITEM is generated and <b>E_UNKNOWN_COMMAND</b> is returned. This return value makes sense, because a double click usually means that an item-specific action should be returned. It is exactly the purpose of this return value to signal that an application specific command should be executed.</li> <li>If a translation into a request was done, <b>menu_driver</b> returns the result of this request.</li>
</ul>
<p>If you clicked outside the user window or the mouse event could not be translated into a menu request an <b>E_REQUEST_DENIED</b> is returned.</p> <h3>Application-defined Commands</h3>
<p>If the second argument is neither printable nor one of the above pre-defined menu requests or KEY_MOUSE, the drive assumes it is an application-specific command and returns <b>E_UNKNOWN_COMMAND</b>. Application-defined commands should be defined relative to <b>MAX_COMMAND</b>, the maximum value of these pre-defined requests.</p> <h2>RETURN VALUE</h2>
<p><b>menu_driver</b> return one of the following error codes:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_BAD_STATE</b></dt> 
<dd>Routine was called from an initialization or termination function.</dd> 
<dt><b>E_NOT_POSTED</b></dt> 
<dd>The menu has not been posted.</dd> 
<dt><b>E_UNKNOWN_COMMAND</b></dt> 
<dd>The menu driver code saw an unknown request code.</dd> 
<dt><b>E_NO_MATCH</b></dt> 
<dd>Character failed to match.</dd> 
<dt><b>E_REQUEST_DENIED</b></dt> 
<dd>The menu driver could not process the request.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions. The support for mouse events is <i>ncurses</i> specific.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>getch</b>(3NCURSES), <b>menu</b>(3MENU)</p>
