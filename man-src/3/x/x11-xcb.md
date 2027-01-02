---
title: "X11::XCB(3)"
name: "x11-xcb"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-xcb/"
description: "X11::XCB – perl bindings for libxcb"
---

<p>X11::XCB – perl bindings for libxcb</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::XCB::Connection;
  my $x = X11::XCB::Connection-&gt;new;
  my $window = $x-&gt;root-&gt;create_child(
    class =&gt; X11::XCB::WINDOW_CLASS_INPUT_OUTPUT(),
    rect =&gt; [0, 0, 200, 200],
    background_color =&gt; '#FF00FF',
  );
  $window-&gt;map;
  print "Press Enter to continue\n";
  &lt;&gt;;</code></pre><h2>DESCRIPTION</h2>
<p>These bindings wrap libxcb (a C library to speak with X11, in many cases better than Xlib in many aspects) and provide a nice object oriented interface to its methods (using Mouse).</p>
<p>Please note that its aim is <b>NOT</b> to provide yet another toolkit for creating graphical applications. It is a low-level method of communicating with X11. Use cases include testcases for all kinds of X11 applications, implementing really simple applications which do not require an graphical toolkit (such as GTK, QT, etc.) or command-line utilities which communicate with X11.</p>
<p><b>WARNING</b>: X11::XCB is in a rather early stage and thus API breaks may happen in future versions. It is not yet widely used.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;http://xcb.freedesktop.org/&gt;</dt> 
<dd>The website of libxcb.</dd> 
<dt>&lt;https://github.com/zhmylove/X11-XCB&gt;</dt> 
<dd>The git webinterface for the development of X11::XCB.</dd> 
<dt>&lt;http://code.stapelberg.de/git/i3/tree/testcases?h=next&gt;</dt> 
<dd>The i3 window manager includes testcases which use X11::XCB.</dd> 
<dt>&lt;https://github.com/zhmylove/korgwm&gt;</dt> 
<dd>The korgwm is written entirely in Perl and based on X11::XCB.</dd>
</dl> <h2>AUTHOR</h2>
<p>Michael Stapelberg, &lt;michael+xcb@stapelberg.de&gt;, Maik Fischer, &lt;maikf+xcb@qu.cx&gt;, Sergei Zhmylev, &lt;zhmylove@narod.ru&gt;</p> <h2>INSTALLATION</h2>
<p>To install this module type the following:</p>

<pre>    perl Makefile.PL
    make
    make test
    make install
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023 Michael Stapelberg, Copyright (C) 2011 Maik Fischer, Copyright (C) 2023-2026 Sergei Zhmylev</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
