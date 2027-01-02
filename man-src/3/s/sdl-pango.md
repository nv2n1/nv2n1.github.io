---
title: "SDL::Pango(3)"
name: "sdl-pango"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-pango/"
description: "SDL::Pango – Text rendering engine"
---

<p>SDL::Pango – Text rendering engine</p> <h2>CATEGORY</h2>
<p>Pango</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;
 use SDL::Color;
 use SDL::Surface;
 use SDL::Overlay;
 use SDL::Rect;
 use SDL::Video;
 use SDL::PixelFormat;
 use SDL::Pango;
 use SDL::Pango::Context;
 
 SDL::Pango::init();
 
 my $context = SDL::Pango::Context-&gt;new;
 SDL::Pango::set_default_color($context, 0xA7C344FF, 0);
 SDL::Pango::set_markup($context, 'Hello &lt;b&gt;W&lt;span foreground="red"&gt;o&lt;/span&gt;&lt;i&gt;r&lt;/i&gt;&lt;u&gt;l&lt;/u&gt;d&lt;/b&gt;!', -1);
 SDL::init(SDL_INIT_VIDEO);
 
 my $display = SDL::Video::set_video_mode(640, 480, 32, SDL_SWSURFACE);
 my $bg      = SDL::Video::map_RGB($display-&gt;format, 0x12, 0x22, 0x45);
 SDL::Video::fill_rect($display, SDL::Rect-&gt;new(0, 0, 640, 480), $bg);
 my $surface = SDL::Pango::create_surface_draw($context);
 SDL::Video::blit_surface($surface, SDL::Rect-&gt;new(0, 0, 640, 480), $display, SDL::Rect-&gt;new(0, 0, 640, 480));
 
 SDL::Video::update_rect($display, 0, 0, 0, 0);
 SDL::delay(2000);</code></pre><h2>CONSTANTS</h2>
<p>The constants are exported by default. You can avoid this by doing:</p>

<pre> use SDL::Pango ();
</pre>
<p>and access them directly:</p>

<pre> SDL::Pango::SDLPANGO_DIRECTION_NEUTRAL;
</pre>
<p>or by choosing the export tags below:</p>
<p>Export tag: ':align'</p>
<dl> 
<dt>SDLPANGO_ALIGN_LEFT</dt> 
<dd>Left alignment</dd> 
<dt>SDLPANGO_ALIGN_CENTER</dt> 
<dd>Centered</dd> 
<dt>SDLPANGO_ALIGN_RIGHT</dt> 
<dd>Right alignment</dd>
</dl>
<p>Export tag: ':direction'</p>
<dl> 
<dt>SDLPANGO_DIRECTION_LTR</dt> 
<dd>Left to right</dd> 
<dt>SDLPANGO_DIRECTION_RTL</dt> 
<dd>Right to left</dd> 
<dt>SDLPANGO_DIRECTION_WEAK_LTR</dt> 
<dd>Left to right (weak)</dd> 
<dt>SDLPANGO_DIRECTION_WEAK_RTL</dt> 
<dd>Right to left (weak)</dd> 
<dt>SDLPANGO_DIRECTION_NEUTRAL</dt> 
<dd>Neutral</dd>
</dl> <h2>METHODS</h2> <h3>init</h3>
<pre> SDL::Pango::init();
</pre>
<p>Initialize the Glib and Pango API. This must be called before using other functions in this library, excepting SDL::Pango::was_init. SDL does not have to be initialized before this call.</p>
<p>Returns: always 0.</p> <h3>was_init</h3>
<pre> my $was_init = SDL::Pango::was_init();
</pre>
<p>Query the initialization status of the Glib and Pango API. You may, of course, use this before SDL::Pango::init to avoid initializing twice in a row.</p>
<p>Returns: Non-zero when already initialized. Zero when not initialized.</p> <h3>set_default_color</h3>
<pre> SDL::Pango::set_default_color($context, $foreground, $background);
 SDL::Pango::set_default_color($context, $r1, $g1, $b1, $a1, $r2, $g2, $b2, $a2);
</pre>
<p>Sets default foreground and background color when rendering text and markup.</p>
<p>You can call it with either 2 color-parameters (32-bit RRGGBBAA values), or with 4 separate values for foreground and 4 separate values for background.</p> <h3>set_minimum_size</h3>
<pre> SDL::Pango::set_minimum_size($context, $width, $height);
</pre>
<p>Sets the minimum size of the drawing rectangle.</p> <h3>set_text</h3>
<pre> SDL::Pango::set_text($context, $text, $length);
 SDL::Pango::set_text($context, $text, $length, $alignment);
</pre>
<p>Set plain text to context. Text must be utf-8. $length chars will be rendered, pass -1 to render the whole text.</p>
<p>$alignment can be:</p>
<ul> <li>SDLPANGO_ALIGN_LEFT (default)</li> <li>SDLPANGO_ALIGN_CENTER</li> <li>SDLPANGO_ALIGN_RIGHT</li>
</ul> <h3>set_markup</h3>
<pre> SDL::Pango::set_markup($context, $text, $length);
</pre>
<p>Set markup text to context. Text must be utf-8. $length chars will be rendered, pass -1 to render the whole text.</p>
<p>See PangoMarkupFormat &lt;http://library.gnome.org/devel/pango/unstable/PangoMarkupFormat.html&gt; for a description about the markup format.</p> <h3>get_layout_width</h3>
<pre> my $w = SDL::Pango::get_layout_width($context);
</pre>
<p>Returns the width of the resulting surface of the given text/markup for this context.</p> <h3>get_layout_height</h3>
<pre> my $h = SDL::Pango::get_layout_height($context);
</pre>
<p>Returns the height of the resulting surface of the given text/markup for this context.</p> <h3>set_base_direction</h3>
<pre> SDL::Pango::set_base_direction($context, $direction);
</pre>
<p>Sets the direction of the text to either left-to-right or right-to-left.</p>
<p>See &quot;CONSTANTS&quot;.</p> <h3>set_dpi</h3>
<pre> SDL::Pango::set_dpi($context, $dpi_x, $dpi_y);
</pre>
<p>Sets the DPI (dots per inch) for this context. Default is 96.</p> <h3>set_language</h3>
<pre> SDL::Pango::set_language($context, $language);
</pre>
<p>Sets the language name for this context.</p>
<p>See ISO639-2 &lt;http://www.loc.gov/standards/iso639-2/php/code_list.php&gt;.</p>
<p>Example:</p>

<pre> SDL::Pango::set_language($context, &quot;en&quot;);
</pre> <h3>draw</h3>
<pre> SDL::Pango::draw($context, $display, $x, $y);
</pre>
<p>Draws the text or markup to an existing surface at position $x/$y.</p> <h3>set_surface_create_args</h3>
<pre> SDL::Pango::set_surface_create_args($context, $flags, $bits, $r_mask, $g_mask, $b_mask, $a_mask);
</pre>
<p>Sets the argument that are used when creating a surface via SDL::Pango::create_surface_draw.</p>
<p>Example:</p>

<pre> SDL::Pango::set_surface_create_args(
     $context, 
     SDL_SWSURFACE, 
     32, 
     0xFF000000, 
     0x00FF0000, 
     0x0000FF00, 
     0x000000FF
 );
</pre> <h3>create_surface_draw</h3>
<pre> my $surface = SDL::Pango::create_surface_draw($context);
</pre>
<p>Creates a new surface and draws the text/markup. You can specify the attributes of the surfaces using SDL::Pango::set_surface_create_args.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>SEE ALSO</h2>
<p>SDL::Pango::Context, SDL::Video, SDL::Surface, SDL::TTF</p>
