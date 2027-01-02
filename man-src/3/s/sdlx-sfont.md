---
title: "SDLx::SFont(3)"
name: "sdlx-sfont"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-sfont/"
description: "SDLx::SFont – Extension making fonts out of images and printing them"
---

<p>SDLx::SFont – Extension making fonts out of images and printing them</p> <h2>CATEGORY</h2>
<p>Extension</p> <h2>SYNOPSIS</h2>
<pre><code>  use SDLx::SFont;
  use SDLx::App;
   #Make a surface
   #Select a font
   my $d = SDLx::App-&gt;new( title =&gt; 'app', width =&gt; 200, height =&gt; 200, depth =&gt; 32 );
   my $font = SDLx::SFont-&gt;new('t/font.png');
  
   #print using $font
   
   SDLx::SFont::print_text( $d, 10, 10, 'Huh' );
   my $font2 = SDLx::SFont-&gt;new('t/font2.png');
   #print using font2
   SDLx::SFont::print_text( $d, 10, 10, 'Huh' );
   $font-&gt;use();
   #print using $font
   
   SDLx::SFont::print_text( $d, 10, 10, 'Huh' );
   #that is it folks ..</code></pre><h2>DESCRIPTION</h2>
<p>a simpler print function for old SDL::SFont dependency on Frozen-Bubble and Pangzero.</p> <h2>USAGE</h2>
<p>see synopsis</p> <h2>BUGS</h2>
<p>You tell me! at sdlperl.ath.cx</p> <h2>SUPPORT</h2>
<p>#sdl irc.perl.org</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>SDL</b>(2).</p>
