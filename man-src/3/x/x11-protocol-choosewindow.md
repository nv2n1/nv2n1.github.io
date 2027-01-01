---
title: "X11::Protocol::ChooseWindow(3)"
name: "x11-protocol-choosewindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-choosewindow/"
description: "X11::Protocol::ChooseWindow – user click to choose window"
---

<p>X11::Protocol::ChooseWindow -- user click to choose window</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol::ChooseWindow;
 my $client_window = X11::Protocol::ChooseWindow-&gt;choose (X =&gt; $X);</code></pre><h2>DESCRIPTION</h2>
<p>This spot of code lets the user click on a toplevel window to choose it, in a similar style to the &quot;xwininfo&quot; or &quot;xkill&quot; programs.</p> <h3>Implementation</h3>
<p>The choose is implemented in a similar way to the &quot;xwininfo&quot; etc programs. It consists of GrabPointer() on the root window, wait for a &quot;ButtonPress&quot; and &quot;ButtonRelease&quot; from the user, get the frame window from the &quot;ButtonPress&quot; event, then the client window under there from frame_window_to_client() of &quot;X11::Protocol::WM&quot;.</p>
<p>&quot;KeyPress&quot; events are not used and they go to the focus window in the usual way. This can be good in a command line program since it lets the user press &quot;^C&quot; (&quot;SIGINT&quot;) in an &quot;xterm&quot; or similar. Perhaps in the future there could be an option to watch for &quot;Esc&quot; to cancel or some such.</p>
<p>A virtual root per root_to_virtual_root() in &quot;X11::Protocol::WM&quot; is used if present. This helps &quot;ChooseWindow&quot; work with &quot;amiwm&quot; and similar virtual root window managers.</p> <h2>FUNCTIONS</h2>
<p>The following choose() is in class method style with the intention of perhaps in the future having objects of type &quot;X11::Protocol::ChooseWindow&quot; holding state and advanced by events supplied by an external main loop.</p> <h3>Choosing</h3>
<dl> 
<dt>&quot;$window = X11::Protocol::ChooseWindow-&gt;choose (key=&gt;value,...)&quot;</dt> 
<dd>Read a user button press to choose a toplevel window. The key/value options are as follows,  <pre>    X        =&gt; X11::Protocol object
    display  =&gt; string &quot;:0:0&quot; etc
    screen   =&gt; integer, eg. 0
    root     =&gt; XID of root window
    time     =&gt; integer server timestamp
    event    =&gt; hashref of event initiating the choose
    cursor       =&gt; XID of cursor
    cursor_glyph =&gt; integer glyph for cursor font
    cursor_name  =&gt; string name from cursor font
    </pre> <p>&quot;X&quot; or &quot;display&quot; gives the server, or the default is to open the &quot;DISPLAY&quot; environment variable. &quot;X&quot; for an &quot;X11::Protocol&quot; object is usual, but sometimes it can make sense to open a new connection just to choose.</p> <p>&quot;root&quot; or &quot;screen&quot; gives the root window to choose on, or the default is the current screen of $X, which in turn defaults to the screen part of the display name. If there's a window manager virtual root then that's automatically used as necessary.</p> <p>&quot;time&quot; or the time field in &quot;event&quot; is a server timestamp for the GrabPointer(). This guards against stealing a grab from another client if badly lagged. Omitted or &quot;undef&quot; means &quot;CurrentTime&quot;. In a command line program there might be no initiating event, making &quot;CurrentTime&quot; all that's possible.</p> <p>&quot;cursor&quot; etc is the mouse pointer cursor to show during the choose, as a visual indication to the user. The default is a &quot;crosshair&quot;. &quot;cursor_name&quot; or &quot;cursor_glyph&quot; are from the usual cursor font. See X11::CursorFont for available names. For example perhaps the &quot;exchange&quot; cursor to choose a window for some sort of swap or flip,</p>  <pre>    $window = X11::Protocol::ChooseWindow-&gt;choose
                (X =&gt; $X,
                 cursor_name =&gt; &quot;exchange&quot;);
    </pre> <p>A &quot;cursor&quot; XID can be created by any client as usual. Don't forget to flush if creating a cursor from one connection, so it's ready for use from another.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::WM, X11::CursorFont</p>
<p><b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1), <b><a href="/docs/linux/man/1-xkill/">xkill</a></b>(1), and their <i>dsimple.c</i> Select_Window() code</p>
<p>&quot;Inter-Client Communication Conventions Manual&quot; section &quot;WM_STATE Property&quot; for notes on using &quot;WM_STATE&quot; to identify client windows.</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2016, 2017, 2019 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
