---
title: "ALLEGRO_MENU_INFO(3)"
name: "allegro_menu_info"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_menu_info/"
description: "ALLEGRO_MENU_INFO – Allegro 5 API"
---

<p>ALLEGRO_MENU_INFO – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
typedef struct ALLEGRO_MENU_INFO {
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A structure that defines how to create a complete menu system. For standard menu items, the following format is used:</p>
<dl> 
 
<dd> <pre>   { caption, id, flags, icon }
    </pre> </dd>
</dl>
<p>For special items, these macros are helpful:</p>
<dl> 
 
<dd> <pre>ALLEGRO_START_OF_MENU(caption, id)
ALLEGRO_MENU_SEPARATOR
ALLEGRO_END_OF_MENU
    </pre> </dd>
</dl>
<p>A well-defined menu will begin with ALLEGRO_START_OF_MENU, contain one or more menu items, and end with ALLEGRO_END_OF_MENU. A menu may contain sub-menus. An example:</p>
<dl> 
 
<dd> <pre>ALLEGRO_MENU_INFO menu_info[] = {
   ALLEGRO_START_OF_MENU(&quot;&amp;File&quot;, 1),
      { &quot;&amp;Open&quot;, 2, 0, NULL },
      ALLEGRO_START_OF_MENU(&quot;Open &amp;Recent...&quot;, 3),
         { &quot;Recent 1&quot;, 4, 0, NULL },
         { &quot;Recent 2&quot;, 5, 0, NULL },
         ALLEGRO_END_OF_MENU,
      ALLEGRO_MENU_SEPARATOR,
      { &quot;E&amp;xit&quot;, 6, 0, NULL },
      ALLEGRO_END_OF_MENU,
   ALLEGRO_START_OF_MENU(&quot;&amp;Help&quot;, 7),
      {&quot;&amp;About&quot;, 8, 0, NULL },
      ALLEGRO_END_OF_MENU,
   ALLEGRO_END_OF_MENU
};
ALLEGRO_MENU *menu = al_build_menu(menu_info);
    </pre> </dd>
</dl>
<p>If you prefer, you can build the menu without the structure by using al_create_menu(3alleg5) and al_insert_menu_item(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_build_menu(3alleg5)</p>
