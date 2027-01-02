---
title: "SDLx::Sprite(3)"
name: "sdlx-sprite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-sprite/"
description: "SDLx::Sprite – interact with images quick and easily in SDL"
---

<p>SDLx::Sprite – interact with images quick and easily in SDL</p> <h2>CATEGORY</h2>
<p>Extension</p> <h2>SYNOPSIS</h2>
<pre><code>    use SDLx::Sprite;
    my $sprite = SDLx::Sprite-&gt;new;
    # loads image file into a SDL::Surface and
    # automatically sets a SDL::Rect inside with
    # that image's dimensions.
    $sprite-&gt;load('hero.png');
    # set sprite image transparency
    $sprite-&gt;alpha_key( $color );
    $sprite-&gt;alpha(0.5);
    # you can set and check the sprite position anytime
    say $sprite-&gt;x;   # rect-&gt;x shortcut accessor
    $sprite-&gt;y(30);   # rect-&gt;y shortcut accessor
    # read-only surface dimensions
    $sprite-&gt;w;   # width
    $sprite-&gt;h;   # height
    # you can also fetch the full rect
    # (think destination coordinates for -&gt;draw)
    my $rect = $sprite-&gt;rect;
    # you can get the surface object too if you need it
    my $surface = $sprite-&gt;surface;
    # rotation() 
    # if your SDL has gfx, rotation is also straightforward:
    $sprite-&gt;rotation( $degrees );
    $sprite-&gt;rotation( $degrees, $smooth );
    # add() / remove() NOT YET IMPLEMENTED
    # you can also attach other sprites to it
    $sprite-&gt;add( armor =&gt; $other_sprite );
    $sprite-&gt;remove('armor');
    # blits $sprite (and attached sprites) into $screen,
    # in the (x,y) coordinates of the sprite
    $sprite-&gt;draw($screen);
    # if you need to clip the original image/surface
    # before drawing it
    $sprite-&gt;clip-&gt;x(10);
    $sprite-&gt;clip-&gt;y(3);
    $sprite-&gt;clip-&gt;w(5);
    $sprite-&gt;clip-&gt;h(5);
    # ...or all at once:
    $sprite-&gt;clip($x,$y,$w,$h);
    # spawning can include almost all of the above:
    my $sprite = SDLx::Sprite-&gt;new(
              image   =&gt; 'hero.png',   # or surface =&gt; SDL::Surface
              rect    =&gt; SDL::Rect,    # or x =&gt; $x, y =&gt; $y
              clip    =&gt; SDL::Rect,
              alpha_key =&gt; SDL::Color, # or [$r, $g, $b]
              alpha     =&gt; 1,
              rotation  =&gt; 45, # degrees
         );</code></pre><h2>DESCRIPTION</h2>
<p>SDLx::Sprite is a SDL::Surface on steroids! It let's you quickly load, setup and interact with images in your SDL application, abstracting all the drudge code and letting you concentrate on your app's logic instead.</p>
<p>This module automatically creates and holds SDL::Rect objects for the source and destination surfaces, and provides several surface manipulation options like alpha blending and rotation.</p> <h2>WARNING! VOLATILE CODE AHEAD</h2>
<p>This is a new module and the API is subject to change without notice. If you care, please join the discussion on the #sdl IRC channel in <i>irc.perl.org</i>. All thoughts on further improving the API are welcome.</p>
<p>You have been warned :)</p> <h2>METHODS</h2> <h3>new</h3> <h3>new( %options )</h3>
<p>Creates a new SDLx::Sprite object. No option is mandatory. Available options are:</p>
<ul> <li>image =&gt; $filename <p>Uses $filename as source image for the Sprite's surface. See supported formats in SDL::Image. This option <b>cannot</b> be used together with the 'surface' option (see below).</p> </li> <li>surface =&gt; SDL::Surface <p>Uses the provided SDL::Surface object as source surface for this sprite, instead of creating one automatically. This option <b>cannot</b> be used together with the 'image' option (see above).</p> </li> <li>clip =&gt; SDL::Rect <p>Uses the provided SDL::Rect object as clipping rect for the source surface. This means the object will only blit that particular area from the surface.</p> </li> <li>rect =&gt; SDL::Rect <p>Uses the provided SDL::Rect object as destination coordinates to whatever surface you call <b>draw()</b> on. You <b>cannot</b> use this option together with 'x' and 'y' (see below)</p> </li> <li>x =&gt; $x <p>Uses $x as the x-axis (left-to-right, 0 being leftmost) positioning of the Sprite into the destination you call <b>draw()</b> upon. This option <b>cannot</b> be used together with 'rect' (see above).</p> </li> <li>y =&gt; $y <p>Uses $y as the y-axis (top-to-bottom, 0 being topmost) positioning of the Sprite into the destination you call <b>draw()</b> upon. This option <b>cannot</b> be used together with 'rect' (see above).</p> </li> <li>draw_xy =&gt; $surface, $x, $y <p>A shortcut to draw at coordinates quickly. Calls x() , y() and <b>draw()</b></p> </li> <li>rotation =&gt; $degrees, [$smooth] <p>Uses $degrees as the angle to rotate the surface to, in degrees (0..360, remember? :). This option is only available if your compiled SDL library has support for GFX (see Alien::SDL for details).</p> <p>if $smooth is set the sprite is antialiased. This may mess with your alpha_key.</p> </li> <li>alpha_key =&gt; SDL::Color <p>MUST CALL SDL::Video::get_video_mode prior to this.</p> <p>Uses the provided SDL::Color object (or an array reference with red, green and blue values) as the color to be turned into transparent (see 'alpha' below).</p> </li> <li>alpha =&gt; $percentage or $integer <p>Uses $percentage (0 &lt;-&gt; 1 ) or $integer ( 0x01 - 0xff) as how much transparency to add to the surface. If you use this, it is mandatory that you also provide the alpha_key (see above).</p> </li>
</ul> <h3>load( $filename )</h3>
<p>Loads the given image file into the object's internal surface. A new surface is <b>always</b> created, so whatever you had on the previous surface will be lost. Croaks on errors such as no support built for the image or a file reading error (the error message is SDL::get_error and should give more details).</p>
<p>Returns the own Sprite object, to allow method chaining.</p> <h3><b>surface()</b></h3> <h3>surface( SDL::Surface )</h3>
<p>Returns the object's internal surface, or undef if there is none.</p>
<p>If you pass a SDL::Surface to it, it will overwrite the original surface with it, while returning the <b>old</b> (previous) surface. Note that, as such, it will return &quot;undef&quot; if you use it without having previously loaded either an image or a previous surface. It will Carp::confess if you pass anything that's not an SDL::Surface object (or SDL::Surface subclassed objects).</p> <h3><b>rect()</b></h3> <h3>rect( SDL::Rect )</h3>
<p>Returns the destination SDL::Rect object used when you call <b>draw()</b>.</p>
<p>If you haven't explicitly set it, it will be a SDL::Rect with the same dimensions as the object's internal surface. If no surface was set yet, it will be an empty SDL::Rect (dimensions 0,0,0,0).</p>
<p>If you pass it a SDL::Rect object, it will set <b>rect()</b> to that object before returning, but it will <b>overwrite</b> any width and height values, as those are read only and set to the size of the underlying surface.</p>
<p>If you want to clip the source surface, set <b>clip()</b> instead.</p> <h3><b>clip()</b></h3> <h3>clip( SDL::Rect )</h3>
<p>Returns the source SDL::Rect object used when you call <b>draw()</b>.</p>
<p>You can use this method to choose only a small subset of the object's internal surface to be used on calls to <b>draw()</b>.</p>
<p>If you haven't explicitly set it, it will be a SDL::Rect with the same dimensions as the object's internal surface. If no surface was set yet, it will be an empty SDL::Rect (dimensions 0,0,0,0).</p>
<p>If you pass it a SDL::Rect object, it will set <b>clip()</b> to that object before returning.</p> <h3>x()</h3> <h3>x( $int )</h3>
<p>Gets/sets the x-axis (left-to-right, 0 being leftmost) positioning of the Sprite into the destination you call <b>draw()</b> upon.</p>
<p>It is a shortcut to &quot;$sprite-&gt;rect-&gt;x&quot;.</p> <h3>y()</h3> <h3>y( $int )</h3>
<p>Gets/sets the y-axis (top-to-bottom, 0 being topmost) positioning of the Sprite into the destination you call <b>draw()</b> upon.</p>
<p>It is a shortcut to &quot;$sprite-&gt;rect-&gt;y&quot;.</p> <h3>w()</h3>
<p>Returns the Sprite surface's width. This method is read-only.</p>
<p>It is a shortcut to &quot;$sprite-&gt;surface-&gt;w&quot;.</p> <h3>h()</h3>
<p>Returns the Sprite surface's height. This method is read-only.</p>
<p>It is a shortcut to &quot;$sprite-&gt;surface-&gt;h&quot;.</p> <h3>draw( SDL::Surface )</h3>
<p>Draws the Sprite on the provided SDL::Surface object - usually the screen - using the blit_surface SDL function, using the source rect from <b>clip()</b> and the destination rect (position) from <b>rect()</b>.</p>
<p>Returns the own Sprite object, to allow method chaining.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>SEE ALSO</h2>
<p>SDL::Surface, SDL</p>
