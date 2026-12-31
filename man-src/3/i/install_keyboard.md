---

title: "install_keyboard(3)"
name: "install_keyboard"
section: "3"
letter: "i"
url: "/docs/linux/man/3-install_keyboard/"
description: "install_keyboard – Installs the Allegro keyboard interrupt handler."
---

<p>install_keyboard – Installs the Allegro keyboard interrupt handler.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int install_keyboard();</code></pre><h2>DESCRIPTION</h2>
<p>Installs the Allegro keyboard interrupt handler. You must call this before using any of the keyboard input routines. Once you have set up the Allegro handler, you can no longer use operating system calls or C library functions to access the keyboard.</p>
<p>Note that on some platforms the keyboard won't work unless you have set a graphics mode, even if this function returns a success value before calling set_gfx_mode. This can happen in environments with graphic windowed modes, since Allegro usually reads the keyboard through the graphical window (which appears after the set_gfx_mode call). Example:</p>

<pre>   allegro_init();
   install_timer();
   install_keyboard();
   /* We are not 100% sure we can read the keyboard yet! */
   if (set_gfx_mode(GFX_AUTODETECT, 640, 480, 0, 0) != 0)
      abort_on_error(&quot;Couldn't set graphic mode!&quot;);
   
   /* Now we are guaranteed to be able to read the keyboard. */
   readkey();</pre> <h2>RETURN VALUE</h2>
<p>Returns zero on success, or a negative number on failure (but you may decide not to check the return value as this function is very unlikely to fail).</p>
 <h2>SEE ALSO</h2>
<p><b>remove_keyboard</b>(3alleg4), <b>poll_keyboard</b>(3alleg4), <b>key</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>readkey</b>(3alleg4), <b>ureadkey</b>(3alleg4), <b>keyboard_callback</b>(3alleg4), <b>keyboard_ucallback</b>(3alleg4), <b>keyboard_lowlevel_callback</b>(3alleg4), <b>three_finger_flag</b>(3alleg4), <b>key_led_flag</b>(3alleg4), <b>set_leds</b>(3alleg4), <b>set_keyboard_rate</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4)</p>
