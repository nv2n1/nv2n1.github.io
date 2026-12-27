---
title: "menu_opts_off(3)"
name: "menu_opts_off"
section: "3"
letter: "m"
url: "/docs/linux/man/3-menu_opts_off/"
description: "set_menu_opts, menu_opts_on, menu_opts_off, menu_opts – set and get menu options"
---

<p><b>set_menu_opts</b>, <b>menu_opts_on</b>, <b>menu_opts_off</b>, <b>menu_opts</b> - set and get menu options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_menu_opts(MENU *menu, Menu_Options opts);
Menu_Options menu_opts(const MENU *menu);
int menu_opts_on(MENU *menu, Menu_Options opts);
int menu_opts_off(MENU *menu, Menu_Options opts);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_menu_opts</b> sets all the given menu's option bits (menu option bits may be logically “or”-ed together).</p>
<p>The function <b>menu_opts_on</b> turns on the given option bits, and leaves others alone.</p>
<p>The function <b>menu_opts_off</b> turns off the given option bits, and leaves others alone.</p>
<p>The function <b>menu_opts</b> returns the menu's current option bits.</p>
<p>The following options are defined (all are on by default):</p>
<dl> 
<dt>O_ONEVALUE</dt> 
<dd>Only one item can be selected for this menu.</dd> 
<dt>O_SHOWDESC</dt> 
<dd>Display the item descriptions when the menu is posted.</dd> 
<dt>O_ROWMAJOR</dt> 
<dd>Display the menu in row-major order.</dd> 
<dt>O_IGNORECASE</dt> 
<dd>Ignore the case when pattern-matching.</dd> 
<dt>O_SHOWMATCH</dt> 
<dd>Move the cursor to within the item name while pattern-matching.</dd> 
<dt>O_NONCYCLIC</dt> 
<dd>Don't wrap around next-item and previous-item, requests to the other end of the menu.</dd> 
<dt>O_MOUSE_MENU</dt> 
<dd>If user clicks with the mouse and it does not fall on the currently active menu, push <b>KEY_MOUSE</b> and the <b>MEVENT</b> data back on the queue to allow processing in another part of the calling program.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Except for <b>menu_opts</b>, each routine returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The menu is already posted.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
