---
title: "SDL::Tutorial::Animation(3)"
name: "sdl-tutorial-animation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-tutorial-animation/"
description: "SDL::Tutorial::Animation – Creating animations with SDL"
---

<p>SDL::Tutorial::Animation – Creating animations with SDL</p> <h3>CATEGORY</h3>
<p>Tutorials</p> <h2>SYNOPSIS</h2>
<pre><code>        # to read this tutorial
        $ perldoc SDL::Tutorial::Animation
        # to create a demo animation program based on this tutorial
        $ perl -MSDL::Tutorial::Animation=sdl_anim.pl -e 1</code></pre><h2>ANIMATING A RECTANGLE</h2>
<p>Now that you can display a rectangle on the screen, the next step is to animate that rectangle. As with movies, there's no actual motion. Computer animations are just very very fast slideshows. The hard work is creating nearly identical images in every slide (or frame, in graphics terms).</p>
<p>Okay, it's not that difficult.</p>
<p>There is one small difficulty to address, however. Once you blit one surface onto another, the destination is changed permanently. There's no concept of layers here unless you write it yourself. If you fail to take this into account (and just about everyone does at first), you'll end up with blurry graphics moving around on the screen.</p>
<p>There are two approaches to solve this problem, redrawing the screen on every frame and saving and restoring the background for every object drawn.</p> <h3>Redrawing the Screen</h3>
<p>Since you have to draw the screen in the right order once to start with it's pretty easy to make this into a loop and redraw things in the right order for every frame. Given a SDLx::App object $app, a SDL::Rect $rect, and a SDL::Color $color, you only have to create a new SDL::Rect $bg, representing the whole of the background surface and a new mapped color $bg_color, representing the background color. The colors need to be mapped to the format of the current display. This is done by SDL::Video::map_RGB.</p>
<p> </p>
<p>my $color = SDL::Video::map_RGB ( 	 $app-&gt;format, 	 $rect_r, $rect_g, 	 $rect_b, );</p>
<p>my $bg_color = SDL::Video::map_RGB ( 	 $app-&gt;format, <br/> $bg_r, 	 $bg_g, 	 $bg_b, );</p>
<p> </p>
<p>You can write a draw_frame() function as follows:</p>
<p> </p>

<pre>        sub draw_frame
        {
                my ($app, %args) = @_;
                SDL::Video::fill_rect($app,  $args{bg},   $args{bg_color}   );
                SDL::Video::fill_rect($app, $args{rect}, $args{rect_color} );
                SDL::Video::update_rects($app, $args{bg} );
        }
</pre>
<p> </p>
<p>Since you can change the &quot;x&quot; and &quot;y&quot; coordinates of a rect with the x() and y() methods, you can move a rectangle across the screen with a loop like this:</p>
<p> </p>

<pre>        for my $x (0 .. 640)
        {
                $rect-&gt;x( $x );
                draw_frame( $app,
                        bg   =&gt; $bg,   bg_color   =&gt; $bg_color,
                        rect =&gt; $rect, rect_color =&gt; $color,
                );
        }
</pre>
<p> </p>
<p>If $rect's starting y position is 190 and its height and width are 100, the rectangle (er, square) will move across the middle of the screen.</p>
<p>Provided you can keep track of the proper order in which to redraw rectangles and provided you don't need the optimal speed necessary (since blitting every object takes more work than just blitting the portions you need), this works quite well.</p> <h3>Undrawing the Updated Rectangle</h3>
<p>If you need more speed or want to make a different complexity tradeoff, you can take a snapshot of the destination rectangle <i>before</i> you blit onto it. That way, when you need to redraw, you can blit the old snapshot back before blitting to the new position.</p>
<p><b>Note:</b> I have no idea how this will work in the face of alpha blending, which, admittedly, I haven't even mentioned yet. If you don't know what this means, forget it. If you do know what this means and know why I'm waving my hands here, feel free to explain what should and what does happen and why. :)</p>
<p>With this technique, the frame-drawing subroutine has to be a little more complicated. Instead of the background rect, it needs a rect for the previous position. It also needs to do two updates (or must perform some scary math to figure out the rectangle of the correct size to update(). No thanks!).</p>
<p> </p>

<pre>        sub undraw_redraw_rect
        {
                my ($app, %args) = @_;
                SDL::Video::fill_rect($app, $args{old_rect}, $args{bg_color}   );
                SDL::Video::fill_rect($app,  $args{rect},     $args{rect_color} );
                SDL::Video::update_rects($app, $args{old_rect} );
                SDL::Video::update_rects($app, $args{rect} );
        }
</pre>
<p> </p>
<p>We'll need to create a new SDL::Rect, $old_rect, that is a duplicate of $rect, at the same position at first. You should already know how to do this.</p>
<p>As before, the loop to call undraw_redraw_rect() would look something like:</p>
<p> </p>

<pre>        for my $x (0 .. 640)
        {
                $rect-&gt;x( $x );
                undraw_redraw_rect( $app,
                        rect       =&gt; $rect,  old_rect =&gt; $old_rect,
                        rect_color =&gt; $color, bg_color =&gt; $bgcolor,
                );
                $old_rect-&gt;x( $x );
        }
</pre>
<p> </p>
<p>If you run this code, you'll probably notice that it's tremendously faster than the previous version. It may be too fast, where the alternate technique was just fast enough. There are a couple of good ways to set a fixed animation speed regardless of the speed of the processor and graphics hardware (provided they're good enough, which is increasingly often the case), and we'll get to them soon.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>SDL::Tutorial::Drawing</dt> 
<dd>basic drawing with SDL Perl</dd> 
<dt>SDL::Tutorial::Images</dt> 
<dd>animating images</dd>
</dl> <h2>AUTHOR</h2>
<p>chromatic, &lt;chromatic@wgz.org&gt;</p>
<p>Written for and maintained by the Perl SDL project, &lt;http://sdl.perl.org/&gt;. See &quot;AUTHORS&quot; in SDL.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 - 2004, chromatic. All rights reserved. This module is distributed under the same terms as Perl itself, in the hope that it is useful but certainly under no guarantee.</p>
