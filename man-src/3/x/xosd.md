---
title: "xosd(3)"
name: "xosd"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd/"
description: "xosd – X on-screen display library"
---

<p>xosd – X on-screen display library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
xosd* xosd_create(int number_lines);
int xosd_uninit (xosd* osd);
int xosd_display (xosd* osd, int line,
                  xosd_command command, ...);
int xosd_is_onscreen(xosd* osd);
int xosd_wait_until_no_display(xosd* osd);
int xosd_hide (xosd* osd);
int xosd_show (xosd* osd);
int xosd_set_pos (xosd* osd, xosd_pos pos);
int xosd_set_vertical_offset (xosd* osd, int offset);
int xosd_set_horizontal_offset (xosd* osd, int offset);
int xosd_set_align (xosd* osd, xosd_align align)
int xosd_set_shadow_offset (xosd* osd, int shadow_offset);
int xosd_set_timeout (xosd* osd, int timeout);
int xosd_set_font (xosd* osd, char* font);
int xosd_set_colour (xosd* osd, char* colour);
int xosd_get_colour (xosd* osd,
                     int* red, int* green, int* blue);
int xosd_scroll (xosd* osd, int lines);
int xosd_get_number_lines (xosd* osd); 
int screen_count(xosd *osd); 
xosd* xosd_clone(xosd *osd2); 
int xosd_monitor(xosd *osd, int monitor); 
int xosd_set_shadow_direction(xosd *osd, int shadow_direction);
int display_info();</code></pre><h2>DESCRIPTION</h2>
<p>xosd is a library for displaying an on-screen display (like the one on many TVs) on your X display. Each function should have it's own manpage.</p>
<p>The latest version can be found on http://www.ignavus.net/software.html</p>
<p>It is distributed under the GNU General Public License.</p>
 <h2>BUGS</h2>
<p>No known bugs at the moment. There are probably functions that aren't listed here.</p>
<p>Bug reports can be sent to tnw13@cosc.canterbury.ac.nz</p>
 <h2>EXAMPLE</h2>
<pre>#include &lt;xosd.h&gt;
int main (int argc, char *argv[])
{
	xosd *osd;
	osd = xosd_create (1);
	xosd_set_font(osd, &quot;fixed&quot;);
	xosd_set_colour(osd, &quot;LawnGreen&quot;);
	xosd_set_timeout(osd, 3);
	xosd_set_shadow_offset(osd, 1);
	
	xosd_display (osd, 0, XOSD_string, &quot;Example XOSD output&quot;);
	xosd_wait_until_no_display(osd);
	xosd_uninit (osd);
	return EXIT_SUCCESS;
}</pre>
 <h2>AUTHOR</h2>
<p>Martijn van de Streek &lt;martijn@foodfight.org&gt;, Some patching by Malcolm Valentine &lt;farkit@iprimus.com.au&gt; and Tim Wright &lt;tim@ignavus.net&gt;.</p>
<p>xosd was written by Andre Renaud &lt;andre@ignavus.net&gt; and is maintained by Tim Wright &lt;tim@ignavus.net&gt;.</p> <h2>SEE ALSO</h2>
<p>More information on the X OSD Library and its author can be found on http://www.ignavus.net/software.html. Each function has its own man-page. See there for more information.</p>
