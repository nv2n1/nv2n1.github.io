---
title: "libcaca-tutorial(3)"
name: "libcaca-tutorial"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcaca-tutorial/"
description: "libcaca-tutorial – A libcaca tutorial"
---

<p>libcaca-tutorial – A libcaca tutorial</p>
<p>First, a very simple working program, to check for basic libcaca functionalities.</p>

<pre>#include &lt;caca.h&gt;
int main(void)
{
    caca_canvas_t *cv; caca_display_t *dp; caca_event_t ev;
    dp = caca_create_display(NULL);
    if(!dp) return 1;
    cv = caca_get_canvas(dp);
    caca_set_display_title(dp, &quot;Hello!&quot;);
    caca_set_color_ansi(cv, CACA_BLACK, CACA_WHITE);
    caca_put_str(cv, 0, 0, &quot;This is a message&quot;);
    caca_refresh_display(dp);
    caca_get_event(dp, CACA_EVENT_KEY_PRESS, &amp;ev, -1);
    caca_free_display(dp);
    return 0;
}</pre>
<p>What does it do?</p>
<ul> <li>Create a display. Physically, the display is either a window or a context in a terminal (ncurses, slang) or even the whole screen (VGA).</li> <li>Get the display's associated canvas. A canvas is the surface where everything happens: writing characters, sprites, strings, images... It is unavoidable. Here the size of the canvas is set by the display.</li> <li>Set the display's window name (only available in windowed displays, does nothing otherwise).</li> <li>Set the current canvas colours to black background and white foreground.</li> <li>Write the string &quot;This is a message&quot; onto the canvas, using the current colour pair.</li> <li>Refresh the display, causing the text to be effectively displayed.</li> <li>Wait for an event of type CACA_EVENT_KEY_PRESS.</li> <li>Free the display (release memory). Since it was created together with the display, the canvas will be automatically freed as well.</li>
</ul>
<p>You can then compile this code on an UNIX-like system using the following commans (requiring pkg-config and gcc):</p>

<pre>gcc `pkg-config --libs --cflags caca` example.c -o example
</pre>
