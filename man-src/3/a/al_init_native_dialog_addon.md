---
title: "al_init_native_dialog_addon(3)"
name: "al_init_native_dialog_addon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_init_native_dialog_addon/"
description: "al_init_native_dialog_addon – Allegro 5 API"
---

<p>al_init_native_dialog_addon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
bool al_init_native_dialog_addon(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Initialise the native dialog addon.</p>
<p>Returns true on success, false on error.</p> <h2>SINCE</h2>
<p>5.0.9, 5.1.0</p> <p><i>Note:</i> Prior to Allegro 5.1.0 native dialog functions could be called without explicit initialisation, but that is now deprecated. Future functionality may require explicit initialisation. An exception is al_show_native_message_box(3alleg5), which may be useful to show an error message if Allegro fails to initialise.</p> <h2>SEE ALSO</h2>
<p>al_shutdown_native_dialog_addon(3alleg5)</p>
