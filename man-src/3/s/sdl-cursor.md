---
title: "SDL::Cursor(3)"
name: "sdl-cursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-cursor/"
description: "SDL::Cursor – Mouse cursor structure"
---

<p>SDL::Cursor – Mouse cursor structure</p> <h2>CATEGORY</h2>
<p>Core, Mouse, Structure</p> <h2>SYNOPSIS</h2>
<pre><code> my $cursor = SDL::Cursor-&gt;new(
     \@data,
     \@mask,
     $width,
     $height,
     $hotspot_left,
     $hotspot_top
 );
 SDL::Mouse::set_cursor($cursor);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;SDL::Cursor&quot; module handles mouse cursors, and allows the developer to use custom-made cursors. Note that cursors can only be in black and white.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $cursor = SDL::Cursor-&gt;new(
     \@data, \@mask, $width, $height, $hotspot_left, $hotspot_top
 );
</pre>
<p>Create a cursor using the specified data and mask (in MSB format). The cursor is created in black and white according to the following:</p>

<pre> Data / Mask   Resulting pixel on screen
    0 / 1      White
    1 / 1      Black
    0 / 0      Transparent
    1 / 0      Inverted color if possible, black if not.
</pre>
<p>If you want to have color cursor, then this function is not for you. Instead, you should hide the cursor with SDL::Mouse::show_cursor(SDL_DISABLE). Then in your main loop, when you draw graphics, draw a &quot;SDL::Surface&quot; at the location of the mouse cursor.</p>
<p>Example:</p>

<pre> use SDL;
 use SDL::Video;
 use SDL::Mouse;
 use SDL::Cursor;
 SDL::init(SDL_INIT_VIDEO);
 SDL::Video::set_video_mode(640, 480, 16, SDL_SWSURFACE);
 my @data = (
     0b00000000,
     0b00111100,
     0b01111110,
     0b01111110,
     0b01111110,
     0b01111110,
     0b00111100,
     0b00000000
 );
 my @mask = (
     0b00111100,
     0b01111110,
     0b11100111,
     0b11000011,
     0b11000011,
     0b11100111,
     0b01111110,
     0b00111100
 );
 my $cursor = SDL::Cursor-&gt;new(\@data, \@mask, 8, 8, 0, 0);
 sleep(1);
 SDL::Mouse::set_cursor($cursor);
 sleep(5);
</pre>
<p>The width of cursors work in groups of 8. If the width is above 8, twice the amount of elements in @data and @mask are required. If the width is above 16, three times are required, and so on. For example, if you wanted a 9 pixel crosshair you might do the following:</p>

<pre> my @data = (
     0b00001000,0b00000000,
     0b00001000,0b00000000,
     0b00001000,0b00000000,
     0b00001000,0b00000000,
     0b11111111,0b10000000,
     0b00001000,0b00000000,
     0b00001000,0b00000000,
     0b00001000,0b00000000,
     0b00001000,0b00000000,
 );
 my @mask = @data;
 my $cursor = SDL::Cursor-&gt;new(\@data, \@mask, 9, 9, 4, 4);
</pre>
<p>The hotspot is offset by 4 pixels because a crosshair clicks from the center instead of the top left.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>SEE ALSO</h2>
<p>perl SDL::Mouse</p>
