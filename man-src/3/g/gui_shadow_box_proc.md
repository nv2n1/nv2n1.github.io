---

title: "gui_shadow_box_proc(3)"
name: "gui_shadow_box_proc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gui_shadow_box_proc/"
description: "gui_shadow_box_proc, gui_ctext_proc, gui_button_proc, gui_edit_proc, gui_list_proc, gui_text_list_proc – Hooks to customise the look and feel of Allegro dialogs."
---

<p>gui_shadow_box_proc, gui_ctext_proc, gui_button_proc, gui_edit_proc, gui_list_proc, gui_text_list_proc – Hooks to customise the look and feel of Allegro dialogs.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern int (*gui_shadow_box_proc)(int msg, struct DIALOG *d, int c);
extern int (*gui_ctext_proc)(int msg, struct DIALOG *d, int c);
extern int (*gui_button_proc)(int msg, struct DIALOG *d, int c);
extern int (*gui_edit_proc)(int msg, struct DIALOG *d, int c);
extern int (*gui_list_proc)(int msg, struct DIALOG *d, int c);
extern int (*gui_text_list_proc)(int msg, struct DIALOG *d, int c);</code></pre><h2>DESCRIPTION</h2>
<p>If set, these functions will be used by the standard Allegro dialogs. This allows you to customise the look and feel, much like gui_fg_color and gui_bg_color, but much more flexibly.</p>

 <h2>SEE ALSO</h2>
<p><b>alert</b>(3alleg4), <b>alert3</b>(3alleg4), <b>file_select_ex</b>(3alleg4), <b>gfx_mode_select</b>(3alleg4), <b>gui_fg_color</b>(3alleg4)</p>
