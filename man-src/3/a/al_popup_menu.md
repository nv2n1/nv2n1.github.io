---
title: "al_popup_menu(3)"
name: "al_popup_menu"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_popup_menu/"
description: "al_popup_menu – Allegro 5 API"
---

<p>al_popup_menu – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
bool al_popup_menu(ALLEGRO_MENU *popup, ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Displays a context menu next to the mouse cursor. The menu must have been created with al_create_popup_menu(3alleg5). It generates events just like a regular display menu does. It is possible that the menu will be canceled without any selection being made.</p>
<p>The display parameter indicates which window the menu is associated with (when you process the menu click event), but does not actually affect where the menu is located on the screen.</p>
<p>Returns true if the context menu was displayed.</p> <p><i>Note:</i> On Linux this function will fail if any of the mouse keys are held down. I.e. it will only reliably work if you handle it in ALLEGRO_MOUSE_BUTTON_UP events and even then only if that event corresponds to the final mouse button that was pressed.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_create_popup_menu(3alleg5)</p>
