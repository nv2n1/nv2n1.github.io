---
title: "SDL::Tutorial(3)"
name: "sdl-tutorial"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-tutorial/"
description: "SDL::Tutorial – introduction to Perl SDL"
---

<p>SDL::Tutorial – introduction to Perl SDL</p> <h3>CATEGORY</h3>
<p>Tutorials</p> <h2>SYNOPSIS</h2>
<pre><code>        # to read this tutorial
        $ perldoc SDL::Tutorial
        # to run this tutorial 
        $ perl -MSDL::Tutorial -e 1</code></pre><h2>SDL Manual</h2>
<p>&quot;SDL::Tutorial&quot; are incomplete and old. A new book has been started to provide a complete tutorial for SDL. See &lt;http://bit.ly/hvxc9V&gt;.</p> <h2>SDL BASICS</h2>
<p>SDL, the Simple DirectMedia Layer, is a cross-platform multimedia library. These are the Perl 5 bindings. You can find out more about SDL at &lt;http://www.libsdl.org/&gt;. You can find out more about SDL perl at &lt;http://sdl.perl.org&gt;.</p>
<p>Creating an SDL application with Perl is easy. You have to know a few basics, though. Here's how to get up and running as quickly as possible.</p> <h3>Surfaces</h3>
<p>All graphics in SDL live on a surface. You'll need at least one. That's what SDLx::App provides.</p>
<p>Of course, before you can get a surface, you need to initialize your video mode. SDL gives you several options, including whether to run in a window or take over the full screen, the size of the window, the bit depth of your colors, and whether to use hardware acceleration. For now, we'll build something really simple.</p> <h3>Initialization</h3>
<p>SDLx::App makes it easy to initialize video and create a surface. Here's how to ask for a windowed surface with 640x480x16 resolution:</p>

<pre>        use SDLx::App;
        my $app = SDLx::App-&gt;new(
                width  =&gt; 640,
                height =&gt; 480,
                depth  =&gt; 16,
        );
</pre>
<p>You can get more creative, especially if you use the &quot;title&quot; and &quot;icon&quot; attributes in a windowed application. Here's how to set the window title of the application to &quot;My SDL Program&quot;:</p>

<pre>        use SDLx::App;
        my $app = SDLx::App-&gt;new(
                height =&gt; 640,
                width  =&gt; 480,
                depth  =&gt; 16,
                title  =&gt; 'My SDL Program',
        );
</pre>
<p>Setting an icon is a little more involved -- you have to load an image onto a surface. That's a bit more complicated, but see the &quot;name&quot; parameter to &quot;SDL::Surface-&quot;<b>new()</b>&gt; if you want to skip ahead.</p> <h3>Working With The App</h3>
<p>Since $app from the code above is just an SDL surface with some extra sugar, it behaves much like SDL::Surface. In particular, the all-important &quot;blit&quot; and &quot;update&quot; methods work. You'll need to create SDL::Rect objects representing sources of graphics to draw onto the $app's surface, &quot;blit&quot; them there, then &quot;update&quot; the $app.</p>
<p><b>Note:</b> &quot;blitting&quot; is copying a chunk of memory from one place to another.</p>
<p>That, however, is another tutorial.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>SDL::Tutorial::Animation</dt> 
<dd>basic rectangle drawing and animation</dd> 
<dt>SDL::Tutorial::LunarLander</dt> 
<dd>basic image loading and animation</dd>
</dl> <h2>AUTHORS</h2>
<p>chromatic, &lt;chromatic@wgz.org&gt;.</p>
<p>Written for and maintained by the Perl SDL project, &lt;http://sdl.perl.org/&gt;. See &quot;AUTHORS&quot; in SDL for details.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 - 2004, chromatic. 2009 - 2010, kthakore. All rights reserved. This module is distributed under the same terms as Perl itself, in the hope that it is useful but certainly under no guarantee.</p>
