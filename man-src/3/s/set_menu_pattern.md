---
title: "set_menu_pattern(3)"
name: "set_menu_pattern"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_menu_pattern/"
description: "set_menu_pattern, menu_pattern – set and get a menu's pattern buffer"
---

<p><b>set_menu_pattern</b>, <b>menu_pattern</b> - set and get a menu's pattern buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_menu_pattern(MENU *menu, const char *pattern);
char *menu_pattern(const MENU *menu);</code></pre><h2>DESCRIPTION</h2>
<p>Every menu has an associated pattern match buffer. As input events that are printable characters come in, they are appended to this match buffer and tested for a match, as described in <b>driver</b>(3MENU).</p>
<p>The function <b>set_menu_pattern</b> sets the pattern buffer for the given menu and tries to find the first matching item. If it succeeds, that item becomes current; if not, the current item does not change.</p>
<p>The function <b>menu_pattern</b> returns the pattern buffer of the given <i>menu</i>.</p> <h2>RETURN VALUE</h2>
<p>The function <b>menu_pattern</b> returns a pointer, which is <i>NULL</i> if the <i>menu</i> parameter is <i>NULL</i>. Otherwise, it is a pointer to a string which is empty if no pattern has been set. It does not set <b>errno</b>.</p>
<p>The function <b>set_menu_pattern</b> may return the following error codes:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_BAD_STATE</b></dt> 
<dd>Routine was called from an initialization or termination function.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No items are connected to menu.</dd> 
<dt><b>E_NO_MATCH</b></dt> 
<dd>Character failed to match.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
