---
title: "X11::Protocol::Ext::XFIXES(3)"
name: "x11-protocol-ext-xfixes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-xfixes/"
description: "X11::Protocol::Ext::XFIXES – miscellaneous \"fixes\" extension"
---

<p>X11::Protocol::Ext::XFIXES – miscellaneous &quot;fixes&quot; extension</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('XFIXES')
   or print "XFIXES extension not available";</code></pre><h2>DESCRIPTION</h2>
<p>The XFIXES extension adds some features which are conceived as &quot;fixing&quot; omissions in the core X11 protocol, including</p>
<ul> <li>Events for changes to the selection (the cut and paste between clients).</li> <li>Current cursor image fetching, cursor change events, and cursor naming and hiding.</li> <li>Server-side &quot;region&quot; objects representing a set of rectangles.</li>
</ul> <h2>REQUESTS</h2>
<p>The following are made available with an init_extension() per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $bool = $X-&gt;init_extension('XFIXES');
</pre> <h3>XFIXES version 1.0</h3>
<dl> 
<dt>&quot;($server_major, $server_minor) = $X-&gt;XFixesQueryVersion ($client_major, $client_minor)&quot;</dt> 
<dd>Negotiate a protocol version with the server. $client_major and $client_minor is what the client would like, the returned $server_major and $server_minor is what the server will do, which might be less than requested (but not more than). <p>The current code in this module supports up to 4.0 and automatically negotiates within init_extension(), so direct use of XFixesQueryVersion() is not necessary. Asking for higher than the code supports might be a bad idea.</p> </dd> 
<dt>&quot;($atom, $str) = $X-&gt;XFixesChangeSaveSet ($window, $mode, $target, $map)&quot;</dt> 
<dd>Insert or delete $window (an XID) from the &quot;save set&quot; of resources to be retained on the server when the client disconnects. This is an extended version of the core ChangeSaveSet() request. <p>$mode is either &quot;Insert&quot; or &quot;Delete&quot;.</p> <p>$target is how to reparent $window on client close-down, either &quot;Nearest&quot; or &quot;Root&quot;. The core ChangeSaveSet() is &quot;Nearest&quot; and means go to the next non-client ancestor window. &quot;Root&quot; means go to the root window.</p> <p>$map is either &quot;Map&quot; or &quot;Unmap&quot; to apply to $window on close-down. The core ChangeSaveSet() is &quot;Map&quot;.</p> </dd> 
<dt>$X-&gt;XFixesSelectSelectionInput ($window, $selection, $event_mask)&gt;</dt> 
<dd>Select &quot;XFixesSelectionNotify&quot; events (see &quot;EVENTS&quot; below) to be sent to $window when $selection (an atom) changes.  <pre>    $X-&gt;XFixesSelectSelectionInput ($my_window,
                                    $X-&gt;atom('PRIMARY'),
                                    0x07);
    </pre> <p>$window is given in the resulting &quot;XFixesSelectionNotify&quot;. It probably works to make it just a root window. Selections are global to the whole server, so the window doesn't implicitly choose a screen or anything.</p> <p>$event_mask has three bits for which event subtypes should be reported.</p>  <pre>                            bitpos  bitval
    SetSelectionOwner         0      0x01
    SelectionWindowDestroy    1      0x02
    SelectionClientClose      2      0x04
    </pre> <p>There's no pack function for these yet so just give an integer, for instance 0x07 for all three.</p> <p>See <i>examples/xfixes-selection.pl</i> for a sample program listening to selection changes with this request.</p> </dd> 
<dt>$X-&gt;XFixesSelectCursorInput ($window, $event_mask)&gt;</dt> 
<dd>Select &quot;XFixesCursorNotify&quot; events (see &quot;EVENTS&quot; below) to be sent to the client. <p>$window is given in the resulting &quot;XFixesSelectionNotify&quot;. It probably works to make it just a root window. The cursor image is global and the events are for any change, not merely within $window.</p> <p>$event_mask has only a single bit, asking for displayed cursor changes,</p>  <pre>                     bitpos  bitval
    DisplayCursor      0      0x01
    </pre> <p>There's no pack function for this yet, just give integer 1 or 0.</p> </dd> 
<dt>($root_x,$root_y, $width,$height, $xhot,$yhot, $serial, $pixels) = $X-&gt;XFixesGetCursorImage ()&gt;</dt> 
<dd>Return the size and pixel contents of the currently displayed mouse pointer cursor. <p>$root_x,$root_y returned are the pointer location in root window coordinates (similar to QueryPointer()).</p> <p>$width,$height is the size of the cursor image. $xhot,$yhot is the &quot;hotspot&quot; position within that, which is the pixel which follows the pointer location.</p> <p>$pixels is a byte string of packed &quot;ARGB&quot; pixel values. Each is 32-bits in client byte order, with $width many in each row and $height such rows and no padding in between, so a total &quot;4*$width*$height&quot; bytes. This can be unpacked with for instance</p>  <pre>    my @argb = unpack 'L*', $pixels; # each 0xAARRGGBB
    # top left pixel is in $argb[0]
    my $alpha = ($argb[0] &gt;&gt; 24) &amp; 0xFF;  # each value
    my $red   = ($argb[0] &gt;&gt; 16) &amp; 0xFF;  # 0 to 255
    my $green = ($argb[0] &gt;&gt; 8)  &amp; 0xFF;
    my $blue  =  $argb[0]        &amp; 0xFF;
    </pre> <p>The alpha transparency is pre-multiplied into the RGB components, so if the alpha is zero (transparent) then the components are zero too.</p> <p>The core CreateCursor() bitmask always makes alpha=0 transparent or alpha=255 opaque pixels. The RENDER extension (see X11::Protocol::Ext::RENDER) can make partially transparent cursors.</p> <p>There's no direct way to get the image of a cursor by its XID (except something dodgy like a GrabPointer() to make it the displayed cursor). Usually cursor XIDs are only ever created by a client itself so no need to read back (and the cursor XID can't be read out of an arbitrary window -- though the XTEST extension can do some comparing, per X11::Protocol::Ext::XTEST).</p> <p>For reference, in the X.org server circa version 1.11, the server may start up with no cursor at all, and when that happens an attempt to XFixesGetCursorImage() gives a &quot;Cursor&quot; error. In practice this probably only happens using a bare Xvfb or similar, since in normal use xdm or the window manager will almost certainly have set a cursor.</p> <p>See <i>examples/xfixes-cursor-image.pl</i> for a sample program getting the cursor image with this request.</p> </dd>
</dl> <h3>XFIXES version 2.0</h3>
<p>A region object on the server represents a set of rectangles, each x,y,width,height, with positive or negative x,y, and the set possibly made of disconnected sections, etc. (Basically a server-side copy of the Xlib region code, see <b><a href="/docs/linux/man/3-xcreateregion/">XCreateRegion</a></b>(3).)</p>
<p>Each rectangle might be just 1x1 for a single pixel, so a region can represent any bitmap, but it's geared towards the sort of rectangle arithmetic which arises from overlapping rectangular windows etc.</p>
<dl> 
<dt>&quot;$X-&gt;XFixesCreateRegion ($region, $rect...)&quot;</dt> 
<dd>Create $region (a new XID) as a region and set it to the union of the given rectangles, or empty if none. Each $rect is an arrayref &quot;[$x,$y,$width,$height]&quot;.  <pre>    my $region = $X-&gt;new_rsrc;
    $X-&gt;XFixesCreateRegion ($region, [0,0,10,5], [100,100,1,1]);
    </pre> </dd> 
<dt>&quot;$X-&gt;XFixesCreateRegionFromBitmap ($region, $bitmap)&quot;</dt> 
<dd>Create a region initialized from the 1 bits of $bitmap (a pixmap XID).  <pre>    my $region = $X-&gt;new_rsrc;
    $X-&gt;XFixesCreateRegionFromBitmap ($region, $bitmap);
    </pre> </dd> 
<dt>&quot;$X-&gt;XFixesCreateRegionFromWindow ($region, $window, $kind)&quot;</dt> 
<dd>Create a region initialized from the shape of $window (an XID). $kind is either &quot;Bounding&quot; or &quot;Clip&quot; as per the SHAPE extension (see X11::Protocol::Ext::SHAPE).  <pre>    my $region = $X-&gt;new_rsrc;
    $X-&gt;XFixesCreateRegionFromBitmap ($region, $window, 'Clip');
    </pre> <p>There's no need to &quot;$X-&gt;init_extension('SHAPE')&quot; before using this request. Any shape is just on the server and results in a $region of either a single rectangle or set of rectangles for a shape.</p> </dd> 
<dt>&quot;$X-&gt;XFixesCreateRegionFromGC ($region, $gc)&quot;</dt> 
<dd>Create a region initialized from the clip mask of $gc (an XID).  <pre>    my $region = $X-&gt;new_rsrc;
    $X-&gt;XFixesCreateRegionFromGC ($region, $gc);
    </pre> <p>The region is relative to the GC &quot;clip_x_origin&quot; and &quot;clip_y_origin&quot;, ie. those offsets are not applied to the X,Y in the region.</p> </dd> 
<dt>&quot;$X-&gt;XFixesCreateRegionFromPicture ($region, $picture)&quot;</dt> 
<dd>Create a region initialized from a RENDER $picture (an XID).  <pre>    my $region = $X-&gt;new_rsrc;
    $X-&gt;XFixesCreateRegionFromBitmap ($region, $picture);
    </pre> <p>The region is relative to the picture &quot;clip_x_origin&quot; and &quot;clip_y_origin&quot;, ie. those offsets are not applied to the X,Y in the region.</p> <p>Picture objects are from the RENDER extension (see X11::Protocol::Ext::RENDER). This request always exists, but is not useful without RENDER.</p> </dd> 
<dt>&quot;$X-&gt;XFixesDestroyRegion ($region)&quot;</dt> 
<dd>Destroy $region.</dd> 
<dt>&quot;$X-&gt;XFixesSetRegion ($region, $rect...)&quot;</dt> 
<dd>Set $region to the union of the given rectangles, or empty if none. Each $rect is an arrayref &quot;[$x,$y,$width,$height]&quot;, as per XFixesCreateRegion() above.  <pre>    $X-&gt;XFixesSetRegion ($region, [0,0,20,10], [100,100,5,5])
    </pre> </dd> 
<dt>&quot;$X-&gt;XFixesCopyRegion ($dst, $src)&quot;</dt> 
<dd>Copy a region $src to region $dst.</dd> 
<dt>&quot;$X-&gt;XFixesUnionRegion ($src1, $src2, $dst)&quot;</dt> 
 
<dt>&quot;$X-&gt;XFixesIntersectRegion ($src1, $src2, $dst)&quot;</dt> 
 
<dt>&quot;$X-&gt;XFixesSubtractRegion ($src1, $src2, $dst)&quot;</dt> 
<dd>Set region $dst to respectively the union or intersection of $src1 and $src2, or the subtraction $src1 - $src2. <p>$dst can be one of the source regions if desired, to change in-place.</p> </dd> 
<dt>&quot;$X-&gt;XFixesInvertRegion ($src, $rect, $dst)&quot;</dt> 
<dd>Set region $dst to the inverse of $src bounded by rectangle $rect, ie. $rect subtract $src. $rect is an arrayref &quot;[$x,$y,$width,$height]&quot;.  <pre>    $X-XFixesInvertRegion ($src, [10,10, 200,100], $dst)&gt;
    </pre> <p>$dst can be the same as $src to do an &quot;in-place&quot; invert.</p> </dd> 
<dt>&quot;$X-&gt;XFixesTranslateRegion ($region, $dx, $dy)&quot;</dt> 
<dd>Move the area covered by $region by an offset $dx and $dy (integers).</dd> 
<dt>&quot;$X-&gt;XFixesRegionExtents ($dst, $src)&quot;</dt> 
<dd>Set region $dst to the rectangular bounds of region $src. If $src is empty then $dst is set to empty.</dd> 
<dt>&quot;($bounding, @parts) = $X-&gt;XFixesFetchRegion ($region)&quot;</dt> 
<dd>Return the rectangles which cover $region. Each returned element is an arrayref  <pre>    [$x,$y,$width,$height]
    </pre> <p>The first is a bounding rectangle, and after that the individual rectangles making up the region, in &quot;YX-banded&quot; order.</p>  <pre>    my ($bounding, @rects) = $X-&gt;XFixesFetchRegion ($region);
    print &quot;bounded by &quot;,join(',',@$bounding);
    foreach my $rect (@rects) {
      print &quot;  rect part &quot;,join(',',@$rect);
    }
    </pre> </dd> 
<dt>&quot;$X-&gt;XFixesSetGCClipRegion ($gc, $clip_x_origin, $clip_y_origin, $region)&quot;</dt> 
<dd>Set the clip mask of $gc (an XID) to $region (an XID), and set the clip origin to $clip_x_origin,$clip_x_origin. <p>This is similar to the core SetClipRectangles(), but the rectangles are from $region (and no &quot;ordering&quot; parameter).</p> </dd> 
<dt>&quot;$X-&gt;XFixesSetWindowShapeRegion ($window, $kind, $x_offset, $y_offset, $region)&quot;</dt> 
<dd>Set the shape mask of $window (an XID) to $region, at offset $x_offset,$y_offset into the window. $kind is a ShapeKind, either &quot;Bounding&quot; or &quot;Clip&quot;. <p>This is similar to ShapeMask() (see X11::Protocol::Ext::SHAPE) with operation &quot;Set&quot; and a a region instead of a bitmap.</p> <p>It's not necessary to &quot;$X-&gt;init_extension('SHAPE')&quot; before using this request. If SHAPE is not available on the server then presumably this request gives an error reply.</p> </dd> 
<dt>&quot;$X-&gt;XFixesSetPictureClipRegion ($picture, $clip_x_origin, $clip_y_origin, $region)&quot;</dt> 
<dd>Set the clip mask of RENDER $picture (an XID) to $region, and set the clip origin to $clip_x_origin,$clip_x_origin. <p>This is similar to RenderSetPictureClipRectangles(), but the rectangles are from $region.</p> <p>Picture objects are from the RENDER extension (see X11::Protocol::Ext::RENDER). The request always exists, but is not useful without RENDER.</p> </dd> 
<dt>&quot;$X-&gt;XFixesSetCursorName ($cursor, $str)&quot;</dt> 
<dd>Set a name for cursor object $cursor (an XID). The name string $str is interned as an atom in the server and therefore be a byte string of latin-1 characters. (Perhaps in the future that might be enforced here, or wide chars converted.)</dd> 
<dt>&quot;($atom, $str) = $X-&gt;XFixesGetCursorName ($cursor)&quot;</dt> 
<dd>Get the name of mouse pointer cursor $cursor (an XID), as set by XFixesSetCursorName(). <p>The returned $atom is the name atom (an integer) and $str is the name string (which is the atom's name). If there's no name for $cursor then $atom is string &quot;None&quot; (or 0 if no &quot;$X-&gt;{'do_interp'}&quot;) and $str is empty &quot;&quot;.</p> </dd> 
<dt>&quot;($x,$y, $width,$height, $xhot,$yhot, $serial, $pixels, $atom, $str) = $X-&gt;XFixesGetCursorImageAndName ()&quot;</dt> 
<dd>Get the image and name of the current mouse pointer cursor. The return is per XFixesGetCursorImage() plus XFixesGetCursorName() described above.</dd> 
<dt>&quot;$X-&gt;XFixesChangeCursor ($src, $dst)&quot;</dt> 
<dd>Change the contents of cursor $dst (an XID) to the contents of cursor $src (an XID).</dd> 
<dt>&quot;$X-&gt;XFixesChangeCursorByName ($src, $dst_str)&quot;</dt> 
<dd>Change the contents of any cursors with name $dst_str (a string) to the contents of cursor $src. If there's no cursors with name $dst_str then do nothing.</dd>
</dl> <h3>XFIXES version 3.0</h3>
<dl> 
<dt>&quot;$X-&gt;XFixesExpandRegion ($src, $dst, $left,$right,$top,$bottom)&quot;</dt> 
<dd>Set region $dst (an XID) to the rectangles of region $src, with each rectangle expanded by $left, $right, $top, $bottom many pixels in those respective directions. <p>Notice it doesn't matter how $src is expressed as rectangles, the effect is as if each individual pixel in $src was expanded and the union of the result taken.</p> </dd>
</dl> <h3>XFIXES version 4.0</h3>
<dl> 
<dt>&quot;$X-&gt;XFixesHideCursor ($window)&quot;</dt> 
 
<dt>&quot;$X-&gt;XFixesShowCursor ($window)&quot;</dt> 
<dd>Hide or show the mouse pointer cursor while it's in $window (an XID) or any subwindow of $window. <p>This hiding for each window is a per-client setting. If more than one client requests hiding then the cursor remains hidden until all of them &quot;show&quot; again. If a client disconnects or is killed then its hides are automatically undone.</p> </dd>
</dl> <h3>XFIXES version 5.0</h3>
<dl> 
<dt>&quot;$X-&gt;XFixesCreatePointerBarrier ($barrier, $drawable, $x1,$y1, $x2,$y2, $directions)&quot;</dt> 
 
<dt>&quot;$X-&gt;XFixesCreatePointerBarrier ($barrier, $drawable, $x1,$y1, $x2,$y2, $directions, $deviceid...)&quot;</dt> 
<dd>Create $barrier (a new XID) as a barrier object which prevents user mouse pointer movement across a line between points &quot;$x1,$y1&quot; and &quot;$x2,$y2&quot;. For example  <pre>    my $barrier = $X-&gt;new_rsrc;
    $X-&gt;XFixesCreatePointerBarrier ($barrier, $X-&gt;root,
                                    100,100, 100,500,
                                    0);
    </pre> <p>X,Y coordinates are screen coordinates on the screen of $drawable. The line must be horizontal or vertical, so either &quot;$x1==$x2&quot; or &quot;$y1==$y2&quot; (but not both). A horizontal barrier is across the top edge of the line pixels, a vertical barrier is along the left edge of the line pixels.</p> <p>$directions is an integer OR of the follow bits for which directions to allow some movement across the line. A value 0 means no movement across is allowed.</p>  <pre>    PositiveX    1
    PositiveY    2
    NegativeX    4
    NegativeY    8
    </pre> <p>For example on a horizontal line, value 8 would allow the pointer to move through the line in the negative Y direction (up the screen), and movement in the positive Y direction (down the screen) would still be forbidden.</p> <p>$directions can let the user move the mouse out of some sort of forbidden region but not go back in.</p> <p>Optional $deviceid arguments are X Input Extension 2.0 devices the barrier should apply to (see X11::Protocol::Ext::XInputExtension). With no arguments the barrier is just for the core protocol mouse pointer. Each argument can be</p>  <pre>    device ID                integer
    &quot;AllDevices&quot;             enum string, 0
    &quot;AllMasterDevices&quot;       enum string, 1
    </pre> <p>It's not necessary to &quot;$X-&gt;init_extension('XInputExtension')&quot; before using this barrier request.</p> <p>The user can move the mouse pointer to go around a barrier line but by putting lines together a region can be constructed keeping the pointer inside or outside, or even a maze to trick the user!</p> <p>Touchscreen pad input is not affected by barriers, and &quot;$X-&gt;WarpPointer()&quot; can still move the pointer anywhere.</p> <p>One intended use is when a Xinerama screen (see X11::Protocol::Ext::XINERAMA) is made from monitors of different pixel sizes so parts of the logical screen extent are off the edge of one of the smaller monitors. Barriers can prevent the user losing the mouse in one of those dead regions.</p> <p>For reference, some X.org server versions prior to some time around version 1.14 did not accept $deviceid arguments in the request and gave a &quot;Length&quot; error on attempting to pass them. Those servers might have given an &quot;Implementation&quot; error anyway (for barrier feature not yet implemented).</p> </dd> 
<dt>&quot;$X-&gt;XFixesDestroyPointerBarrier ($barrier)&quot;</dt> 
<dd>Destroy the given barrier (an XID).</dd>
</dl> <h2>EVENTS</h2>
<p>The following events have the usual fields</p>

<pre>    name             &quot;XFixes...&quot;
    synthetic        true if from a SendEvent
    code             integer opcode
    sequence_number  integer
</pre>
<dl> 
<dt>&quot;XFixesSelectionNotify&quot;</dt> 
<dd>This is sent to the client when selected by &quot;XFixesSelectSelectionInput&quot; above. It reports changes to the selection. The event-specific fields are  <pre>    subtype         enum string
    window          XID
    owner           XID of owner window, or &quot;None&quot;
    selection       atom integer
    time            integer, server timestamp
    selection_time  integer, server timestamp
    </pre> <p>&quot;subtype&quot; is one of</p>  <pre>    SetSelectionOwner
    SelectionWindowDestroy
    SelectionClientClose
    </pre> <p>&quot;time&quot; is when the event was generated, &quot;selection_time&quot; is when the selection was owned.</p> </dd> 
<dt>&quot;XFixesCursorNotify&quot;</dt> 
<dd>This is sent to the client when selected by XFixesSelectCursorInput() above. It reports when the currently displayed mouse pointer cursor has changed. It has the following event-specific fields,  <pre>    subtype         enum string, currently always &quot;DisplayCursor&quot;
    window          XID
    cursor_serial   integer
    time            integer, server timestamp
    cursor_name     atom or &quot;None&quot; (XFIXES 2.0 up)
    </pre> <p>&quot;subtype&quot; is &quot;DisplayCursor&quot; when the displayed cursor has changed. This is the only subtype currently.</p> <p>&quot;cursor_serial&quot; is a serial number as per XFixesGetCursorImage(). A client can use this to notice when the displayed cursor is something it has already fetched with XFixesGetCursorImage().</p> <p>&quot;cursor_name&quot; is the atom of the name given to the cursor by &quot;XFixesSetCursorName&quot;, or string &quot;None&quot; if no name. This field is new in XFIXES 2.0 and is present in the event unpack only if the server does XFIXES 2.0 or higher. For &quot;$X-&gt;pack_event()&quot;, &quot;cursor_name&quot; is optional and the field is set if given.</p> </dd>
</dl> <h2>ERRORS</h2>
<p>Error type &quot;Region&quot; is a bad $region resource XID in a request (XFIXES 2.0 up).</p> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::Ext::SHAPE, X11::Protocol::Ext::RENDER</p>
<p><i>/usr/share/doc/x11proto-fixes-dev/fixesproto.txt.gz</i></p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2016, 2017, 2019 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
