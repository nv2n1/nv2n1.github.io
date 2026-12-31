---

title: "urxvt-background(1)"
name: "urxvt-background"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-background/"
description: "background – manage terminal background"
---

<p>background – manage terminal background</p> <h2>SYNOPSIS</h2>
<pre><code>   urxvt --background-expr 'background expression'
         --background-border
         --background-interval seconds</code></pre><h2>QUICK AND DIRTY CHEAT SHEET</h2>
<p>Load a random jpeg image and tile the background with it without scaling or anything else:</p>

<pre>   load &quot;/path/to/img.jpg&quot;
</pre>
<p>The same, but use mirroring/reflection instead of tiling:</p>

<pre>   mirror load &quot;/path/to/img.jpg&quot;
</pre>
<p>Load an image and scale it to exactly fill the terminal window:</p>

<pre>   scale keep { load &quot;/path/to/img.jpg&quot; }
</pre>
<p>Implement pseudo-transparency by using a suitably-aligned root pixmap as window background:</p>

<pre>   rootalign root
</pre>
<p>Likewise, but keep a blurred copy:</p>

<pre>   rootalign keep { blur 10, root }
</pre> <h2>DESCRIPTION</h2>
<p>This extension manages the terminal background by creating a picture that is behind the text, replacing the normal background colour.</p>
<p>It does so by evaluating a Perl expression that <i>calculates</i> the image on the fly, for example, by grabbing the root background or loading a file.</p>
<p>While the full power of Perl is available, the operators have been designed to be as simple as possible.</p>
<p>For example, to load an image and scale it to the window size, you would use:</p>

<pre>   urxvt --background-expr 'scale keep { load &quot;/path/to/mybg.png&quot; }'
</pre>
<p>Or specified as a X resource:</p>

<pre>   URxvt.background.expr: scale keep { load &quot;/path/to/mybg.png&quot; }
</pre> <h2>THEORY OF OPERATION</h2>
<p>At startup, just before the window is mapped for the first time, the expression is evaluated and must yield an image. The image is then extended as necessary to cover the whole terminal window, and is set as a background pixmap.</p>
<p>If the image contains an alpha channel, then it will be used as-is in visuals that support alpha channels (for example, for a compositing manager). In other visuals, the terminal background colour will be used to replace any transparency.</p>
<p>When the expression relies, directly or indirectly, on the window size, position, the root pixmap, or a timer, then it will be remembered. If not, then it will be removed.</p>
<p>If any of the parameters that the expression relies on changes (when the window is moved or resized, its position or size changes; when the root pixmap is replaced by another one the root background changes; or when the timer elapses), then the expression will be evaluated again.</p>
<p>For example, an expression such as &quot;scale keep { load &quot;$HOME/mybg.png&quot; }&quot; scales the image to the window size, so it relies on the window size and will be reevaluated each time it is changed, but not when it moves for example. That ensures that the picture always fills the terminal, even after its size changes.</p> <h3>EXPRESSIONS</h3>
<p>Expressions are normal Perl expressions, in fact, they are Perl blocks - which means you could use multiple lines and statements:</p>

<pre>   scale keep {
      again 3600;
      if (localtime now)[6]) {
         return load &quot;$HOME/weekday.png&quot;;
      } else {
         return load &quot;$HOME/sunday.png&quot;;
      }
   }
</pre>
<p>This inner expression is evaluated once per hour (and whenever the terminal window is resized). It sets <i>sunday.png</i> as background on Sundays, and <i>weekday.png</i> on all other days.</p>
<p>Fortunately, we expect that most expressions will be much simpler, with little Perl knowledge needed.</p>
<p>Basically, you always start with a function that &quot;generates&quot; an image object, such as &quot;load&quot;, which loads an image from disk, or &quot;root&quot;, which returns the root window background image:</p>

<pre>   load &quot;$HOME/mypic.png&quot;
</pre>
<p>The path is usually specified as a quoted string (the exact rules can be found in the perlop manpage). The <i>$HOME</i><i></i> at the beginning of the string is expanded to the home directory.</p>
<p>Then you prepend one or more modifiers or filtering expressions, such as &quot;scale&quot;:</p>

<pre>   scale load &quot;$HOME/mypic.png&quot;
</pre>
<p>Just like a mathematical expression with functions, you should read these expressions from right to left, as the &quot;load&quot; is evaluated first, and its result becomes the argument to the &quot;scale&quot; function.</p>
<p>Many operators also allow some parameters preceding the input image that modify its behaviour. For example, &quot;scale&quot; without any additional arguments scales the image to size of the terminal window. If you specify an additional argument, it uses it as a scale factor (multiply by 100 to get a percentage):</p>

<pre>   scale 2, load &quot;$HOME/mypic.png&quot;
</pre>
<p>This enlarges the image by a factor of 2 (200%). As you can see, &quot;scale&quot; has now two arguments, the 2 and the &quot;load&quot; expression, while &quot;load&quot; only has one argument. Arguments are separated from each other by commas.</p>
<p>Scale also accepts two arguments, which are then separate factors for both horizontal and vertical dimensions. For example, this halves the image width and doubles the image height:</p>

<pre>   scale 0.5, 2, load &quot;$HOME/mypic.png&quot;
</pre>
<p>IF you try out these expressions, you might suffer from some sluggishness, because each time the terminal is resized, it loads the PNG image again and scales it. Scaling is usually fast (and unavoidable), but loading the image can be quite time consuming. This is where &quot;keep&quot; comes in handy:</p>

<pre>   scale 0.5, 2, keep { load &quot;$HOME/mypic.png&quot; }
</pre>
<p>The &quot;keep&quot; operator executes all the statements inside the braces only once, or when it thinks the outcome might change. In other cases it returns the last value computed by the brace block.</p>
<p>This means that the &quot;load&quot; is only executed once, which makes it much faster, but also means that more memory is being used, because the loaded image must be kept in memory at all times. In this expression, the trade-off is likely worth it.</p>
<p>But back to effects: Other effects than scaling are also readily available, for example, you can tile the image to fill the whole window, instead of resizing it:</p>

<pre>   tile keep { load &quot;$HOME/mypic.png&quot; }
</pre>
<p>In fact, images returned by &quot;load&quot; are in &quot;tile&quot; mode by default, so the &quot;tile&quot; operator is kind of superfluous.</p>
<p>Another common effect is to mirror the image, so that the same edges touch:</p>

<pre>   mirror keep { load &quot;$HOME/mypic.png&quot; }
</pre>
<p>Another common background expression is:</p>

<pre>   rootalign root
</pre>
<p>This one first takes a snapshot of the screen background image, and then moves it to the upper left corner of the screen (as opposed to the upper left corner of the terminal window)- the result is pseudo-transparency: the image seems to be static while the window is moved around.</p> <h3>COLOUR SPECIFICATIONS</h3>
<p>Whenever an operator expects a &quot;colour&quot;, then this can be specified in one of two ways: Either as string with an X11 colour specification, such as:</p>

<pre>   &quot;red&quot;               # named colour
   &quot;#f00&quot;              # simple rgb
   &quot;[50]red&quot;           # red with 50% alpha
   &quot;TekHVC:300/50/50&quot;  # anything goes
</pre>
<p>OR as an array reference with one, three or four components:</p>

<pre>   [0.5]               # 50% gray, 100% alpha
   [0.5, 0, 0]         # dark red, no green or blur, 100% alpha
   [0.5, 0, 0, 0.7]    # same with explicit 70% alpha
</pre> <h3>CACHING AND SENSITIVITY</h3>
<p>Since some operations (such as &quot;load&quot; and &quot;blur&quot;) can take a long time, caching results can be very important for a smooth operation. Caching can also be useful to reduce memory usage, though, for example, when an image is cached by &quot;load&quot;, it could be shared by multiple terminal windows running inside urxvtd.</p>
<p><i>&quot;keep { ... }&quot;</i><i> caching</i></p>
<p>The most important way to cache expensive operations is to use &quot;keep { ... }&quot;. The &quot;keep&quot; operator takes a block of multiple statements enclosed by &quot;{}&quot; and keeps the return value in memory.</p>
<p>An expression can be &quot;sensitive&quot; to various external events, such as scaling or moving the window, root background changes and timers. Simply using an expression (such as &quot;scale&quot; without parameters) that depends on certain changing values (called &quot;variables&quot;), or using those variables directly, will make an expression sensitive to these events - for example, using &quot;scale&quot; or &quot;TW&quot; will make the expression sensitive to the terminal size, and thus to resizing events.</p>
<p>When such an event happens, &quot;keep&quot; will automatically trigger a reevaluation of the whole expression with the new value of the expression.</p>
<p>&quot;keep&quot; is most useful for expensive operations, such as &quot;blur&quot;:</p>

<pre>   rootalign keep { blur 20, root }
</pre>
<p>This makes a blurred copy of the root background once, and on subsequent calls, just root-aligns it. Since &quot;blur&quot; is usually quite slow and &quot;rootalign&quot; is quite fast, this trades extra memory (for the cached blurred pixmap) with speed (blur only needs to be redone when root changes).</p>
<p><i>&quot;load&quot;</i><i> caching</i></p>
<p>The &quot;load&quot; operator itself does not keep images in memory, but as long as the image is still in memory, &quot;load&quot; will use the in-memory image instead of loading it freshly from disk.</p>
<p>That means that this expression:</p>

<pre>   keep { load &quot;$HOME/path...&quot; }
</pre>
<p>Not only caches the image in memory, other terminal instances that try to &quot;load&quot; it can reuse that in-memory copy.</p> <h2>REFERENCE</h2> <h3>COMMAND LINE SWITCHES</h3>
<dl> 
<dt>--background-expr perl-expression</dt> 
<dd>Specifies the Perl expression to evaluate.</dd> 
<dt>--background-border</dt> 
<dd>By default, the expression creates an image that fills the full window, overwriting borders and any other areas, such as the scrollbar. <p>Specifying this flag changes the behaviour, so that the image only replaces the background of the character area.</p> </dd> 
<dt>--background-interval seconds</dt> 
<dd>Since some operations in the underlying XRender extension can effectively freeze your X-server for prolonged time, this extension enforces a minimum time between updates, which is normally about 0.1 seconds. <p>If you want to do updates more often, you can decrease this safety interval with this switch.</p> </dd>
</dl> <h3>PROVIDERS/GENERATORS</h3>
<p>These functions provide an image, by loading it from disk, grabbing it from the root screen or by simply generating it. They are used as starting points to get an image you can play with.</p>
<dl> 
<dt>load $path</dt> 
<dd>Loads the image at the given $path. The image is set to plane tiling mode. <p>If the image is already in memory (e.g. because another terminal instance uses it), then the in-memory copy is returned instead.</p> </dd> 
<dt>load_uc $path</dt> 
<dd>Load uncached - same as load, but does not cache the image, which means it is <i>always</i> loaded from the filesystem again, even if another copy of it is in memory at the time.</dd> 
<dt>root</dt> 
<dd>Returns the root window pixmap, that is, hopefully, the background image of your screen. <p>This function makes your expression root sensitive, that means it will be reevaluated when the bg image changes.</p> </dd> 
<dt>solid $colour</dt> 
 
<dt>solid $width, $height, $colour</dt> 
<dd>Creates a new image and completely fills it with the given colour. The image is set to tiling mode. <p>If $width and $height are omitted, it creates a 1x1 image, which is useful for solid backgrounds or for use in filtering effects.</p> </dd> 
<dt>clone $img</dt> 
<dd>Returns an exact copy of the image. This is useful if you want to have multiple copies of the same image to apply different effects to.</dd> 
<dt>merge $img ...</dt> 
<dd>Takes any number of images and merges them together, creating a single image containing them all. The tiling mode of the first image is used as the tiling mode of the resulting image. <p>This function is called automatically when an expression returns multiple images.</p> </dd>
</dl> <h3>TILING MODES</h3>
<p>The following operators modify the tiling mode of an image, that is, the way that pixels outside the image area are painted when the image is used.</p>
<dl> 
<dt>tile $img</dt> 
<dd>Tiles the whole plane with the image and returns this new image - or in other words, it returns a copy of the image in plane tiling mode. <p>Example: load an image and tile it over the background, without resizing. The &quot;tile&quot; call is superfluous because &quot;load&quot; already defaults to tiling mode.</p>  <pre>   tile load &quot;mybg.png&quot;
    </pre> </dd> 
<dt>mirror $img</dt> 
<dd>Similar to tile, but reflects the image each time it uses a new copy, so that top edges always touch top edges, right edges always touch right edges and so on (with normal tiling, left edges always touch right edges and top always touch bottom edges). <p>Example: load an image and mirror it over the background, avoiding sharp edges at the image borders at the expense of mirroring the image itself</p>  <pre>   mirror load &quot;mybg.png&quot;
    </pre> </dd> 
<dt>pad $img</dt> 
<dd>Takes an image and modifies it so that all pixels outside the image area become transparent. This mode is most useful when you want to place an image over another image or the background colour while leaving all background pixels outside the image unchanged. <p>Example: load an image and display it in the upper left corner. The rest of the space is left &quot;empty&quot; (transparent or whatever your compositor does in alpha mode, else background colour).</p>  <pre>   pad load &quot;mybg.png&quot;
    </pre> </dd> 
<dt>extend $img</dt> 
<dd>Extends the image over the whole plane, using the closest pixel in the area outside the image. This mode is mostly useful when you use more complex filtering operations and want the pixels outside the image to have the same values as the pixels near the edge. <p>Example: just for curiosity, how does this pixel extension stuff work?</p>  <pre>   extend move 50, 50, load &quot;mybg.png&quot;
    </pre> </dd>
</dl> <h3>VARIABLE VALUES</h3>
<p>The following functions provide variable data such as the terminal window dimensions. They are not (Perl-) variables, they just return stuff that varies. Most of them make your expression sensitive to some events, for example using &quot;TW&quot; (terminal width) means your expression is evaluated again when the terminal is resized.</p>
<dl> 
<dt>TX</dt> 
 
<dt>TY</dt> 
<dd>Return the X and Y coordinates of the terminal window (the terminal window is the full window by default, and the character area only when in border-respect mode). <p>Using these functions makes your expression sensitive to window moves.</p> <p>These functions are mainly useful to align images to the root window.</p> <p>Example: load an image and align it so it looks as if anchored to the background (that's exactly what &quot;rootalign&quot; does btw.):</p>  <pre>   move -TX, -TY, keep { load &quot;mybg.png&quot; }
    </pre> </dd> 
<dt>TW</dt> 
 
<dt>TH</dt> 
<dd>Return the width (&quot;TW&quot;) and height (&quot;TH&quot;) of the terminal window (the terminal window is the full window by default, and the character area only when in border-respect mode). <p>Using these functions makes your expression sensitive to window resizes.</p> <p>These functions are mainly useful to scale images, or to clip images to the window size to conserve memory.</p> <p>Example: take the screen background, clip it to the window size, blur it a bit, align it to the window position and use it as background.</p>  <pre>   clip move -TX, -TY, keep { blur 5, root }
    </pre> </dd> 
<dt>FOCUS</dt> 
<dd>Returns a boolean indicating whether the terminal window has keyboard focus, in which case it returns true. <p>Using this function makes your expression sensitive to focus changes.</p> <p>A common use case is to fade the background image when the terminal loses focus, often together with the &quot;-fade&quot; command line option. In fact, there is a special function for just that use case: &quot;focus_fade&quot;.</p> <p>Example: use two entirely different background images, depending on whether the window has focus.</p>  <pre>   FOCUS ? keep { load &quot;has_focus.jpg&quot; } : keep { load &quot;no_focus.jpg&quot; }
    </pre> </dd> 
<dt>now</dt> 
<dd>Returns the current time as (fractional) seconds since the epoch. <p>Using this expression does <i>not</i> make your expression sensitive to time, but the next two functions do.</p> </dd> 
<dt>again $seconds</dt> 
<dd>When this function is used the expression will be reevaluated again in $seconds seconds. <p>Example: load some image and rotate it according to the time of day (as if it were the hour pointer of a clock). Update this image every minute.</p>  <pre>   again 60;
   rotate 50, 50, (now % 86400) * -72 / 8640, scale keep { load &quot;myclock.png&quot; }
    </pre> </dd> 
<dt>counter $seconds</dt> 
<dd>Like &quot;again&quot;, but also returns an increasing counter value, starting at 0, which might be useful for some simple animation effects.</dd>
</dl> <h3>SHAPE CHANGING OPERATORS</h3>
<p>The following operators modify the shape, size or position of the image.</p>
<dl> 
<dt>clip $img</dt> 
 
<dt>clip $width, $height, $img</dt> 
 
<dt>clip $x, $y, $width, $height, $img</dt> 
<dd>Clips an image to the given rectangle. If the rectangle is outside the image area (e.g. when $x or $y are negative) or the rectangle is larger than the image, then the tiling mode defines how the extra pixels will be filled. <p>If $x and $y are missing, then 0 is assumed for both.</p> <p>If $width and $height are missing, then the window size will be assumed.</p> <p>Example: load an image, blur it, and clip it to the window size to save memory.</p>  <pre>   clip keep { blur 10, load &quot;mybg.png&quot; }
    </pre> </dd> 
<dt>scale $img</dt> 
 
<dt>scale $size_factor, $img</dt> 
 
<dt>scale $width_factor, $height_factor, $img</dt> 
<dd>Scales the image by the given factors in horizontal ($width) and vertical ($height) direction. <p>If only one factor is given, it is used for both directions.</p> <p>If no factors are given, scales the image to the window size without keeping aspect.</p> </dd> 
<dt>resize $width, $height, $img</dt> 
<dd>Resizes the image to exactly $width times $height pixels.</dd> 
<dt>fit $img</dt> 
 
<dt>fit $width, $height, $img</dt> 
<dd>Fits the image into the given $width and $height without changing aspect, or the terminal size. That means it will be shrunk or grown until the whole image fits into the given area, possibly leaving borders.</dd> 
<dt>cover $img</dt> 
 
<dt>cover $width, $height, $img</dt> 
<dd>Similar to &quot;fit&quot;, but shrinks or grows until all of the area is covered by the image, so instead of potentially leaving borders, it will cut off image data that doesn't fit.</dd> 
<dt>move $dx, $dy, $img</dt> 
<dd>Moves the image by $dx pixels in the horizontal, and $dy pixels in the vertical. <p>Example: move the image right by 20 pixels and down by 30.</p>  <pre>   move 20, 30, ...
    </pre> </dd> 
<dt>align $xalign, $yalign, $img</dt> 
<dd>Aligns the image according to a factor - 0 means the image is moved to the left or top edge (for $xalign or $yalign), 0.5 means it is exactly centered and 1 means it touches the right or bottom edge. <p>Example: remove any visible border around an image, center it vertically but move it to the right hand side.</p>  <pre>   align 1, 0.5, pad $img
    </pre> </dd> 
<dt>center $img</dt> 
 
<dt>center $width, $height, $img</dt> 
<dd>Centers the image, i.e. the center of the image is moved to the center of the terminal window (or the box specified by $width and $height if given). <p>Example: load an image and center it.</p>  <pre>  center keep { pad load &quot;mybg.png&quot; }
    </pre> </dd> 
<dt>rootalign $img</dt> 
<dd>Moves the image so that it appears glued to the screen as opposed to the window. This gives the illusion of a larger area behind the window. It is exactly equivalent to &quot;move -TX, -TY&quot;, that is, it moves the image to the top left of the screen. <p>Example: load a background image, put it in mirror mode and root align it.</p>  <pre>   rootalign keep { mirror load &quot;mybg.png&quot; }
    </pre> <p>Example: take the screen background and align it, giving the illusion of transparency as long as the window isn't in front of other windows.</p>  <pre>   rootalign root
    </pre> </dd> 
<dt>rotate $center_x, $center_y, $degrees, $img</dt> 
<dd>Rotates the image clockwise by $degrees degrees, around the point at $center_x and $center_y (specified as factor of image width/height). <p>Example: rotate the image by 90 degrees around its center.</p>  <pre>   rotate 0.5, 0.5, 90, keep { load &quot;$HOME/mybg.png&quot; }
    </pre> </dd>
</dl> <h3>COLOUR MODIFICATIONS</h3>
<p>The following operators change the pixels of the image.</p>
<dl> 
<dt>tint $color, $img</dt> 
<dd>Tints the image in the given colour. <p>Example: tint the image red.</p>  <pre>   tint &quot;red&quot;, load &quot;rgb.png&quot;
    </pre> <p>Example: the same, but specify the colour by component.</p>  <pre>   tint [1, 0, 0], load &quot;rgb.png&quot;
    </pre> </dd> 
<dt>shade $factor, $img</dt> 
<dd>Shade the image by the given factor.</dd> 
<dt>contrast $factor, $img</dt> 
 
<dt>contrast $r, $g, $b, $img</dt> 
 
<dt>contrast $r, $g, $b, $a, $img</dt> 
<dd>Adjusts the <i>contrast</i> of an image. <p>The first form applies a single $factor to red, green and blue, the second form applies separate factors to each colour channel, and the last form includes the alpha channel.</p> <p>Values from 0 to 1 lower the contrast, values higher than 1 increase the contrast.</p> <p>Due to limitations in the underlying XRender extension, lowering contrast also reduces brightness, while increasing contrast currently also increases brightness.</p> </dd> 
<dt>brightness $bias, $img</dt> 
 
<dt>brightness $r, $g, $b, $img</dt> 
 
<dt>brightness $r, $g, $b, $a, $img</dt> 
<dd>Adjusts the brightness of an image. <p>The first form applies a single $bias to red, green and blue, the second form applies separate biases to each colour channel, and the last form includes the alpha channel.</p> <p>Values less than 0 reduce brightness, while values larger than 0 increase it. Useful range is from -1 to 1 - the former results in a black, the latter in a white picture.</p> <p>Due to idiosyncrasies in the underlying XRender extension, biases less than zero can be <i>very</i> slow.</p> <p>You can also try the experimental(!) &quot;muladd&quot; operator.</p> </dd> 
<dt>muladd $mul, $add, $img # EXPERIMENTAL</dt> 
<dd>First multiplies the pixels by $mul, then adds $add. This can be used to implement brightness and contrast at the same time, with a wider value range than contrast and brightness operators. <p>Due to numerous bugs in XRender implementations, it can also introduce a number of visual artifacts.</p> <p>Example: increase contrast by a factor of $c without changing image brightness too much.</p>  <pre>   muladd $c, (1 - $c) * 0.5, $img
    </pre> </dd> 
<dt>blur $radius, $img</dt> 
 
<dt>blur $radius_horz, $radius_vert, $img</dt> 
<dd>Gaussian-blurs the image with (roughly) $radius pixel radius. The radii can also be specified separately. <p>Blurring is often <i>very</i> slow, at least compared or other operators. Larger blur radii are slower than smaller ones, too, so if you don't want to freeze your screen for long times, start experimenting with low values for radius (&lt;5).</p> </dd> 
<dt>focus_fade $img</dt> 
 
<dt>focus_fade $factor, $img</dt> 
 
<dt>focus_fade $factor, $color, $img</dt> 
<dd>Fades the image by the given factor (and colour) when focus is lost (the same as the &quot;-fade&quot;/&quot;-fadecolor&quot; command line options, which also supply the default values for &quot;factor&quot; and $color. Unlike with &quot;-fade&quot;, the $factor is a real value, not a percentage value (that is, 0..1, not 0..100). <p>Example: do the right thing when focus fading is requested.</p>  <pre>   focus_fade load &quot;mybg.jpg&quot;;
    </pre> </dd>
</dl> <h3>OTHER STUFF</h3>
<p>Anything that didn't fit any of the other categories, even after applying force and closing our eyes.</p>
<dl> 
<dt>keep { ... }</dt> 
<dd>This operator takes a code block as argument, that is, one or more statements enclosed by braces. <p>The trick is that this code block is only evaluated when the outcome changes - on other calls the &quot;keep&quot; simply returns the image it computed previously (yes, it should only be used with images). Or in other words, &quot;keep&quot; <i>caches</i> the result of the code block so it doesn't need to be computed again.</p> <p>This can be extremely useful to avoid redoing slow operations - for example, if your background expression takes the root background, blurs it and then root-aligns it it would have to blur the root background on every window move or resize.</p> <p>Another example is &quot;load&quot;, which can be quite slow.</p> <p>In fact, urxvt itself encloses the whole expression in some kind of &quot;keep&quot; block so it only is reevaluated as required.</p> <p>Putting the blur into a &quot;keep&quot; block will make sure the blur is only done once, while the &quot;rootalign&quot; is still done each time the window moves.</p>  <pre>   rootalign keep { blur 10, root }
    </pre> <p>This leaves the question of how to force reevaluation of the block, in case the root background changes: If expression inside the block is sensitive to some event (root background changes, window geometry changes), then it will be reevaluated automatically as needed.</p> </dd>
</dl> <h2>OLD BACKGROUND IMAGE SETTINGS</h2>
<p>This extension also provides support for the old options/resources and OSC sequences for setting a background image. These settings are <b>deprecated</b> and will be removed in future versions.</p> <h3>OPTIONS AND RESOURCES</h3>
<dl> 
<dt><b>-pixmap</b> <i>file[;oplist]</i></dt> 
 
<dt><b>backgroundPixmap:</b> <i>file[;oplist]</i></dt> 
<dd>Use the specified image file as the window's background and also optionally specify a colon separated list of operations to modify it. Note that you may need to quote the &quot;;&quot; character when using the command line option, as &quot;;&quot; is usually a metacharacter in shells. Supported operations are:</dd>
</dl> <dl> 
<dt><b>WxH+X+Y</b></dt> 
<dd>sets scale and position. <b>&quot;W&quot; / &quot;H&quot;</b> specify the horizontal/vertical scale (percent), and <b>&quot;X&quot; / &quot;Y&quot;</b> locate the image centre (percent). A scale of 0 disables scaling.</dd> 
<dt><b>op=tile</b></dt> 
<dd>enables tiling</dd> 
<dt><b>op=keep-aspect</b></dt> 
<dd>maintain the image aspect ratio when scaling</dd> 
<dt><b>op=root-align</b></dt> 
<dd>use the position of the terminal window relative to the root window as the image offset, simulating a root window background</dd>
</dl> <p>The default scale and position setting is &quot;100x100+50+50&quot;. Alternatively, a predefined set of templates can be used to achieve the most common setups:</p>
<dl> 
<dt><b>style=tiled</b></dt> 
<dd>the image is tiled with no scaling. Equivalent to 0x0+0+0:op=tile</dd> 
<dt><b>style=aspect-stretched</b></dt> 
<dd>the image is scaled to fill the whole window maintaining the aspect ratio and centered. Equivalent to 100x100+50+50:op=keep-aspect</dd> 
<dt><b>style=stretched</b></dt> 
<dd>the image is scaled to fill the whole window. Equivalent to 100x100</dd> 
<dt><b>style=centered</b></dt> 
<dd>the image is centered with no scaling. Equivalent to 0x0+50+50</dd> 
<dt><b>style=root-tiled</b></dt> 
<dd>the image is tiled with no scaling and using 'root' positioning. Equivalent to 0x0:op=tile:op=root-align</dd>
</dl> <p>If multiple templates are specified the last one wins. Note that a template overrides all the scale, position and operations settings.</p>
<p>If used in conjunction with pseudo-transparency, the specified image will be blended over the transparent background using alpha-blending.</p> <dl> 
<dt><b>-tr</b>|<b>+tr</b></dt> 
 
<dt><b>transparent:</b> <i>boolean</i></dt> 
<dd>Turn on/off pseudo-transparency by using the root pixmap as background.</dd> 
<dt><b>-tint</b> <i>colour</i></dt> 
 
<dt><b>tintColor:</b> <i>colour</i></dt> 
<dd>Tint the transparent background with the given colour. Note that a black tint yields a completely black image while a white tint yields the image unchanged.</dd> 
<dt><b>-sh</b> <i>number</i></dt> 
 
<dt><b>shading:</b> <i>number</i></dt> 
<dd>Darken (0 .. 99) or lighten (101 .. 200) the transparent background. A value of 100 means no shading.</dd> 
<dt><b>-blr</b> <i>HxV</i></dt> 
 
<dt><b>blurRadius:</b> <i>HxV</i></dt> 
<dd>Apply gaussian blur with the specified radius to the transparent background. If a single number is specified, the vertical and horizontal radii are considered to be the same. Setting one of the radii to 1 and the other to a large number creates interesting effects on some backgrounds. The maximum radius value is 128. An horizontal or vertical radius of 0 disables blurring.</dd>
</dl> <h3>OSC sequences</h3>
<p>This extension will react to the following OSC sequences. Note that this extension will not be autoloaded when these are used currently, so to make urxvt recognize them, you have to enable the &quot;background&quot; extension. One way to achieve that is to use the &quot;--background-expr ''&quot; command line argument or by specifying an empty &quot;URxvt.background.expr:&quot;&gt; resource.</p>
<dl> 
<dt><b>&quot;ESC ] 705 ; Pt ST&quot;</b><b></b> Change transparent background tint colour to <b></b><b>&quot;Pt&quot;</b><b></b>.</dt> 
 
<dt><b>&quot;ESC ] 20 ; Pt ST&quot;</b><b></b> Change/Query background image parameters: the value of <b></b><b>&quot;Pt&quot;</b><b></b> can be one of the following commands:</dt> 

</dl> <dl> 
<dt><b>&quot;?&quot;</b><b></b></dt> 
<dd>display scale and position in the title</dd> 
<dt><b>&quot;;WxH+X+Y&quot;</b><b></b></dt> 
<dd>change scale and/or position</dd> 
<dt><b>&quot;FILE;WxH+X+Y&quot;</b><b></b></dt> 
<dd>change background image</dd>
</dl>
