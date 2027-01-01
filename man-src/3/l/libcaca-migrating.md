---
title: "libcaca-migrating(3)"
name: "libcaca-migrating"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcaca-migrating/"
description: "libcaca-migrating – Migrating from libcaca 0.x to the 1.0 API"
---

<p>libcaca-migrating – Migrating from libcaca 0.x to the 1.0 API</p>
<p>This section will guide you through the migration of a <i>libcaca</i> 0.x application to the latest API version.</p> <h2>Overview</h2>
<p>The most important change in the 1.0 API of <i>libcaca</i> is the object-oriented design. See these two examples for a rough idea of what changed:</p>

<pre>#include &lt;caca.h&gt;
/* libcaca program - 0.x API */
int main(void)
{
    /* Initialise libcaca */
    caca_init();
    /* Set window title */
    caca_set_window_title(&quot;Window&quot;);
    /* Choose drawing colours */
    caca_set_color(CACA_COLOR_BLACK,
                   CACA_COLOR_WHITE);
    /* Draw a string at (0, 0) */
    caca_putstr(0, 0, &quot;Hello world!&quot;);
    /* Refresh display */
    caca_refresh();
    /* Wait for a key press event */
    caca_wait_event(CACA_EVENT_KEY_PRESS);
    /* Clean up library */
    caca_end();
    return 0;
}</pre>

<pre>#include &lt;caca.h&gt;
/* libcaca program - 1.0 API */
int main(void)
{
    /* Initialise libcaca */
    caca_canvas_t *cv;
    caca_display_t *dp;
    dp = caca_create_display(NULL);
    cv = caca_get_canvas(dp);
    /* Set window title */
    caca_set_display_title(dp, &quot;Window&quot;);
    /* Choose drawing colours */
    caca_set_color_ansi(cv, CACA_BLACK,
                            CACA_WHITE);
    /* Draw a string at (0, 0) */
    caca_put_str(cv, 0, 0, &quot;Hello world!&quot;);
    /* Refresh display */
    caca_refresh_display();
    /* Wait for a key press event */
    caca_get_event(dp, CACA_EVENT_KEY_PRESS,
                   NULL, -1);
    /* Clean up library */
    caca_free_display(dp);
    return 0;
}
</pre>

<p>Note the following important things:</p>

<dl> 
<dt>•</dt> 
<dd>Most functions now take an object handle as their first argument.</dd>
</dl> <h2>Migration strategy</h2>
<p>You have two ways to migrate your application to use <i>libcaca</i> 1.x:</p>

<ul> <li>Port your code using the function equivalence list. This is the preferred way because new functions are thread safe and offer much more features to both the programmer and the end user.</li> <li>Use the legacy compatibility layer.</li>
</ul>
<p>Using the compatibility layer is as easy as adding the following three lines:</p>

<pre>#include &lt;caca.h&gt;
/* libcaca program - 0.x API */
...</pre>

<pre>#include &lt;caca.h&gt;
#ifdef CACA_API_VERSION_1
#   include &lt;caca0.h&gt;
#endif
/* libcaca program - 0.x API */
...
</pre>

<p>The modified code is guaranteed to build both with <i>libcaca</i> 0.x and <i>libcaca</i> 1.0.</p> <h2>Function equivalence list</h2> <h3>Basic functions</h3>
<ul> <li><b>caca_init()</b>: use <b>caca_create_canvas()</b> to create a <i>libcaca</i> canvas, followed by <b>caca_create_display()</b> to attach a <i>libcaca</i> display to it. Alternatively, <b>caca_create_display()</b> with a NULL argument will create a canvas automatically.</li> <li><b>caca_set_delay()</b>: use <b>caca_set_display_time()</b>.</li> <li><b>caca_get_feature()</b>: deprecated.</li> <li><b>caca_set_feature()</b>: deprecated, see <b>caca_set_dither_antialias()</b>, <b>caca_set_dither_color()</b> and caca_set_dither_mode() instead.</li> <li><b>caca_get_feature_name()</b>: deprecated, see caca_get_dither_mode_list(), <b>caca_get_dither_antialias_list()</b> and <b>caca_get_dither_color_list()</b> instead.</li> <li><b>caca_get_rendertime()</b>: use <b>caca_get_display_time()</b>.</li> <li><b>caca_get_width()</b>: use <b>caca_get_canvas_width()</b>.</li> <li><b>caca_get_height()</b>: use <b>caca_get_canvas_height()</b>.</li> <li><b>caca_set_window_title()</b>: use <b>caca_set_display_title()</b>.</li> <li><b>caca_get_window_width()</b>: use <b>caca_get_display_width()</b>.</li> <li><b>caca_get_window_height()</b>: use <b>caca_get_display_height()</b>.</li> <li><b>caca_refresh()</b>: use <b>caca_refresh_display()</b>.</li> <li><b>caca_end()</b>: use <b>caca_free_display()</b> to detach the <i>libcaca</i> display, followed by <b>caca_free_canvas()</b> to free the underlying <i>libcaca</i> canvas. Alternatively, if the canvas was created by <b>caca_create_display()</b>, it will be automatically destroyed by <b>caca_free_display()</b>.</li>
</ul> <h3>Event handling</h3>
<ul> <li><b></b><b>caca_get_event()</b><b></b><b>: unchanged, but the event information retrieval changed a lot.</b></li> <li><b>caca_wait_event()</b>: use <b>caca_get_event()</b> with a timeout argument of <b>-1</b>.</li> <li><b></b><b>caca_get_mouse_x()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_get_mouse_y()</b><b></b><b>: unchanged.</b></li>
</ul> <h3>Character printing</h3>
<ul> <li><b>caca_set_color()</b>: use <b>caca_set_color_ansi()</b> or <b>caca_set_color_argb()</b>.</li> <li><b>caca_get_fg_color()</b>: use <b>caca_get_attr()</b>.</li> <li><b>caca_get_bg_color()</b>: use <b>caca_get_attr()</b>.</li> <li><b>caca_get_color_name()</b>: this function is now deprecated due to major uselessness.</li> <li><b>caca_putchar()</b>: use <b>caca_put_char()</b>.</li> <li><b>caca_putstr()</b>: use <b>caca_put_str()</b>.</li> <li><b></b><b>caca_printf()</b><b></b><b>: unchanged.</b></li> <li><b>caca_clear()</b>: use <b>caca_clear_canvas()</b>.</li>
</ul> <h3>Primitives drawing</h3>
<p>These functions are almost unchanged, except for Unicode support and the fact that they now act on a given canvas.</p>

<ul> <li><b></b><b>caca_draw_line()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_draw_polyline()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_draw_thin_line()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_draw_thin_polyline()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_draw_circle()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_draw_ellipse()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_draw_thin_ellipse()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_fill_ellipse()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_draw_box()</b><b></b><b>: unchanged, but the argument meaning changed (width and height instead of corner coordinates).</b></li> <li><b></b><b>caca_draw_thin_box()</b><b></b><b>: use </b><b>caca_draw_thin_box()</b><b> or </b><b>caca_draw_cp437_box()</b><b>, also the argument meaning changed (width and height instead of corner coordinates).</b></li> <li><b></b><b>caca_fill_box()</b><b></b><b>: unchanged, but the argument meaning changed (width and height instead of corner coordinates).</b></li> <li><b></b><b>caca_draw_triangle()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_draw_thin_triangle()</b><b></b><b>: unchanged.</b></li> <li><b></b><b>caca_fill_triangle()</b><b></b><b>: unchanged.</b></li>
</ul> <h3>Mathematical functions</h3>
<ul> <li><b>caca_rand()</b>: unchanged, but the second argument is different, make sure you take that into account.</li> <li><b>caca_sqrt()</b>: this function is now deprecated, use your system's <b>sqrt()</b> call instead.</li>
</ul> <h3>Sprite handling</h3>
<p>The newly introduced canvases can have several frames. Sprites are hence completely deprecated.</p>

<ul> <li><b>caca_load_sprite()</b>: use caca_import_file().</li> <li><b>caca_get_sprite_frames()</b>: use <b>caca_get_frame_count()</b>.</li> <li><b>caca_get_sprite_width()</b>: use <b>caca_get_canvas_width()</b>.</li> <li><b>caca_get_sprite_height()</b>: use <b>caca_get_canvas_height()</b>.</li> <li><b>caca_get_sprite_dx()</b>: use <b>caca_get_canvas_handle_x()</b>.</li> <li><b>caca_get_sprite_dy()</b>: use <b>caca_get_canvas_handle_y()</b>.</li> <li><b>caca_draw_sprite()</b>: use <b>caca_set_frame()</b> and <b>caca_blit()</b>.</li> <li><b>caca_free_sprite()</b>: use <b>caca_free_canvas()</b>.</li>
</ul> <h3>Bitmap handling</h3>
<p>Bitmaps have been renamed to dithers, because these objects do not in fact store any pixels, they just have information on how bitmaps will be dithered.</p>

<ul> <li><b>caca_create_bitmap()</b>: use <b>caca_create_dither()</b>.</li> <li><b>caca_set_bitmap_palette()</b>: use <b>caca_set_dither_palette()</b>.</li> <li><b>caca_draw_bitmap()</b>: use <b>caca_dither_bitmap()</b>.</li> <li><b>caca_free_bitmap()</b>: use <b>caca_free_dither()</b>.</li>
</ul> <h2>Compilation</h2>
<p>The caca-config utility is deprecated in favour of the standard pkg-config interface:</p>

<pre>gcc -c foobar.c -o foobar.o `pkg-config --cflags caca`
gcc foobar.o -o foobar `pkg-config --libs caca`</pre>
<p>caca-config is still provided as a convenience tool but may be removed in the future.</p>
