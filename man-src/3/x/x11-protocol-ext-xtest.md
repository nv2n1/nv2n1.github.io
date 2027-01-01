---
title: "X11::Protocol::Ext::XTEST(3)"
name: "x11-protocol-ext-xtest"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-xtest/"
description: "X11::Protocol::Ext::XTEST – synthetic user input and more"
---

<p>X11::Protocol::Ext::XTEST – synthetic user input and more</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('XTEST')
   or print "XTEST extension not available";
 $X-&gt;XTestFakeInput (name   =&gt; 'ButtonPress',
                     detail =&gt; 3);  # physical button 3
 $X-&gt;XTestFakeInput (name   =&gt; 'ButtonRelease',
                     detail =&gt; 3);</code></pre><h2>DESCRIPTION</h2>
<p>The XTEST extension provides</p>
<ul> <li>Synthetic keyboard and mouse pointer actions.</li> <li>Displayed cursor comparisons.</li> <li>Test programs continuing during &quot;GrabServer&quot; by other clients.</li>
</ul>
<p>These things help exercise library or server features which would otherwise require user interaction.</p> <h2>REQUESTS</h2>
<p>The following requests are made available with an init_extension(), as per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $is_available = $X-&gt;init_extension('XTEST');
</pre>
<dl> 
<dt>&quot;($server_major, $server_minor) = $X-&gt;XTestGetVersion ($client_major, $client_minor)&quot;</dt> 
<dd>Negotiate a protocol version with the server. $client_major and $client_minor is what the client would like. The returned $server_major and $server_minor is what the server will do. <p>The current code supports up to 2.1. The intention would be to automatically negotiate in init_extension() if/when necessary.</p> </dd>
</dl> <h3>Cursor Comparisons</h3>
<dl> 
<dt>&quot;$is_same = $X-&gt;XTestCompareCursor ($window, $cursor)&quot;</dt> 
<dd>Return true if the cursor attribute of $window is equal to $cursor. $cursor can be</dd>
</dl> <ul> <li>XID (an integer) of a cursor.</li> <li>&quot;None&quot; (or 0).</li> <li>&quot;CurrentCursor&quot; (or 1) for the currently displayed cursor.</li>
</ul> <p>This can be used to check that the cursor attribute of some $window is a desired setting, for example</p>

<pre>    $desired_cursor = $X-&gt;new_rsrc;
    $X-&gt;CreateGlyphCursor ($desired_cursor, ...);
    $X-&gt;XTestCompareCursor ($window, $desired_cursor)
      or die &quot;Oops, $window doesn't have desired cursor&quot;;
</pre>
<p>Or alternatively, construct a window with a particular cursor and use &quot;CurrentCursor&quot; to check that what's currently displayed is as desired, for example to see if a GrabPointer() is displaying what's intended,</p>

<pre>    my $test_window = $X-&gt;new_rsrc;
    $X-&gt;CreateWindow ($test_window, ...,
                      cursor =&gt; $desired_cursor);
    $X-&gt;XTestCompareCursor ($test_window, &quot;CurrentCursor&quot;);
      or die &quot;Oops, currently displayed cursor is not as desired&quot;;
</pre> <h3>Simulated Input</h3>
<dl> 
<dt>&quot;$X-&gt;XTestFakeInput (name=&gt;...)&quot;</dt> 
 
<dt>&quot;$X-&gt;XTestFakeInput ([ name=&gt;... ])&quot;</dt> 
 
<dt>&quot;$X-&gt;XTestFakeInput ([ name=&gt;], [name=&gt;], ...)&quot;</dt> 
<dd>Simulate user input for button presses, key presses, and pointer movement. <p>An input action is specified as an event packet using fields similar to &quot;$X-&gt;pack_event()&quot;.</p> <p>XTestFakeInput() is always a single user action, so for example a button press and button release are two separate XTestFakeInput() requests. For the core events a single event packet is enough to describe an input but some extensions such as &quot;XInputExtension&quot; may require more.</p> </dd>
</dl> <dl> 
<dt>Button Press and Release</dt> 
<dd>The argument fields are  <pre>    name       &quot;ButtonPress&quot; or &quot;ButtonRelease&quot;
    detail     physical button number (1 upwards)
    time       milliseconds delay before event, default 0
    </pre> <p>For example to fake a physical button 3 press</p>  <pre>    $X-&gt;XTestFakeInput (name   =&gt; 'ButtonPress',
                        detail =&gt; 3);
    </pre> <p>&quot;detail&quot; is the physical button number, before the core protocol SetPointerMapping() translation is applied. To simulate a logical button it's necessary to check GetPointerMapping() to see which physical button, if any, corresponds.</p> <p>Be careful when faking a &quot;ButtonPress&quot; as it might be important to fake a matching &quot;ButtonRelease&quot; too. On the X.org server circa 1.9.x after a synthetic press the physical mouse doesn't work to generate a release and the button is left hung (presumably in its normal implicit pointer grab).</p> </dd> 
<dt>Key Press and Release</dt> 
<dd>The argument fields are  <pre>    name       &quot;KeyPress&quot; or &quot;KeyRelease&quot;
    detail     keycode (integer)
    time       milliseconds delay before event, default 0
    </pre> </dd> 
<dt>Mouse Pointer Movement</dt> 
<dd>Mouse pointer motion can be induced with the following. The effect is similar to a WarpPointer().  <pre>    name       &quot;MotionNotify&quot;
    root       XID of root window, default &quot;None&quot; for current
    root_x     \ pointer position to move to
    root_y     /
    detail     flag 0=absolute, 1=relative, default 0
    time       milliseconds delay before event, default 0
    </pre> <p>&quot;root&quot; is the root window (integer XID) to move on. The default &quot;None&quot; (or 0) means the screen the pointer is currently on.</p>  <pre>    $X-&gt;XTestFakeInput (name   =&gt; 'MotionNotify',
                        root_x =&gt; 123,
                        root_y =&gt; 456);
    </pre> <p>&quot;detail&quot; can be 1 to move relative to the current mouse position.</p>  <pre>    $X-&gt;XTestFakeInput (name   =&gt; 'MotionNotify',
                        root_x =&gt; 10,
                        root_y =&gt; -20,
                        detail =&gt; 1); # relative motion
    </pre> </dd> 
<dt>Other Events</dt> 
<dd>Extension events can be faked after an init_extension() so they're recognised by &quot;$X-&gt;pack_event()&quot;. It's up to the server or extension which events can actually be simulated. <p>If an extension input requires more than one event packet to describe then pass multiple arrayrefs. For example &quot;DeviceMotion&quot; (from &quot;XInputExtension&quot;) may need further &quot;DeviceValuator&quot; packets,</p>  <pre>    $X-&gt;XTestFakeInput ([ name =&gt; 'DeviceMotion', ... ],
                        [ name =&gt; 'DeviceValuator', ... ],
                        [ name =&gt; 'DeviceValuator',  ... ]);
    </pre> </dd>
</dl> <p>For all events &quot;time&quot; is how long in milliseconds the server should wait before playing the event. The default is 0 for no delay. No further requests are processed from the current client during the delay, so a sequence of XTestFakeInput() with delays will execute sequentially with one delay after another.</p>
<p>Generally the event fields from a &quot;$X-&gt;{'event_handler'}&quot; function cannot be passed directly to XTestFakeInput() to replay it. In particular,</p>
<ul> <li>&quot;time&quot; from an event is a timestamp, so would have to be zeroed or adjusted to a relative time for a delay in XTestFakeInput().</li> <li>For &quot;MotionNotify&quot;, &quot;detail&quot; from an event is the hint mechanism, so would have to be zeroed for the absolute/relative flag in XTestFakeInput().</li> <li>For &quot;ButtonPress&quot; and &quot;ButtonRelease&quot;, &quot;detail&quot; from an event is a logical button number after SetPointerMapping() transformation, whereas XFakeInput() takes a physical number. A reverse lookup through the GetPointerMapping() table would be needed.</li>
</ul>  <h3>GrabServer Imperviousness</h3>
<dl> 
<dt>&quot;$X-&gt;XTestGrabControl ($impervious)&quot;</dt> 
<dd>Control the current client's behaviour during a GrabServer() by another client. <p>If $impervious is 1 then the current client can continue to make requests, ie. it's impervious to server grabs by other clients.</p> <p>If $impervious is 0 then the current client behaves as normal. Its requests wait during any GrabServer() by another client.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::Ext::XInputExtension</p>
<p><b><a href="/docs/linux/man/1-xdotool/">xdotool</a></b>(1), X11::GUITest, Xlib <b><a href="/docs/linux/man/3-xtestqueryextension/">XTestQueryExtension</a></b>(3)</p>
<p><i>/usr/share/doc/x11proto-xext-dev/xtest.txt.gz</i>, <i>/usr/share/X11/doc/hardcopy/Xext/xtest.PS.gz</i></p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
