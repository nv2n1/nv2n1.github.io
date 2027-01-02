---
title: "SDL::TTF(3)"
name: "sdl-ttf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-ttf/"
description: "SDL::TTF – True Type Font functions (libfreetype)"
---

<p>SDL::TTF – True Type Font functions (libfreetype)</p> <h2>CATEGORY</h2>
<p>TTF</p> <h2>CONSTANTS</h2>
<p>The constants are exported by default. You can avoid this by doing:</p>

<pre> use SDL::TTF ();
</pre>
<p>and access them directly:</p>

<pre> SDL::TTF::TTF_HINTING_NORMAL;
</pre>
<p>Available constants for &quot;hinting&quot;:</p>
<ul> <li>TTF_HINTING_NORMAL</li> <li>TTF_HINTING_LIGHT</li> <li>TTF_HINTING_MONO</li> <li>TTF_HINTING_NONE</li>
</ul>
<p>Available constants for &quot;style&quot;:</p>
<ul> <li>TTF_STYLE_NORMAL</li> <li>TTF_STYLE_BOLD</li> <li>TTF_STYLE_ITALIC</li> <li>TTF_STYLE_UNDERLINE</li> <li>TTF_STYLE_STRIKETHROUGH</li>
</ul> <h2>METHODS</h2> <h3>General methods</h3>
<p><i>linked_version</i></p>

<pre> my $version = SDL::TTF::linked_version();
</pre>
<p>This gives you the SDL::Version object which SDL_ttf lib is used on the system. No prior initialization needs to be done before these function is called.</p>
<p>Example:</p>

<pre> use SDL::TTF;
 use SDL::Version;
 
 my $version = SDL::TTF::linked_version();
 
 printf(&quot;got version: %d.%d.%d\n&quot;, $version-&gt;major, $version-&gt;minor, $version-&gt;patch);
</pre>
<p><i>compile_time_version</i></p>

<pre> my $version = SDL::TTF::compile_time_version();
</pre>
<p>This gives you the SDL::Version object which SDL_ttf was present at compile time.</p>
<p><i>init</i></p>

<pre> my $success = SDL::TTF::init();
</pre>
<p>Initialize the truetype font API. This must be called before using other functions in this library, except SDL::TTF::was_init and SDL::TTF::linked_version. SDL does not have to be initialized before this call.</p>
<p>Returns: 0 on success, -1 on any error.</p>
<p><i>was_init</i></p>

<pre> my $was_init = SDL::TTF::was_init();
</pre>
<p>Query the initialization status of the truetype font API. You may, of course, use this before SDL::TTF::init to avoid initializing twice in a row. Or use this to determine if you need to call SDL::TTF::quit.</p>
<p><i>quit</i></p>

<pre> SDL::TTF::quit();
</pre>
<p>Shutdown and cleanup the truetype font API. After calling this the SDL::TTF functions should not be used, excepting SDL::TTF::was_init. You may, of course, use SDL::TTF::init to use the functionality again</p> <h3>Management functions</h3>
<p><i>open_font</i></p>

<pre> my $font = SDL::TTF::open_font($font_file, $point_size);
</pre>
<p>Load file for use as a font, at the given size. This is actually &quot;SDL::TTF::open_font_index(..., ..., $index = 0)&quot;. This can load TTF, OTF and FON files.</p>
<p>Returns: a SDL::TTF::Font object. &quot;undef&quot; is returned on errors.</p>
<p>Example:</p>

<pre> use SDL::TTF;
 use SDL::TTF::Font;
 
 my $font = SDL::TTF::open_font('arial.ttf', 24);
</pre>
<p><i>open_font_index</i></p>

<pre> my $font = SDL::TTF::open_font($font_file, $point_size, $face_index);
</pre>
<p>This is the same as SDL::TTF::open_font, except you can specify the face index of a font file containing multiple faces. This can load TTF and FON files.</p>
<p><i>open_font_RW</i></p>

<pre> my $font = SDL::TTF::open_font_RW($rwops_object, $free, $point_size);
</pre>
<p>This is the same as SDL::TTF::open_font, except you can pass an SDL::RWOps-object. If you pass true as $free, the SDL::RWOps-object will be freed by SDL_ttf library. Don't do this, perl will free this object for you.</p>
<p>Example:</p>

<pre> my $font = SDL::TTF::open_font_RW(SDL::RWOps-&gt;new_file($font_file, 'r'), 0, 24);
</pre>
<p><i>open_font_index_RW</i></p>

<pre> my $font = SDL::TTF::open_font_index_RW($rwops_object, $free, $point_size, $face_index);
</pre>
<p>This is the same as SDL::TTF::open_font_index, except you can pass an SDL::RWOps-object. If you pass true as $free, the SDL::RWOps-object will be freed by SDL_ttf library. Don't do this, perl will free this object for you.</p> <h3>Attributes</h3>
<p><i>Global attributes</i></p>
<p>byte_swapped_unicode</p>

<pre> SDL::TTF::byte_swapped_unicode( $bool );
</pre>
<p>This function tells SDL_ttf whether UNICODE (2 bytes per character) text is generally byteswapped. A &quot;UNICODE_BOM_NATIVE&quot; or &quot;UNICODE_BOM_SWAPPED&quot; character in a string will temporarily override this setting for the remainder of that string, however this setting will be restored for the next one. The default mode is non-swapped, native endianness of the CPU.</p>
<p><i>Font style</i></p>
<p>get_font_style</p>

<pre> SDL::TTF::get_font_style($font);
</pre>
<p>Returns: The style as a bitmask composed of the following masks:</p>
<ul> <li>TTF_STYLE_NORMAL</li> <li>TTF_STYLE_BOLD</li> <li>TTF_STYLE_ITALIC</li> <li>TTF_STYLE_UNDERLINE</li> <li>TTF_STYLE_STRIKETHROUGH (since SDL_ttf 2.0.10)</li>
</ul>
<p>Example:</p>

<pre> my $style = SDL::TTF::get_font_style($font);
 
 print(&quot;normal\n&quot;)        if $style == TTF_STYLE_NORMAL;
 print(&quot;bold\n&quot;)          if $style  &amp; TTF_STYLE_BOLD;
 print(&quot;italic\n&quot;)        if $style  &amp; TTF_STYLE_ITALIC;
 print(&quot;underline\n&quot;)     if $style  &amp; TTF_STYLE_UNDERLINE;
 print(&quot;strikethrough\n&quot;) if $style  &amp; TTF_STYLE_STRIKETHROUGH;
</pre>
<p>set_font_style</p>

<pre> SDL::TTF::set_font_style($font, $style);
</pre>
<p>Set the rendering style of the loaded font.</p>
<p><b>Note</b>: &quot;TTF_STYLE_UNDERLINE&quot; may cause surfaces created by &quot;SDL::TTF::render_glyph_*&quot; functions to be extended vertically, downward only, to encompass the underline if the original glyph metrics didn't allow for the underline to be drawn below. This does not change the math used to place a glyph using glyph metrics. On the other hand &quot;TTF_STYLE_STRIKETHROUGH&quot; doesn't extend the glyph, since this would invalidate the metrics used to position the glyph when blitting, because they would likely be extended vertically upward. There is perhaps a workaround, but it would require programs to be smarter about glyph blitting math than they are currently designed for. Still, sometimes the underline or strikethrough may be outside of the generated surface, and thus not visible when blitted to the screen. In this case, you should probably turn off these styles and draw your own strikethroughs and underlines.</p>
<p>get_font_outline</p>

<pre> my $outline = SDL::TTF::get_font_outline($font);
</pre>
<p>Get the current outline width of the font, in pixels.</p>
<p><b>Note</b>: at least SDL_ttf 2.0.10 needed</p>
<p>set_font_outline</p>

<pre> SDL::TTF::set_font_outline($font, $outline);
</pre>
<p>Set the outline pixel width of the loaded font. Use 0(zero) to turn off outlining.</p>
<p><b>Note</b>: at least SDL_ttf 2.0.10 needed</p>
<p><i>Font settings</i></p>
<p>get_font_hinting</p>

<pre> my $hinting = SDL::TTF::get_font_hinting($font);
</pre>
<p>Get the current hinting setting of the loaded font.</p>
<p><b>Note</b>: at least SDL_ttf 2.0.10 needed</p>
<p>Returns the hinting type matching one of the following defined values:</p>
<ul> <li>TTF_HINTING_NORMAL</li> <li>TTF_HINTING_LIGHT</li> <li>TTF_HINTING_MONO</li> <li>TTF_HINTING_NONE</li>
</ul>
<p>set_font_hinting</p>

<pre> SDL::TTF::set_font_hinting($font, $hinting);
</pre>
<p>Set the hinting of the loaded font. You should experiment with this setting if you know which font you are using beforehand, especially when using smaller sized fonts. If the user is selecting a font, you may wish to let them select the hinting mode for that font as well.</p>
<p><b>Note</b>: at least SDL_ttf 2.0.10 needed</p>
<p>Example:</p>

<pre> SDL::TTF::set_font_hinting($font, TTF_HINTING_LIGHT);
</pre>
<p>get_font_kerning</p>

<pre> my $kerning_enabled = SDL::TTF::get_font_kerning($font);
</pre>
<p>Get the current kerning setting of the loaded font.</p>
<p>Returns: 0(zero) if kerning is disabled. A non-zero value is returned when enabled. The default for a newly loaded font is enabled(1).</p>
<p><b>Note</b>: at least SDL_ttf 2.0.10 needed</p>
<p><b>Note</b>: This function returns wrong values: See &lt;http://bugzilla.libsdl.org/show_bug.cgi?id=973&gt;</p>
<p>set_font_kerning</p>

<pre> SDL::TTF::set_font_kerning($font, $kerning_enabled);
</pre>
<p>Set whether to use kerning when rendering the loaded font. This has no effect on individual glyphs, but rather when rendering whole strings of characters, at least a word at a time. Perhaps the only time to disable this is when kerning is not working for a specific font, resulting in overlapping glyphs or abnormal spacing within words.</p>
<p>Pass 0 to disable kerning, 1 to enable.</p>
<p><b>Note</b>: at least SDL_ttf 2.0.10 needed</p>
<p><i>Font metrics</i></p>
<p>font_height</p>

<pre> my $font_height = SDL::TTF::font_height($font);
</pre>
<p>Get the maximum pixel height of all glyphs of the loaded font. You may use this height for rendering text as close together vertically as possible, though adding at least one pixel height to it will space it so they can't touch. Remember that SDL_ttf doesn't handle multiline printing, so you are responsible for line spacing, see the SDL::TTF::font_line_skip as well.</p>
<p>font_ascent</p>

<pre> my $font_ascent = SDL::TTF::font_ascent($font);
</pre>
<p>Get the maximum pixel ascent of all glyphs of the loaded font. This can also be interpreted as the distance from the top of the font to the baseline. It could be used when drawing an individual glyph relative to a top point, by combining it with the glyph's &quot;maxy&quot; metric to resolve the top of the rectangle used when blitting the glyph on the screen.</p>
<p>Example:</p>

<pre> my ($minx, $maxx, $miny, $maxy, $advance) = @{ SDL::TTF::glyph_metrics($font, &quot;\0M&quot;) };
 $rect-&gt;y( $top + SDL::TTF::font_ascent($font) - $maxy );
</pre>
<p>font_descent</p>

<pre> my $font_descent = SDL::TTF::font_descent($font);
</pre>
<p>Get the maximum pixel descent of all glyphs of the loaded font. This can also be interpreted as the distance from the baseline to the bottom of the font. It could be used when drawing an individual glyph relative to a bottom point, by combining it with the glyph's &quot;maxy&quot; metric to resolve the top of the rectangle used when blitting the glyph on the screen.</p>
<p>Example:</p>

<pre> my ($minx, $maxx, $miny, $maxy, $advance) = @{ SDL::TTF::glyph_metrics($font, &quot;\0M&quot;) };
 $rect-&gt;y( $bottom - SDL::TTF::font_descent($font) - $maxy );
</pre>
<p>font_line_skip</p>

<pre> my $font_line_skip = SDL::TTF::font_line_skip($font);
</pre>
<p>Get the recommended pixel height of a rendered line of text of the loaded font. This is usually larger than the SDL::TTF::font_height of the font.</p>
<p><i>Face attributes</i></p>
<p>font_faces</p>

<pre> my $font_faces = SDL::TTF::font_faces($font);
</pre>
<p>Get the number of faces (&quot;sub-fonts&quot;) available in the loaded font. This is a count of the number of specific fonts (based on size and style and other typographical features perhaps) contained in the font itself.</p>
<p>font_face_is_fixed_width</p>

<pre> my $font_face_is_fixed_width = SDL::TTF::font_face_is_fixed_width($font);
</pre>
<p>Test if the current font face of the loaded font is a fixed width font. Fixed width fonts are monospace, meaning every character that exists in the font is the same width, thus you can assume that a rendered string's width is going to be the result of &quot;glyph_width * string_length&quot;.</p>
<p>Returns: &quot;&gt;0&quot; if font is a fixed width font. 0 if not a fixed width font.</p>
<p>font_face_family_name</p>

<pre> my $font_face_family_name = SDL::TTF::font_face_family_name($font);
</pre>
<p>Get the current font face family name from the loaded font. This information is not for every font available.</p>
<p>Example:</p>

<pre> my $font = SDL::TTF::open_font('arialuni.ttf', 8);
 
 printf(&quot;%s\n&quot;, SDL::TTF::font_face_family_name($font)); # will print &quot;Arial Unicode MS&quot;
</pre>
<p>font_face_style_name</p>

<pre> my $font_face_style_name = SDL::TTF::font_face_style_name($font);
</pre>
<p>Get the current font face style name from the loaded font. This information is not for every font available.</p>
<p>Example:</p>

<pre> my $font = SDL::TTF::open_font('arialuni.ttf', 8);
 
 printf(&quot;%s\n&quot;, SDL::TTF::font_face_style_name($font)); # will print &quot;Regular&quot;
</pre>
<p><i>Glyphs</i></p>
<p>glyph_is_provided</p>

<pre> my $glyph_is_provided = SDL::TTF::glyph_is_provided($font, $unicode_char);
</pre>
<p>Get the status of the availability of the glyph from the loaded font.</p>
<p>Returns: the index of the glyph in font, or 0 for an undefined character code.</p>
<p><b>Note</b>: You have to pass this unicode character either as UTF16/UCS-2 big endian without BOM, or with BOM as UTF16/UCS-2 big/little endian.</p>
<p><b>Note</b>: at least SDL_ttf 2.0.10 needed</p>
<p>Example:</p>

<pre> print(&quot;We have this char!\n&quot;) if SDL::TTF::glyph_is_provided($font, &quot;\0M&quot;);
</pre>
<p>glyph_metrics</p>

<pre> my @glyph_metrics = @{ SDL::TTF::glyph_metrics($font, $unicode_char) };
</pre>
<p>Get desired glyph metrics of the UNICODE char from the loaded font.</p>
<p>See also: The FreeType2 Documentation Tutorial &lt;http://freetype.sourceforge.net/freetype2/docs/tutorial/step2.html&gt;</p>
<p><b>Note</b>: You have to pass this unicode character either as UTF16/UCS-2 big endian without BOM, or with BOM as UTF16/UCS-2 big/little endian.</p>
<p>Example:</p>

<pre> my ($minx, $maxx, $miny, $maxy, $advance) = @{ SDL::TTF::glyph_metrics($font, &quot;\0M&quot;) };
</pre>
<p><i>Text metrics</i></p>
<p>size_text</p>

<pre> my ($width, $height) = @{ SDL::TTF::size_text($font, $text) };
</pre>
<p>Calculate the resulting surface size of the LATIN1 encoded text rendered using $font. No actual rendering is done, however correct kerning is done to get the actual width. The height returned is the same as you can get using SDL::TTF::font_height.</p>
<p>size_utf8</p>

<pre> my ($width, $height) = @{ SDL::TTF::size_utf8($font, $text) };
</pre>
<p>Calculate the resulting surface size of the UTF8 encoded text rendered using $font. No actual rendering is done, however correct kerning is done to get the actual width. The height returned in h is the same as you can get using SDL::TTF::font_height.</p>
<p>Note that the first example uses the same text as in the LATIN1 example, that is because plain ASCII is UTF8 compatible.</p>
<p>Examples:</p>

<pre> ($width, $height) = @{ SDL::TTF::size_utf8($font, 'Hello World!') }; # plain text, if your script is in utf8 or ansi-format
 
 # or
 
 ($width, $height) = @{ SDL::TTF::size_utf8($font, &quot;\xE4\xBB\x8A\xE6\x97\xA5\xE3\x81\xAF&quot;) }; # utf8 hex-data
 
 # or
 
 use Unicode::String;
 my $unicode       = utf8($data_from_somewhere);
 ($width, $height) = @{ SDL::TTF::size_utf8($font, $unicode-&gt;utf8) }; # utf8 via Unicode::String
</pre>
<p>size_unicode</p>

<pre> my ($width, $height) = @{ SDL::TTF::size_unicode($font, $text) };
</pre>
<p>Calculate the resulting surface size of the UNICODE encoded text rendered using $font. No actual rendering is done, however correct kerning is done to get the actual width. The height returned in h is the same as you can get using SDL::TTF::font_height.</p>
<p>$text has to be:</p>
<dl> 
<dt>UTF16BE without BOM</dt> 
<dd>&quot;hello&quot; will look like &quot;\0h\0e\0l\0l\0o&quot;</dd> 
<dt>UTF16BE with BOM</dt> 
<dd>&quot;hello&quot; will look like &quot;\xFE\xFF\0h\0e\0l\0l\0o&quot;</dd> 
<dt>UTF16LE with BOM</dt> 
<dd>&quot;hello&quot; will look like &quot;\xFF\xFEh\0e\0l\0l\0o\0&quot;</dd>
</dl>
<p>You may use Unicode::String for this.</p> <h3>Font Rendering</h3>
<p><i>Solid</i></p>
<p>render_glyph_solid</p>

<pre> my $surface = SDL::TTF::render_glyph_solid($font, $char, $color);
</pre>
<p>Render the unicode encoded char onto a new surface, using the Solid mode. After that you can blit this surface to your display-surface.</p>
<p><b>Note</b>: The unicode char has to be passed exactly like for SDL::TTF::size_unicode.</p>
<p><b>Note</b>: See space-character bug &lt;http://bugs.debian.org/cgi-bin/bugreport.cgi?bug=374062&gt;. You have to upgrade libfreetype2 to at least version 2.3.5</p>
<p>render_text_solid</p>

<pre> my $surface = SDL::TTF::render_text_solid($font, $text, $color);
</pre>
<p>Render the LATIN1 encoded text onto a new surface, using the Solid mode. After that you can blit this surface to your display-surface.</p>
<p><b>Note</b>: See space-character bug &lt;http://bugs.debian.org/cgi-bin/bugreport.cgi?bug=374062&gt;. You have to upgrade libfreetype2 to at least version 2.3.5</p>
<p>Example:</p>

<pre> use SDL;
 use SDL::Rect;
 use SDL::Video;
 use SDL::Color;
 use SDL::TTF;
 use SDL::TTF::Font;
 SDL::init(SDL_INIT_VIDEO);
 SDL::TTF::init();
 my $display = SDL::Video::set_video_mode(640, 480, 32, SDL_SWSURFACE);
 my $font    = SDL::TTF::open_font('somefont.ttf', '24');
 die 'Coudnt make font '. SDL::get_error if !$font;
 my $surface = SDL::TTF::render_text_solid($font, 'Hello!', SDL::Color-&gt;new(0xFF,0xFF,0xFF));
 SDL::Video::blit_surface($surface, SDL::Rect-&gt;new(0, 0, 640, 480), $display, SDL::Rect-&gt;new(10, 10, 640, 480));
 SDL::Video::update_rect($display, 0, 0, 0, 0);
 SDL::delay(5000);
</pre>
<p>render_utf8_solid</p>

<pre> my $surface = SDL::TTF::render_utf8_solid($font, $text, $color);
</pre>
<p>Render the UTF8 encoded text onto a new surface, using the Solid mode. After that you can blit this surface to your display-surface.</p>
<p><b>Note</b>: See space-character bug &lt;http://bugs.debian.org/cgi-bin/bugreport.cgi?bug=374062&gt;. You have to upgrade libfreetype2 to at least version 2.3.5</p>
<p>render_unicode_solid</p>

<pre> my $surface = SDL::TTF::render_unicode_solid($font, $text, $color);
</pre>
<p>Render the unicode encoded text onto a new surface, using the Solid mode. After that you can blit this surface to your display-surface.</p>
<p><b>Note</b>: The unicode test has to be passed exactly like for SDL::TTF::size_unicode.</p>
<p><b>Note</b>: See space-character bug &lt;http://bugs.debian.org/cgi-bin/bugreport.cgi?bug=374062&gt;. You have to upgrade libfreetype2 to at least version 2.3.5</p>
<p><i>Shaded</i></p>
<p>render_glyph_shaded</p>

<pre> my $surface = SDL::TTF::render_glyph_shaded($font, $char, $color, $background_color);
</pre>
<p>Render the unicode encoded char onto a new surface. The surface is filled with $background_color. After that you can blit this surface to your display-surface.</p>
<p><b>Note</b>: The unicode char has to be passed exactly like for SDL::TTF::size_unicode.</p>
<p>render_text_shaded</p>

<pre> my $surface = SDL::TTF::render_text_shaded($font, $text, $color, $background_color);
</pre>
<p>Render the LATIN1 encoded text onto a new surface. The surface is filled with $background_color. After that you can blit this surface to your display-surface.</p>
<p>Example:</p>

<pre> use SDL;
 use SDL::Video;
 use SDL::Color;
 use SDL::TTF;
 use SDL::TTF::Font;
 
 SDL::init(SDL_INIT_VIDEO);
 
 SDL::TTF::init();
 my $display = SDL::Video::set_video_mode(640, 480, 32, SDL_SWSURFACE);
 my $font    = SDL::TTF::open_font('arial.ttf', '24');
 my $white   = SDL::Color-&gt;new(0xFF, 0xFF, 0xFF);
 my $black   = SDL::Color-&gt;new(0x00, 0x00, 0x00);
 my $surface = SDL::TTF::render_text_solid($font, 'Hello!', $white, $black);
 
 SDL::Video::blit_surface($surface, SDL::Rect-&gt;new(0, 0, 640, 480), $display, SDL::Rect-&gt;new(10, 10, 640, 480));
 SDL::Video::update_rect($display, 0, 0, 0, 0);
 
 SDL::delay(5000);
</pre>
<p>render_utf8_shaded</p>

<pre> my $surface = SDL::TTF::render_utf8_shaded($font, $text, $color, $background_color);
</pre>
<p>Render the UTF8 encoded text onto a new surface. The surface is filled with $background_color. After that you can blit this surface to your display-surface.</p>
<p>render_unicode_shaded</p>

<pre> my $surface = SDL::TTF::render_unicode_shaded($font, $text, $color, $background_color);
</pre>
<p>Render the unicode encoded text onto a new surface. The surface is filled with $background_color. After that you can blit this surface to your display-surface.</p>
<p><b>Note</b>: The unicode text has to be passed exactly like for SDL::TTF::size_unicode.</p>
<p><i>Blended</i></p>
<p>render_glyph_blended</p>

<pre> my $surface = SDL::TTF::render_glyph_blended($font, $char, $color);
</pre>
<p>Render the unicode encoded char onto a new surface. After that you can blit this surface to your display-surface.</p>
<p><b>Note</b>: The unicode char has to be passed exactly like for SDL::TTF::size_unicode.</p>
<p>render_text_blended</p>

<pre> my $surface = SDL::TTF::render_text_blended($font, $text, $color);
</pre>
<p>Render the LATIN1 encoded text onto a new surface. After that you can blit this surface to your display-surface.</p>
<p>Example:</p>

<pre> use SDL;
 use SDL::Video;
 use SDL::Color;
 use SDL::TTF;
 use SDL::TTF::Font;
 
 SDL::init(SDL_INIT_VIDEO);
 
 SDL::TTF::init();
 
 my $display = SDL::Video::set_video_mode(640, 480, 32, SDL_SWSURFACE);
 my $font    = SDL::TTF::open_font('arial.ttf', '24');
 my $surface = SDL::TTF::render_text_blended($font, 'Hello!', SDL::Color-&gt;new(0xFF,0xFF,0xFF));
 
 SDL::Video::blit_surface($surface, SDL::Rect-&gt;new(0, 0, 640, 480), $display, SDL::Rect-&gt;new(10, 10, 640, 480));
 SDL::Video::update_rect($display, 0, 0, 0, 0);
 
 SDL::delay(5000);
</pre>
<p>render_utf8_blended</p>

<pre> my $surface = SDL::TTF::render_utf8_blended($font, $text, $color);
</pre>
<p>Render the UTF8 encoded text onto a new surface. After that you can blit this surface to your display-surface.</p>
<p>render_unicode_blended</p>

<pre> my $surface = SDL::TTF::render_unicode_blended($font, $text, $color);
</pre>
<p>Render the unicode encoded text onto a new surface. After that you can blit this surface to your display-surface.</p>
<p><b>Note</b>: The unicode char has to be passed exactly like for SDL::TTF::size_unicode.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>SEE ALSO</h2>
<p>SDL::TTF::Font, Unicode::String, SDL::Video, SDL::Surface</p>
