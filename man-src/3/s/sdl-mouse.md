---
title: "SDL::Mouse(3)"
name: "sdl-mouse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-mouse/"
description: "SDL::Mouse – SDL Bindings for the Mouse device"
---

<p>SDL::Mouse – SDL Bindings for the Mouse device</p> <h2>CATEGORY</h2>
<p>Core, Mouse</p> <h2>CONSTANTS</h2>
<p>The constants for SDL::Mouse belong to SDL::Events/SDL::Event, under the export tag of ':state'.</p> <h2>METHODS</h2> <h3>warp_mouse</h3>
<pre> SDL::Mouse::warp_mouse( $x, $y );
</pre>
<p>Set the position of the mouse cursor (generates a mouse motion event). Even if the mouse is warped to where it currently is, a mouse motion event is generated.</p> <h3>set_cursor</h3>
<pre> SDL::Mouse::set_cursor( $cursor_object );
</pre>
<p>Sets the currently active cursor to the specified one. See SDL::Cursor for details on cursor objects. If the cursor is currently visible, the change will be immediately represented on the display. set_cursor() can be used to force cursor redraw, if this is desired for any reason.</p> <h3>get_cursor</h3>
<pre> my $cursor_object = SDL::Mouse::get_cursor;
</pre>
<p>Gets the currently active mouse cursor.</p> <h3>show_cursor</h3>
<pre> my $return = SDL::Mouse::show_cursor( $state );
</pre>
<p>Toggle whether or not the cursor is shown on the screen. Passing &quot;SDL_ENABLE&quot; displays the cursor and passing &quot;SDL_DISABLE&quot; hides it. The current state of the mouse cursor can be queried by passing &quot;SDL_QUERY&quot;, either &quot;SDL_DISABLE&quot; or &quot;SDL_ENABLE&quot; will be returned.</p>

<pre> use SDL;
 use SDL::Mouse;
 use SDL::Video;
 use SDL::Events ':state'; #For the constants
 SDL::init(SDL_INIT_VIDEO);
 SDL::Video::set_video_mode(640, 480, 16, SDL_SWSURFACE);
 printf(&quot;Cursor is %s\n&quot;, SDL::Mouse::show_cursor(SDL_QUERY) ? 'visible' : 'not visible');
 sleep(3);
 SDL::Mouse::show_cursor(SDL_DISABLE);
 printf(&quot;Cursor is %s\n&quot;, SDL::Mouse::show_cursor(SDL_QUERY) ? 'visible' : 'not visible');
 sleep(3);
 SDL::Mouse::show_cursor(SDL_ENABLE);
 printf(&quot;Cursor is %s\n&quot;, SDL::Mouse::show_cursor(SDL_QUERY) ? 'visible' : 'not visible');
 sleep(3);
</pre> <h2>SEE ALSO</h2>
<p>SDL::Cursor</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
