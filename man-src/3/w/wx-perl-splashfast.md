---
title: "Wx::Perl::SplashFast(3)"
name: "wx-perl-splashfast"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-perl-splashfast/"
description: "Wx::Perl::SplashFast – Fast splash screen for the Wx module."
---

<p>Wx::Perl::SplashFast – Fast splash screen for the Wx module.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wx::Perl::SplashFast ('/path/to/logo.jpg',3000);
  # timeout in milliseconds
  package myApp ;
  # subclass Wx::App ...
  package myFrame;
  # subclass Wx::Frame ...
  package main;
  my $myApp = myApp-&gt;new();
  my $frame = myFrame-&gt;new();
  $myApp-&gt;MainLoop();</code></pre><h2>DESCRIPTION</h2>
<p>Using Wx::SplashScreen from Wx::App::OnInit may cause a high delay before the splash screen is shown on low end machines.</p>
<p>This module works around this limitation; you just need to follow the example.</p> <h2>USAGE</h2>
<p>Just put the code inside the 'BEGIN {}' of your main app, like:</p>

<pre>  sub BEGIN {
    use Wx::Perl::SplashFast ;
    Wx::Perl::SplashFast-&gt;new(&quot;./logo.jpg&quot;,5000);
  }
</pre>
<p>or load the module before any other:</p>

<pre>  use Wx::Perl::SplashFast (&quot;./logo.jpg&quot;,5000) ;
  use Wx ;
  ...
</pre> <h3>import ( IMG_FILE, SPLASH_TIMEOUT )</h3>
<dl> 
<dt>IMG_FILE</dt> 
<dd>Path of the image file to show.</dd> 
<dt>SPLASH_TIMEOUT</dt> 
<dd>Timeout of the splash screen in milliseconds.</dd>
</dl>
<p>If you &quot;use Wx::Perl::SplashFast './logo.jpg', 1000;&quot; this has the same affetc as.</p>

<pre>  BEGIN {
    require Wx::Perl::SplashFast;
    Wx::Perl::SplashFast-&gt;new( './logo.jpg', 1000 );
  }
</pre> <h3>new ( IMG_FILE , SPLASH_TIMEOUT )</h3>
<p>Show the splash screen.</p>
<dl> 
<dt>IMG_FILE</dt> 
<dd>Path of the image file to show.</dd> 
<dt>SPLASH_TIMEOUT</dt> 
<dd>Timeout of the splash screen in milliseconds.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  use Wx::Perl::SplashFast (&quot;./logo.jpg&quot;,5000) ;
  # Don't forget to put your own image in the same path. Duh
  package myApp ;
  use base 'Wx::App';
  sub OnInit { return(@_[0]) ;}
  package myFrame ;
  use base 'Wx::Frame';
  use Wx qw( wxDEFAULT_FRAME_STYLE );
  sub new {
    my $app = shift ;
    my( $frame ) = $app-&gt;SUPER::new( @_[0] , -1, 'wxPerl Test' ,
                                     [0,0] , [400,300] ) ;
    return( $frame ) ;
  }
  package main ;
  use Wx ;
  my $myApp = myApp-&gt;new() ;
  print &quot;window\n&quot; ;
  my $win = myFrame-&gt;new() ;
  $win-&gt;Show(1) ;
  $myApp-&gt;SetTopWindow( $win ) ;
  $myApp-&gt;MainLoop();
</pre> <h2>SEE ALSO</h2>
<p>Wx, &lt;Wx:SplashScreen&gt;</p> <h2>AUTHOR</h2>
<p>Graciliano M. P. &lt;gm@virtuasites.com.br&gt; Thanks to wxWidgets people and Mattia Barbon for wxPerl! :P</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
