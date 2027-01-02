---
title: "SDLx::Text(3)"
name: "sdlx-text"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-text/"
description: "SDLx::Text – SDL extension for manipulating text"
---

<p>SDLx::Text – SDL extension for manipulating text</p> <h2>CATEGORY</h2>
<p>Extension</p> <h2>SYNOPSIS</h2>
<pre><code>    use SDL;
    use SDLx::App; 
    use SDLx::Text;
    
    my $app = SDLx::App-&gt;new;
    my $message = SDLx::Text-&gt;new;
    $message-&gt;write_to( $app, "Hello, World!" );
    $app-&gt;update;</code></pre><h2>DESCRIPTION</h2>
<p>The standard SDL API for handling fonts and rendering text is full of quirks and and low-level functions scattered all over the place. This is a sugar layer meant to let you easily handle text in your SDL apps.</p> <h2>CONSTRUCTION</h2> <h3>new</h3> <h3>new ( %attributes )</h3>
<p>Instantiates a new SDLx::Text object. All attributes are optional:</p>

<pre>    my $text = SDLx::Text-&gt;new(
            font    =&gt; '/path/to/my/font.ttf',
            color   =&gt; [255, 255, 255], # &quot;white&quot;
            size    =&gt; 24,
            x       =&gt; 0,
            y       =&gt; 0,
            h_align =&gt; 'left',
            shadow  =&gt; 1,
            bold    =&gt; 1,
            text    =&gt; 'All your base are belong to us.'
    );
</pre>
<p>Please check the accessors below for more information on each attribute. All values shown above are the <b>default values</b>, except for &quot;text&quot;, which defaults to &quot;undef&quot;; and &quot;font&quot;, which if not provided will load the &quot;Gentium Basic&quot; free font (see &quot;&quot;COPYRIGHT &amp; LICENSE&quot;&quot; for more information).</p> <h2>ACCESSORS</h2>
<p>All accessors below can be used to get and set their respective attributes. For example:</p>

<pre>   my $font_size = $obj-&gt;size;   # gets the font size
   $obj-&gt;size( 42 );             # sets a new font size
</pre>
<p>Unless otherwise noticed, all accessors return their current value, after being set.</p> <h3>x</h3>
<p>Gets/sets the left (x) positioning of the text to be rendered, relative to whatever surface you are placing it into. Note that if you set the &quot;h_align&quot; property to anything other than '&quot;left&quot;', the text might not start exactly where you set &quot;x&quot; to be, but relative to that value.</p>
<p>Default value is 0, meaning leftmost corner.</p> <h3>y</h3>
<p>Gets/sets the top (y) positioning of the text to be rendered, relative to whatever surface you are placing it into.</p>
<p>Default value is 0, meaning top.</p> <h3>h_align</h3>
<p>Gets/sets the horizontal alignment of the text to be rendered relative to whatever surface you are placing it into. Available alignments are '&quot;left&quot;', '&quot;right&quot;' and '&quot;center&quot;'. Default is '&quot;left&quot;'.</p> <h3>color</h3>
<p>Gets/sets the text color. The color is an array reference in &quot;[R, G, B]&quot; or &quot;[R, G, B, A]&quot; format. See SDL::Color for more information on colors.</p> <h3>size</h3>
<p>Gets/sets the font size.</p> <h3>font</h3>
<p>Pass it a string containing the path to your desired font to use it. Fonts can be in TTF, OTF or FON formats. Generates an exception if the font cannot be loaded.</p>
<p>Returns the SDL::TTF::Font object representing the font.</p> <h3>shadow</h3>
<p>Set this to true to create a nice 3D shadow effect on the rendered text. This is achieved by creating another version of the text below the original one, at a given offset.</p> <h3>shadow_color</h3>
<p>Set the RGB color array for the shadow. Defaults to black ( &quot;[0,0,0]&quot; ).</p> <h3>shadow_offset</h3>
<p>Sets the offset in which to display the shadow. Defaults to 1, meaning 1 pixel below and 1 pixel to the right of the original text.</p> <h3>Setting the Font Style</h3>
<p>The following accessors can be used to set a rendering file for the <b>loaded</b> font. They will only work for the current font, so if you change fonts, make sure to apply your modifiers again. A single font can have more than one modifier applied to it, eg:</p>

<pre>  my $text = SDLx::Text-&gt;new;
  $text-&gt;bold(1);
  $text-&gt;italic(1);
</pre>
<p>Set them to a true value to enable, false to disable.</p>
<p><i>normal</i></p>
<p>Sets the font style to normal.</p>
<p><i>bold</i></p>
<p>Sets the font style to bold.</p>
<p><i>italic</i></p>
<p>Sets the font style to italic.</p>
<p><i>underline</i></p>
<p>Sets the font style to underline.</p>
<p><b>Note</b>: Due to libSDL design and depending on the chosen font, sometimes the underline may be outside of the generated text surface, and thus not visible when blitted to the screen. In these cases, you should probably turn off the option and draw your own underlines in the target surface.</p>
<p><i>strikethrough</i></p>
<p>Sets the font style to strikethrough.</p>
<p><b>Note</b>: Due to libSDL design and depending on the chosen font, sometimes the strikethrough may be outside of the generated text surface, and thus not visible when blitted to the screen. In these cases, you should probably turn off the option and draw your own strikethroughs in the target surface.</p> <h2>METHODS</h2> <h3>text( $some_text )</h3>
<p>Sets the text to be displayed by the SDLx::Text object. If you call it without any arguments, you'll get the current text string:</p>

<pre>   my $string = $obj-&gt;text();
</pre>
<p>Otherwise, text() will return the SDLx::Text object itself, so you can easily chain this method around.</p>

<pre>    my $obj = SDLx::Text-&gt;new-&gt;text( &quot;Hello, Dave.&quot; );
</pre>
<p>Note that this will happen even if it's an empty string, or undef. <b>You pass an argument, you get an object</b>.</p>
<p>Text will always be rendered as utf8, so you can pass any string containing regular ASCII or valid utf8 characters.</p> <h3>write_to( $target_surface )</h3> <h3>write_to( $target_surface, &quot;text to write&quot; )</h3>
<p>Renders the text onto $target_surface (usually the app itself). The text string may be passed as a parameter, otherwise it will use whatever is already set (via the new() or text() methods.</p> <h3>write_xy( $target_surface, $x, $y )</h3> <h3>write_xy( $target_surface, $x, $y, $text )</h3>
<p>Same as write_to(), but will render the text using the given top (y) and left (x) coordinates.</p> <h2>READ-ONLY ATTRIBUTES</h2>
<p>As you set or update your text, font or size, SDLx::Text updates the surface that represents it. You don't usually need to worry about this at all, and we strongly recommend you use the &quot;METHODS&quot;&quot; in &quot; above to render your text.</p>
<p>If however you need to know how tall or wide the rendered text will be (in pixels), or if you want to retrieve the surface so you can manipulate and render it yourself, you can use the following getters:</p> <h3>surface</h3>
<p>Returns the underlying surface representing the text itself. You probably don't need this, unless you're doing something really funky.</p> <h3>w</h3>
<p>Shortcut to see the width of the underlying surface representing the text.</p> <h3>h</h3>
<p>Shortcut to see the height of the underlying surface representing the text.</p> <h3>font_filename</h3>
<p>Returns the file name for the loaded font. Use font() to get the font object itself, or to set a new font.</p> <h2>ERRORS AND DIAGNOSTICS</h2>
<ul> <li>&quot;SDL_ttf support has not been compiled&quot; <p>In order to render text in SDL you must have enabled SDL_ttf while building Alien::SDL.</p> </li> <li>&quot;Cannot init TTF: &lt;some error&gt;&quot; <p>In order to load fonts and render text, we need to initialize SDL::TTF - that is, in case it hasn't been initialized already. The error above will appear in the rare event of any problem during initialization.</p> </li> <li>&quot;Error opening font: &lt;some error&gt;&quot; <p>The font file you set either via font( 'font.ttf' ) or during construction could not be loaded. The file may not exist in the given path, have wrong permissions, be corrupted, or of an unsupported format. Please refer the &quot;&lt;some error&gt;&quot; message in the message itself for further information.</p> </li> <li>&quot;TTF rendering error: &lt;some error&gt;&quot; <p>When you call text(), it renders the provided string onto an internal SDL::Surface object. If there was any problem rendering the text, this message will appear.</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to the bug tracker. We will be notified, and then you'll automatically be notified of progress on your bug as we make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc SDLx::Text
</pre> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This module ships with a default font, &quot;<i>Gentium Basic</i>&quot;, Copyright 2003-2008 SIL International (http://sil.org), released under the SIL Open Font License 1.1 (OFL). The font is available for use in free and commercial products, with some minor restrictions. Please read the &quot;OFL.txt&quot; and &quot;OFL-FAQ.txt&quot; for further information.</p> <h2>SEE ALSO</h2>
<p>SDL, SDLx::App, SDL::TTF</p>
