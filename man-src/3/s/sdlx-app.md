---
title: "SDLx::App(3)"
name: "sdlx-app"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-app/"
description: "SDLx::App – a SDL perl extension"
---

<p>SDLx::App – a SDL perl extension</p> <h2>CATEGORY</h2>
<p>Extension</p> <h2>SYNOPSIS</h2>
<pre><code>    use SDL;
    use SDLx::App; 
    use SDL::Event;
    use SDL::Events; 
    
    my $app = SDLx::App-&gt;new( 
        title  =&gt; 'Application Title',
        width  =&gt; 640,
        height =&gt; 480,
        depth  =&gt; 32
    );</code></pre><p>This is the manual way of doing things</p><pre><code>    my $event = SDL::Event-&gt;new; # create a new event 
    
    SDL::Events::pump_events();
       
    while ( SDL::Events::poll_event($event) ) { 
        my $type = $event-&gt;type(); # get event type 
        print $type; 
        exit if $type == SDL_QUIT; 
    }</code></pre><p>An alternative to the manual Event processing is through the SDLx::Controller module. SDLx::App is a Controller so see the CALLBACKS section below.</p><h2>DESCRIPTION</h2>
<p>SDLx::App controls the root window of the of your SDL based application. It extends the SDL::Surface class, and provides an interface to the window manager oriented functions.</p> <h2>METHODS</h2> <h3>new</h3>
<p>&quot;SDLx::App::new&quot; initializes the SDL, creates a new screen, and initializes some of the window manager properties. &quot;SDLx::App::new&quot; takes a series of named parameters:</p>
<ul> <li>title the window title. Defaults to the file name. Shorter alias: 't'</li> <li>icon_title the icon title. Defaults to file name. Shortcut: 'it'</li> <li>icon the icon itself. Defaults to none. Shortcut: 'i'</li> <li>width Window width, in pixels. Defaults to 800. Shortcut: 'w'</li> <li>height Window height, in pixels. Defaults to 600. Shortcut: 'h'</li> <li>depth Screen depth. Defaults to 16. Shortcut: 'd'.</li> <li>flags Any flags you want to pass to SDL::Video upon initialization. Defaults to SDL_ANYFORMAT. Flags should be <i>or'ed</i> together if you're passing more than one (flags =&gt; FOO|BAR). Shortcut: 'f'.</li> <li>resizable Set this to a true value to make the window resizable by the user. Default is off.</li> <li>exit_on_quit Set this to a true value to make the app exit if a SDL_QUIT event is triggered. Shortcut: 'eoq'.</li>
</ul> <h2>METHODS</h2> <h3><b>title()</b></h3> <h3>title( $new_title )</h3> <h3>title( $window_title, $icon_title )</h3>
<p>&quot;SDLx::App::title&quot; takes 0, 1, or 2 arguments. If no parameter is given, it returns the current application window title. If one parameter is passed, both the window title and icon title will be set to its value. If two parameters are passed the window title will be set to the first, and the icon title to the second.</p> <h3>delay( $ms )</h3>
<p>&quot;SDLx::App::delay&quot; takes 1 argument, and will sleep the application for that many ms.</p> <h3>ticks</h3>
<p>&quot;SDLx::App::ticks&quot; returns the number of ms since the application began.</p> <h3>error</h3>
<p>&quot;SDLx::App::error&quot; returns the last error message set by the SDL.</p> <h3>resize( $width, $height )</h3>
<p>&quot;SDLx::App::resize&quot; takes a new width and height of the application. Only works if the application was originally created with the resizable option.</p> <h3>fullscreen</h3>
<p>&quot;SDLx::App::fullscreen&quot; toggles the application in and out of fullscreen mode.</p> <h3>iconify</h3>
<p>&quot;SDLx::App::iconify&quot; iconifies the application window.</p> <h3>grab_input( $CONSTANT )</h3>
<p>&quot;SDLx::App::grab_input&quot; can be used to change the input focus behavior of the application. It takes one argument, which should be one of the following:</p>
<ul> <li>SDL_GRAB_QUERY</li> <li>SDL_GRAB_ON</li> <li>SDL_GRAB_OFF</li>
</ul> <h3>sync</h3>
<p>&quot;SDLx::App::sync&quot; encapsulates the various methods of synchronizing the screen with the current video buffer. &quot;SDLx::App::sync&quot; will do a fullscreen update, using the double buffer or OpenGL buffer if applicable. This is preferred to calling flip on the application window.</p> <h3>attribute( $attr )</h3> <h3>attribute( $attr, $value )</h3>
<p>&quot;SDLx::App::attribute&quot; allows one to get and set GL attributes. By passing a value in addition to the attribute selector, the value will be set. &quot;SDL:::App::attribute&quot; always returns the current value of the given attribute, or Carp::confess on failure.</p> <h2>CALLBACKS</h2>
<p>&quot;SDLx::App&quot; is a &quot;SDLx::Controller&quot;. Use the event, show and handlers to run the app.</p>

<pre>  use SDL;
  use SDLx::App;
 
  use SDL::Event; #Where ever the event call back is processed
  my $app = SDLx::App-&gt;new( width =&gt; 200, height =&gt; 200);
  $app-&gt;add_event_handler( sub{
      my ($event, $app) = @_;
      return $_[0]-&gt;type == SDL_QUIT ? 0 : 1;
  });
  $app-&gt;add_show_handler( sub{
      my ($delta, $app) = @_;
      $app-&gt;update;
  } );
  $app-&gt;add_move_handler( sub{ 
      my ($step, $app, $t) = @_;
      #calc your physics here 
  } );
  $app-&gt;run();
</pre>
<p>see SDLx::Controller for more details.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>SEE ALSO</h2>
<p>perl SDL::Surface SDL::Event SDL::OpenGL</p>
