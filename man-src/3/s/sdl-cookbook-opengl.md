---
title: "SDL::Cookbook::OpenGL(3)"
name: "sdl-cookbook-opengl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-cookbook-opengl/"
description: "SDL::Cookbook::OpenGL – Using SDL with OpenGL"
---

<p>SDL::Cookbook::OpenGL – Using SDL with OpenGL</p> <h2>CATEGORY</h2>
<p>Cookbook</p> <h2>DESCRIPTION</h2>
<p>As of release 2.5 SDL no longer maintains it's own bindings of OpenGL. Support for OpenGL has been moved over to a more mature implementation.</p>
<p>This implementation is the POGL project. OpenGL is faster and more complete; and works with SDL seamlessly.</p> <h3>EXAMPLE</h3>
<p>Expanded from Floyd-ATC's OpenGL example.</p>

<pre>        use strict;
        use warnings;
        use SDL;
        use SDLx::App;
        use SDL::Mouse;
        use SDL::Video;
        use SDL::Events;
        use SDL::Event;
        use OpenGL qw(:all);
</pre>
<p>You can use OpenGL as needed here.</p>

<pre>        my ($SDLAPP, $WIDTH, $HEIGHT, $SDLEVENT);
        $| = 1;
        $WIDTH = 1024;
        $HEIGHT = 768;
        $SDLAPP = SDLx::App-&gt;new(title =&gt; &quot;OpenGL App&quot;, width =&gt; $WIDTH, height =&gt; $HEIGHT, gl =&gt; 1);
        $SDLEVENT = SDL::Event-&gt;new;
</pre>
<p>SDLx::App can start an OpenGL application with the parameter gl =&gt; 1.</p>

<pre>        glEnable(GL_DEPTH_TEST);
        glMatrixMode(GL_PROJECTION);
        glLoadIdentity;
        gluPerspective(60, $WIDTH / $HEIGHT, 1, 1000);
        glTranslatef(0, 0, -20);
</pre>
<p>Above we enable GL and set the correct perspective</p>

<pre>        while (1) {
          &amp;handlepolls;
          glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT);
          glRotatef(.1, 1, 1, 1);
          &amp;drawscene;
          $SDLAPP-&gt;sync;
        }
</pre>
<p>For SDLx::App sync handles the GL buffer clean.</p>

<pre>        sub drawscene {
          my ($color, $x, $y, $z);
          for (-2 .. 2) {
            glPushMatrix;
            glTranslatef($_ * 3, 0, 0);
            glColor3d(1, 0, 0);
            &amp;draw_cube;
            glPopMatrix;
          }
          return &quot;&quot;;
        }
        sub draw_cube {
          my (@indices, @vertices, $face, $vertex, $index, $coords);
          @indices = qw(4 5 6 7   1 2 6 5   0 1 5 4
                        0 3 2 1   0 4 7 3   2 3 7 6);
          @vertices = ([-1, -1, -1], [ 1, -1, -1],
                       [ 1,  1, -1], [-1,  1, -1],
                       [-1, -1,  1], [ 1, -1,  1],
                       [ 1,  1,  1], [-1,  1,  1]);
          glBegin(GL_QUADS);
          foreach my $face (0..5) {
            foreach my $vertex (0..3) {
              $index  = $indices[4 * $face + $vertex];
              $coords = $vertices[$index];
              
              glVertex3d(@$coords);
            }
          }
          glEnd;
          return &quot;&quot;;
        }
</pre>
<p>Below we can use SDL::Events as normal:</p>

<pre>        sub handlepolls {
          my ($type, $key);
          SDL::Events::pump_events();
          while (SDL::Events::poll_event($SDLEVENT)) {
            $type = $SDLEVENT-&gt;type();
            $key = ($type == 2 or $type == 3) ? $SDLEVENT-&gt;key_sym : &quot;&quot;;
            if ($type == 4) { printf(&quot;You moved the mouse! x=%s y=%s xrel=%s yrel=%s\n&quot;, $SDLEVENT-&gt;motion_x, $SDLEVENT-&gt;motion_y, $SDLEVENT-&gt;motion_xrel, $SDLEVENT-&gt;motion_yrel) }
            elsif ($type == 2) { print &quot;You are pressing $key\n&quot; }
            elsif ($type == 3) { print &quot;You released $key\n&quot; }
            elsif ($type == 12) { exit }
            else { print &quot;TYPE $type UNKNOWN!\n&quot; }
            if ($type == 2) {
              if ($key eq &quot;q&quot; or $key eq &quot;escape&quot;) { exit }
            }
          }
          return &quot;&quot;;
        }
</pre> <h2>SEE ALSO</h2>
<p>perl SDLx::App OpenGL</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
