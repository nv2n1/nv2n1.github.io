---
title: "menu(3)"
name: "menu"
section: "3"
letter: "m"
url: "/docs/linux/man/3-menu/"
description: "menu – present menus in curses windows"
---

<p><b>menu</b> - present menus in <i>curses</i> windows</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>menu</b> library provides terminal-independent facilities for composing menu systems on character-cell terminals. The library includes: item routines, which create and modify menu items; and menu routines, which group items into menus, display menus on the screen, and handle interaction with the user.</p>
<p>The <b>menu</b> library uses the <b>curses</b> libraries, and a curses initialization routine such as <b>initscr</b> must be called before using any of these functions. To use the <b>menu</b> library, link with the options <b>-lmenu -lcurses</b>.</p> <h3>Current Default Values for Item Attributes</h3>
<p>The <b>menu</b> library maintains a default value for item attributes. You can get or set this default by calling the appropriate <b>get_</b> or <b>set_</b> routine with a <i>NULL</i> item pointer. Changing this default with a <b>set_</b> function affects future item creations, but does not change the rendering of items already created.</p> <h3>Routine Name Index</h3>
<p>The following table lists each <b>menu</b> routine and the name of the manual page on which it is described.</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>curses</b> Routine Name</td> <td>Manual Page Name</td> </tr> <tr> <td>current_item</td> <td><b>menu_current</b>(3MENU)</td> </tr> <tr> <td>free_item</td> <td><b>menu_new</b>(3MENU)</td> </tr> <tr> <td>free_menu</td> <td><b>new</b>(3MENU)</td> </tr> <tr> <td>item_count</td> <td><b>items</b>(3MENU)</td> </tr> <tr> <td>item_description</td> <td><b>menu_name</b>(3MENU)</td> </tr> <tr> <td>item_index</td> <td><b>menu_current</b>(3MENU)</td> </tr> <tr> <td>item_init</td> <td><b>hook</b>(3MENU)</td> </tr> <tr> <td>item_name</td> <td><b>menu_name</b>(3MENU)</td> </tr> <tr> <td>item_opts</td> <td><b>menu_opts</b>(3MENU)</td> </tr> <tr> <td>item_opts_off</td> <td><b>menu_opts</b>(3MENU)</td> </tr> <tr> <td>item_opts_on</td> <td><b>menu_opts</b>(3MENU)</td> </tr> <tr> <td>item_term</td> <td><b>hook</b>(3MENU)</td> </tr> <tr> <td>item_userptr</td> <td><b>menu_userptr</b>(3MENU)</td> </tr> <tr> <td>item_value</td> <td><b>menu_value</b>(3MENU)</td> </tr> <tr> <td>item_visible</td> <td><b>menu_visible</b>(3MENU)</td> </tr> <tr> <td>menu_back</td> <td><b>attributes</b>(3MENU)</td> </tr> <tr> <td>menu_driver</td> <td><b>driver</b>(3MENU)</td> </tr> <tr> <td>menu_fore</td> <td><b>attributes</b>(3MENU)</td> </tr> <tr> <td>menu_format</td> <td><b>format</b>(3MENU)</td> </tr> <tr> <td>menu_grey</td> <td><b>attributes</b>(3MENU)</td> </tr> <tr> <td>menu_init</td> <td><b>hook</b>(3MENU)</td> </tr> <tr> <td>menu_items</td> <td><b>items</b>(3MENU)</td> </tr> <tr> <td>menu_mark</td> <td><b>mark</b>(3MENU)</td> </tr> <tr> <td>menu_opts</td> <td><b>opts</b>(3MENU)</td> </tr> <tr> <td>menu_opts_off</td> <td><b>opts</b>(3MENU)</td> </tr> <tr> <td>menu_opts_on</td> <td><b>opts</b>(3MENU)</td> </tr> <tr> <td>menu_pad</td> <td><b>attributes</b>(3MENU)</td> </tr> <tr> <td>menu_pattern</td> <td><b>pattern</b>(3MENU)</td> </tr> <tr> <td>menu_request_by_name</td> <td><b>requestname</b>(3MENU)</td> </tr> <tr> <td>menu_request_name</td> <td><b>requestname</b>(3MENU)</td> </tr> <tr> <td>menu_spacing</td> <td><b>spacing</b>(3MENU)</td> </tr> <tr> <td>menu_sub</td> <td><b>win</b>(3MENU)</td> </tr> <tr> <td>menu_term</td> <td><b>hook</b>(3MENU)</td> </tr> <tr> <td>menu_userptr</td> <td><b>userptr</b>(3MENU)</td> </tr> <tr> <td>menu_win</td> <td><b>win</b>(3MENU)</td> </tr> <tr> <td>new_item</td> <td><b>menu_new</b>(3MENU)</td> </tr> <tr> <td>new_menu</td> <td><b>new</b>(3MENU)</td> </tr> <tr> <td>pos_menu_cursor</td> <td><b>cursor</b>(3MENU)</td> </tr> <tr> <td>post_menu</td> <td><b>post</b>(3MENU)</td> </tr> <tr> <td>scale_menu</td> <td><b>win</b>(3MENU)</td> </tr> <tr> <td>set_current_item</td> <td><b>menu_current</b>(3MENU)</td> </tr> <tr> <td>set_item_init</td> <td><b>hook</b>(3MENU)</td> </tr> <tr> <td>set_item_opts</td> <td><b>menu_opts</b>(3MENU)</td> </tr> <tr> <td>set_item_term</td> <td><b>hook</b>(3MENU)</td> </tr> <tr> <td>set_item_userptr</td> <td><b>menu_userptr</b>(3MENU)</td> </tr> <tr> <td>set_item_value</td> <td><b>menu_value</b>(3MENU)</td> </tr> <tr> <td>set_menu_back</td> <td><b>attributes</b>(3MENU)</td> </tr> <tr> <td>set_menu_fore</td> <td><b>attributes</b>(3MENU)</td> </tr> <tr> <td>set_menu_format</td> <td><b>format</b>(3MENU)</td> </tr> <tr> <td>set_menu_grey</td> <td><b>attributes</b>(3MENU)</td> </tr> <tr> <td>set_menu_init</td> <td><b>hook</b>(3MENU)</td> </tr> <tr> <td>set_menu_items</td> <td><b>items</b>(3MENU)</td> </tr> <tr> <td>set_menu_mark</td> <td><b>mark</b>(3MENU)</td> </tr> <tr> <td>set_menu_opts</td> <td><b>menu_opts</b>(3MENU)</td> </tr> <tr> <td>set_menu_pad</td> <td><b>attributes</b>(3MENU)</td> </tr> <tr> <td>set_menu_pattern</td> <td><b>pattern</b>(3MENU)</td> </tr> <tr> <td>set_menu_spacing</td> <td><b>spacing</b>(3MENU)</td> </tr> <tr> <td>set_menu_sub</td> <td><b>win</b>(3MENU)</td> </tr> <tr> <td>set_menu_term</td> <td><b>hook</b>(3MENU)</td> </tr> <tr> <td>set_menu_userptr</td> <td><b>userptr</b>(3MENU)</td> </tr> <tr> <td>set_menu_win</td> <td><b>win</b>(3MENU)</td> </tr> <tr> <td>set_top_row</td> <td><b>menu_current</b>(3MENU)</td> </tr> <tr> <td>top_row</td> <td><b>menu_current</b>(3MENU)</td> </tr> <tr> <td>unpost_menu</td> <td><b>post</b>(3MENU)</td> </tr>
</table> <h2>RETURN VALUE</h2>
<p>Routines that return pointers return <i>NULL</i> on error. Routines that return an integer return one of the following error codes:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_BAD_STATE</b></dt> 
<dd>Routine was called from an initialization or termination function.</dd> 
<dt><b>E_NO_MATCH</b></dt> 
<dd>Character failed to match.</dd> 
<dt><b>E_NO_ROOM</b></dt> 
<dd>Menu is too large for its window.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No items are connected to the menu.</dd> 
<dt><b>E_NOT_POSTED</b></dt> 
<dd>The menu has not been posted.</dd> 
<dt><b>E_NOT_SELECTABLE</b></dt> 
<dd>The designated item cannot be selected.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The menu is already posted.</dd> 
<dt><b>E_REQUEST_DENIED</b></dt> 
<dd>The menu driver could not process the request.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_UNKNOWN_COMMAND</b></dt> 
<dd>The menu driver code saw an unknown request code.</dd>
</dl> <h2>NOTES</h2>
<p>The header file <i>menu.h</i> itself includes the header file <i>curses.h</i>.</p> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p>
<p>A menu facility was documented in SVr4.2's <i>Character User Interface Programming</i> document.</p>
<p>It is not part of X/Open Curses.</p>
<p>Aside from <i>ncurses</i>, there are few implementations:</p>
<ul> <li>systems based on SVr4 source code, e.g., Solaris.</li> <li>NetBSD curses.</li>
</ul> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for <i>ncurses</i> by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES) and related pages whose names begin “menu_” for detailed descriptions of the entry points.</p>
