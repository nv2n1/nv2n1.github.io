---

title: "exconfig(3)"
name: "exconfig"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exconfig/"
description: "exconfig – Using the configuration routines. Allegro game programming library."
---

<p>exconfig – Using the configuration routines. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exconfig</p><h2>DESCRIPTION</h2>
<p>This is a very simple program showing how to use the Allegro configuration (ini file) routines. A first look at the example shows nothing more than a static graphic and the wait for a key press. However, the way this graphic is displayed is configured through a custom exconfig.ini file which is loaded manually. From this file the example obtains parameters like fullscreen/windowed mode, a specific graphic resolution to set up, which graphic to show, how to blit it on the screen, etc.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>RGB</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>blit</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>font</b>(3alleg4), <b>get_config_argv</b>(3alleg4), <b>get_config_int</b>(3alleg4), <b>get_config_string</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>line</b>(3alleg4), <b>load_bitmap</b>(3alleg4), <b>makecol</b>(3alleg4), <b>pop_config_state</b>(3alleg4), <b>push_config_state</b>(3alleg4), <b>readkey</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_config_file</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>stretch_blit</b>(3alleg4), <b>textout_centre_ex</b>(3alleg4), <b>textprintf_centre_ex</b>(3alleg4), <b>ustrdup</b>(3alleg4), <b>ustricmp</b>(3alleg4)</p>
