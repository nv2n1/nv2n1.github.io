---
title: "SDLx::Rect(3)"
name: "sdlx-rect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-rect/"
description: "SDLx::Rect – SDL extension for storing and manipulating rectangular coordinates"
---

<p>SDLx::Rect – SDL extension for storing and manipulating rectangular coordinates</p> <h2>CATEGORY</h2>
<p>Extension</p> <h2>SYNOPSIS</h2>
<p>SDLx::Rect works as a SDL::Rect in the lower layer (SDL::*) but provides more methods to users.</p><pre><code>        use SDLx::Rect; #instead of SDL::Rect
        my $rect = SDLx::Rect-&gt;new( $x, $y, $w, $h); #same as SDL::Rect
        ...
        SDL::Video::fill_rect( .. , $rect, ...); # use like SDL::Rect</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SDLx::Rect&quot; object are used to store and manipulate rectangular areas. Rect objects are created from a combination of left (or x), top (or y), width (or w) and height (or h) values, just like raw &quot;SDL::Rect objects&quot;.</p>
<p>All &quot;SDLx::Rect&quot; methods that change either position or size of a Rect return <b>a new copy</b> of the Rect with the affected changes. The original Rect is <b>not</b> modified. If you wish to modify the current Rect object, you can use the equivalent &quot;in-place&quot; methods that do not return but instead affects the original Rect. These &quot;in-place&quot; methods are denoted with the &quot;ip&quot; suffix. Note that changing a Rect's attribute is <i>always</i> an in-place operation.</p> <h3>ATTRIBUTES</h3>
<p>All Rect attributes are accessors, meaning you can get them by name, and set them by passing a value:</p>

<pre>   $rect-&gt;left(15);
   $rect-&gt;left;       # 15
</pre>
<p>The Rect object has several attributes which can be used to resize, move and align the Rect.</p>
<ul> <li>width, w - gets/sets object's width</li> <li>height, h - gets/sets object's height</li> <li>left, x - moves the object left position to match the given coordinate</li> <li>top, y - moves the object top position to match the given coordinate</li> <li>bottom - moves the object bottom position to match the given coordinate</li> <li>right - moves the object right position to match the given coordinate</li> <li>centerx - moves the object's horizontal center to match the given coordinate</li> <li>centery - moves the object's vertical center to match the given coordinate</li>
</ul>
<p>Some of the attributes above can be fetched or set in pairs:</p>

<pre>  $rect-&gt;topleft(10, 15);   # top is now 10, left is now 15
  my ($width, $height) = $rect-&gt;size;
</pre>
<ul> <li>size - gets/sets object's size (width, height)</li> <li>topleft - gets/sets object's top and left positions</li> <li>midleft - gets/sets object's vertical center and left positions</li> <li>bottomleft - gets/sets object's bottom and left positions</li> <li>center - gets/sets object's center (horizontal(x), vertical(y))</li> <li>topright - gets/sets object's top and right positions</li> <li>midright - gets/sets object's vertical center and right positions</li> <li>bottomright - gets/sets object's bottom and right positions</li> <li>midtop - gets/sets object's horizontal center and top positions</li> <li>midbottom - gets/sets object's horizontal center and bottom positions</li>
</ul> <h3>METHODS</h3>
<p>Methods denoted as receiving Rect objects can receive either &quot;&lt;SDLx::Rect&quot;&gt; or raw &quot;&lt;SDL::Rect&quot;&gt; objects.</p>
<p><i>new ($left, </i><i>$top</i><i>, </i><i>$width</i><i>, </i><i>$height</i><i>)</i></p>
<p>Returns a new Rect object with the given coordinates. If any value is omitted (by passing undef), 0 is used instead.</p>
<p><i>copy</i></p>
<p><i>duplicate</i></p>
<p>Returns a new Rect object having the same position and size as the original</p>
<p><i>move(x, y)</i></p>
<p>Returns a new Rect that is moved by the given offset. The x and y arguments can be any integer value, positive or negative.</p>
<p><i>move_ip(x, y)</i></p>
<p>Same as &quot;&lt;move&quot;&gt; above, but moves the current Rect in place and returns nothing.</p>
<p><i>inflate(x, y)</i></p>
<p>Grows or shrinks the rectangle. Returns a new Rect with the size changed by the given offset. The rectangle remains centered around its current center. Negative values will return a shrunken rectangle instead.</p>
<p><i>inflate_ip(x, y)</i></p>
<p>Same as &quot;&lt;inflate&quot;&gt; above, but grows/shrinks the current Rect in place and returns nothing.</p>
<p><i>clamp($rect)</i></p>
<p>Returns a new Rect moved to be completely inside the Rect object passed as an argument. If the current Rect is too large to fit inside the passed Rect, it is centered inside it, but its size is not changed.</p>
<p><i>clamp_ip($rect)</i></p>
<p>Same as &quot;&lt;clamp&quot;&gt; above, but moves the current Rect in place and returns nothing.</p>
<p><i>clip($rect)</i></p>
<p>Returns a new Rect with the intersection between the two Rect objects, that is, returns a new Rect cropped to be completely inside the Rect object passed as an argument. If the two rectangles do not overlap to begin with, a Rect with 0 size is returned, in the original Rect's (x,y) coordinates.</p>
<p><i>clip_ip($rect)</i></p>
<p>Same as &quot;&lt;clip&quot;&gt; above, but crops the current Rect in place and returns nothing. As the original method, the Rect becomes zero-sized if the two rectangles do not overlap to begin with, retaining its (x, y) coordinates.</p>
<p><i>union($rect)</i></p>
<p>Returns a new rectangle that completely covers the area of the current Rect and the one passed as an argument. There may be area inside the new Rect that is not covered by the originals.</p>
<p><i>union_ip($rect)</i></p>
<p>Same as &quot;&lt;union&quot;&gt; above, but resizes the current Rect in place and returns nothing.</p>
<p><i>unionall( [$rect1, </i><i>$rect2</i><i>, ...] )</i></p>
<p>Returns the union of one rectangle with a sequence of many rectangles, passed as an ARRAY REF.</p>
<p><i>unionall_ip( [$rect1, </i><i>$rect2</i><i>, ...] )</i></p>
<p>Same as &quot;&lt;unionall&quot;&gt; above, but resizes the current Rect in place and returns nothing.</p>
<p><i>fit($rect)</i></p>
<p>Returns a new Rect moved and resized to fit the Rect object passed as an argument. The aspect ratio of the original Rect is preserved, so the new rectangle may be smaller than the target in either width or height.</p>
<p><i>fit_ip($rect)</i></p>
<p>Same as &quot;&lt;fit&quot;&gt; above, but moves/resizes the current Rect in place and returns nothing.</p>
<p><i>normalize</i></p>
<p>Corrects negative sizes, flipping width/height of the Rect if they have a negative size. No repositioning is made so the rectangle will remain in the same place, but the negative sides will be swapped. This method returns nothing.</p>
<p><i>contains($rect)</i></p>
<p>Returns true (non-zero) when the argument is completely inside the Rect. Otherwise returns undef.</p>
<p><i>collidepoint(x, y)</i></p>
<p>Returns true (non-zero) if the given point is inside the Rect, otherwise returns undef. A point along the right or bottom edge is not considered to be inside the rectangle.</p>
<p><i>colliderect($rect)</i></p>
<p>Returns true (non-zero) if any portion of either rectangles overlap (except for the top+bottom or left+right edges).</p>
<p><i>collidelist( [$rect1, </i><i>$rect2</i><i>, ...] )</i></p>
<p>Test whether the rectangle collides with any in a sequence of rectangles, passed as an ARRAY REF. The index of the first collision found is returned. Returns undef if no collisions are found.</p>
<p><i>collidelistall( [$rect1, </i><i>$rect2</i><i>, ...] )</i></p>
<p>Returns an ARRAY REF of all the indices that contain rectangles that collide with the Rect. If no intersecting rectangles are found, an empty list ref is returned.</p>
<p><i>collidehash( {key1 =&gt; </i><i>$rect1</i><i>, key2 =&gt; </i><i>$rect2</i><i>, ...} )</i></p>
<p>Receives a HASH REF and returns the a (key, value) list with the key and value of the first hash item that collides with the Rect. If no collisions are found, returns (undef, undef).</p>
<p><i>collidehashall( {key1 =&gt; </i><i>$rect1</i><i>, key2 =&gt; </i><i>$rect2</i><i>, ...} )</i></p>
<p>Returns a HASH REF of all the key and value pairs that intersect with the Rect. If no collisions are found an empty hash ref is returned.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to the bug tracker. I will be notified, and then you'll automatically be notified of progress on your bug as we make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc SDLx::Rect
</pre> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many thanks to the authors of pygame.rect, in which this particular module is heavily based.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perl, SDL, SDL::Rect, SDL::Game</p>
