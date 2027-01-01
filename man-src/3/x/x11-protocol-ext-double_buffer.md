---
title: "X11::Protocol::Ext::DOUBLE_BUFFER(3)"
name: "x11-protocol-ext-double_buffer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-double_buffer/"
description: "X11::Protocol::Ext::DOUBLE_BUFFER – window off-screen double buffering"
---

<p>X11::Protocol::Ext::DOUBLE_BUFFER – window off-screen double buffering</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('DOUBLE-BUFFER')
   or print "DOUBLE-BUFFER extension not available";</code></pre><h2>DESCRIPTION</h2>
<p>The DOUBLE-BUFFER extension lets a program draw into an off-screen &quot;back buffer&quot; on a window and when ready swap it to the user-visible &quot;front&quot;. A back buffer is a drawable with the same size, depth, visibility, etc as the window proper.</p>
<p>Drawing off-screen then swapping to visible is good for smooth frame by frame animations or if some drawing is complex or poorly implemented and has clears or overwriting which would flash if done directly to the window.</p>
<p>Off-screen drawing can also be implemented by a pixmap and copy into the window but the server might implement a back buffer more efficiently. In particular the back buffer only needs to be visible portions of a window so memory is not used for overlapped areas.</p>
<p>The server might support double buffering only on certain visuals. DbeGetVisualInfo() lists those which are supported, or just try to create a back buffer for a window and watch for an error reply.</p>
<p>See <i>examples/dbe-swap.pl</i> for a simple program drawing with double buffering.</p> <h2>REQUESTS</h2>
<p>The following requests are made available with an init_extension() per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $bool = $X-&gt;init_extension('DOUBLE-BUFFER');
</pre>
<dl> 
<dt>&quot;($server_major, $server_minor) = $X-&gt;DbeGetVersion ($client_major, $client_minor)&quot;</dt> 
<dd>Negotiate a protocol version with the server. $client_major and $client_minor is what the client would like, the returned $server_major and $server_minor is what the server will do, which might be less than requested (but not higher). <p>The code here supports 1.0 and automatically negotiates within init_extension() so direct use of DbeGetVersion() is not necessary.</p> </dd> 
<dt>&quot;$X-&gt;DbeAllocateBackBufferName ($window, $buffer, $action_hint)&quot;</dt> 
<dd>Create $buffer (a new XID) as the back buffer on $window. $buffer is a drawable and can be used with all usual drawing operations.  <pre>    my $buffer = $X-&gt;new_rsrc;
    $X-&gt;DbeAllocateBackBufferName ($window, $buffer, 'Copied');
    </pre> <p>$action_hint is the most likely $action in later DbeSwapBuffers() requests (see below). But this is just a hint and doesn't restrict what can be done.</p> <p>If $window is already double buffered then $buffer becomes another reference to that back buffer.</p> <p>If $window is destroyed (DestroyWindow()) then $buffer continues to exist and should still be deallocated (below), but attempting to draw into it gives a &quot;Resource&quot; error reply.</p> </dd> 
<dt>&quot;$X-&gt;DbeDellocateBackBufferName ($buffer)&quot;</dt> 
<dd>Deallocate $buffer and release that XID. <p>If multiple DbeAllocateBackBufferName() requests have been made on a window then all the other XIDs continue to refer to the window back buffer. The underlying buffer remains until all buffer XIDs for it are deallocated.</p> </dd> 
<dt>&quot;$X-&gt;DbeSwapBuffers ($window1,$action1, $window2,$action2,...)&quot;</dt> 
<dd>Swap the front and back buffers on each given $window (XIDs). The back buffer becomes visible and what was the front becomes the back.  <pre>  $X-&gt;DbeSwapBuffers ($window1, 'Background',
                      $window2, 'Untouched');
    </pre> <p>Only the content is swapped, the XIDs are unchanged, so $window is still the visible window front and any $buffer XIDs to it are still the back.</p> <p>The contents of each back buffer after swapping are controlled by the corresponding $action for each window (string type &quot;DbeSwapAction&quot;),</p>  <pre>     $action        new back buffer contents
    ---------       --------------------------
    &quot;Undefined&quot;     undefined contents
    &quot;Background&quot;    cleared to the window background
    &quot;Untouched&quot;     left at current content (previous visible)
    &quot;Copied&quot;        content of the old back buffer (unchanged)
    </pre> <p>&quot;Untouched&quot; means the contents of the front buffer are swapped to the back buffer unchanged.</p> <p>&quot;Copied&quot; is as if the back buffer content is copied to the front, making both now the same.</p> </dd> 
<dt>&quot;$X-&gt;DbeBeginIdiom ()&quot;</dt> 
 
<dt>&quot;$X-&gt;DbeEndIdiom ()&quot;</dt> 
<dd>Hint to the server that a sequence of swap and/or drawing operations between Begin and End might be done as an atomic combination for higher performance. If the server doesn't recognise the sequence then it runs it sequentially as normal. <p>If a DbeSwapBuffers() is in the idiom then it should be the first request, immediately following the Begin.</p>  <pre>    # swap then clear back buffer to a GC stipple
    # no guarantee any server would actually optimize this!
    $X-&gt;DbeBeginIdiom;
    $X-&gt;DbeSwapBuffers ($window, 'Undefined');
    $X-&gt;PolyFillRectangle ($buffer, $gc, [0,0,$width,$height]);
    $X-&gt;DbeEndIdiom;
    </pre> <p>There doesn't need to be a swap in an idiom. For example a CopyArea() of some parts of the back buffer to the window might be in a Begin/End and might perhaps be optimized by the server.</p>  <pre>    $X-&gt;DbeBeginIdiom;
    $X-&gt;CopyArea ($buffer, $window,  # from buffer to window
                  $gc, $x,$y,$width,$height, $dstx,$dsty);
    # more stuff ...
    $X-&gt;DbeEndIdiom;
    </pre> <p>The idea of idiom groupings is to have a flexible way to express combination operations, including things not yet imagined, rather than adding specific requests to the protocol. In principle the server can always optimize consecutive requests but that depends on them arriving at the server together. A DbeBeginIdiom() is like permission to the server to defer performing the requests and wait, if it wishes, to see if what follows can be combined.</p> </dd> 
<dt>&quot;@infos = $X-&gt;DbeGetVisualInfo ($drawable1, $drawable2, ...)&quot;</dt> 
 
<dt>&quot;@infos = $X-&gt;DbeGetVisualInfo ()&quot;</dt> 
<dd>For each $drawable, return a list of the visual IDs on that screen which support double-buffering.  <pre>    my ($info_aref_drawable1, $info_aref_drawable2)
      = $X-&gt;DbeGetVisualInfo ($drawable1, $drawable2);
    </pre> <p>If no drawables are given then return information about each screen on the server.</p>  <pre>    my @list_of_info_aref = $X-&gt;DbeGetVisualInfo ();
    </pre> <p>Each returned value is an arrayref. Each arrayref contains a list of visual ID and visual data pairs,</p>  <pre>    # each $info_aref is
    [ $visual_id1, [ $depth, $perflevel ],
      $visual_id2, [ $depth, $perflevel ],
      ...
    ]
    </pre> <p>$depth is the visual's depth the same as in the server info &quot;$X-&gt;{'visuals'}-&gt;{$visual_id}-&gt;{'depth'}&quot;.</p> <p>$perflevel is an integer indicating how good the performance of double buffering is on this visual. A higher value means higher performance, but the actual number has no meaning and in particular cannot be compared between different servers.</p> <p>If enquiring about a single drawable's screen then use a list context like the following. The result in scalar context is unspecified as yet.</p>  <pre>    my ($info_aref) = $X-&gt;DbeGetVisualInfo ($X-&gt;root);
    </pre> <p>The visual+perf are pairs so they can be put into a hash to check support for double buffering on a given visual,</p>  <pre>    my %hash = @$info_aref;   # pairs $visualid =&gt; [$d,$p]
    if ($hash{$my_visual_id}) {
      print &quot;double buffering is available on my_visual_id\n&quot;;
    }
    </pre> <p>If you've got a choice of equally suitable visuals for application display then the performance level might be compared to choose the best.</p> <p>&quot;List::Pairwise&quot; has some grep and map functions for pair lists like the $info_aref.</p> <p>See <i>examples/dbe-info.pl</i> for a simple program printing this info.</p> </dd> 
<dt>&quot;$window = $X-&gt;DbeGetBackBufferAttributes ($buffer)&quot;</dt> 
<dd>Return the window (an integer XID) which $buffer is for. If its target window has been destroyed (DestroyWindow()) then the return is &quot;None&quot;.</dd>
</dl> <h2>ENUM TYPES</h2>
<p>The following types are available for &quot;$X-&gt;interp()&quot; and &quot;$X-&gt;num()&quot;, after init_extension().</p>
<dl> 
<dt>DbeSwapAction</dt> 
<dd> <pre>    &quot;Undefined&quot;    0
    &quot;Background&quot;   1
    &quot;Untouched&quot;    2
    &quot;Copied&quot;       3
    </pre> </dd>
</dl>
<p>For example,</p>

<pre>    my $num = $X-&gt;num(&quot;DbeSwapAction&quot;, &quot;Background&quot;);
    # sets $num to 2
</pre> <h2>BUGS</h2>
<p>In some XFree86 3.x servers there was a bug in DbeGetVisualInfo() where the reply length was miscalculated, being bytes instead of CARD32s, resulting in a length value bigger than the actual data sent. The symptom is the client hangs waiting for data the length says should follow but which never does.</p>
<p>This affects all client code, including the Xlib XdbeGetVisualInfo() as used for instance by the &quot;xdpyinfo&quot; program.</p>
<p>Is there a good way to notice the problem? Probably not beyond looking at the server name and version and either forbidding the request or doing something nasty to the way handle_input() reads as a workaround.</p> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::Ext::Composite</p>
<p><i>/usr/share/doc/x11proto-xext-dev/dbe.txt.gz</i></p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
