---
title: "set_menu_spacing(3)"
name: "set_menu_spacing"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_menu_spacing/"
description: "set_menu_spacing, menu_spacing – set and get spacing between menu items."
---

<p><b>set_menu_spacing</b>, <b>menu_spacing</b> - set and get spacing between menu items.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_menu_spacing(MENU *menu,
                     int spc_description,
                     int spc_rows,
                     int spc_columns);
int menu_spacing(const MENU *menu,
                 int* spc_description,
                 int* spc_rows,
                 int* spc_columns);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_menu_spacing</b> sets the spacing information for the menu. Its parameters provide the description and the size (in rows and columns).</p>
<dl> 
<dt><i>spc_description</i></dt> 
<dd>controls the number of spaces between an item name and an item description. It must not be larger than <b>TABSIZE</b>. The menu system puts in the middle of this spacing area the pad character. The remaining parts are filled with spaces.</dd> 
<dt><i>spc_rows</i></dt> 
<dd>controls the number of rows that are used for an item. It must not be larger than 3. The menu system inserts the blank lines between item rows, these lines will contain the pad character in the appropriate positions.</dd> 
<dt><i>spc_columns</i></dt> 
<dd>controls the number of blanks between columns of items. It must not be larger than <b>TABSIZE</b>. A value of 0 for all the spacing values resets them to the default, which is 1 for all of them.</dd>
</dl>
<p>The function <b>menu_spacing</b> returns the spacing information for the menu. If a pointer is <i>NULL</i>, the corresponding information is simply not returned.</p> <h2>RETURN VALUE</h2>
<p>Both routines return <b>E_OK</b> on success. <b>set_menu_spacing</b> may return <b>E_POSTED</b> if the menu is posted, or <b>E_BAD_ARGUMENT</b> if one of the spacing values is out of range.</p> <h2>PORTABILITY</h2>
<p>These routines are specific to <i>ncurses</i>. They were not supported on Version 7, BSD or System V implementations. It is recommended that any code depending on them be conditioned using NCURSES_VERSION.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>curses_variables</b>(3NCURSES), <b>menu</b>(3MENU)</p>
