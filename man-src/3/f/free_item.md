---
title: "free_item(3)"
name: "free_item"
section: "3"
letter: "f"
url: "/docs/linux/man/3-free_item/"
description: "new_item, free_item – create and destroy menu items"
---

<p><b>new_item</b>, <b>free_item</b> - create and destroy menu items</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
ITEM *new_item(const char *name, const char *description);
int free_item(ITEM *item);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>new_item</b> allocates a new item and initializes it from the <b>name</b> and <b>description</b> pointers. Please notice that the item stores only the pointers to the name and description. Those pointers must be valid during the lifetime of the item. So you should be very careful with names or descriptions allocated on the stack of some routines. <br/> The function <b>free_item</b> de-allocates an item. Please notice that it is the responsibility of the application to release the memory for the name or the description of the item.</p> <h2>RETURN VALUE</h2>
<p>The function <b>new_item</b> returns <i>NULL</i> on error. It sets <b>errno</b> according to the function's failure:</p>
<dl> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred, e.g., malloc failure.</dd>
</dl>
<p>The function <b>free_item</b> returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_CONNECTED</b></dt> 
<dd>Item is connected to a menu.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
