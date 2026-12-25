---
title: "X11::Protocol(3)"
name: "x11-protocol"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol/"
description: "X11::Protocol – Perl module for the X Window System Protocol, version 11"
---

<p>X11::Protocol – Perl module for the X Window System Protocol, version 11</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::Protocol;
  $x = X11::Protocol-&gt;new();
  $win = $x-&gt;new_rsrc;
  $x-&gt;CreateWindow($win, $x-&gt;root, 'InputOutput',
                   $x-&gt;root_depth, 'CopyFromParent',
                   ($x_coord, $y_coord), $width,
                   $height, $border_w);  
  ...</code></pre><h2>DESCRIPTION</h2>
<p>X11::Protocol is a client-side interface to the X11 Protocol (see X(1) for information about X11), allowing perl programs to display windows and graphics on X11 servers.</p>
<p>A full description of the protocol is beyond the scope of this documentation; for complete information, see the <i>X Window System Protocol, X Version 11</i>, available as Postscript or *roff source from &quot;ftp://ftp.x.org&quot;, or <i>Volume 0: X Protocol Reference Manual</i> of O'Reilly &amp; Associates's series of books about X (ISBN 1-56592-083-X, &quot;http://www.oreilly.com&quot;), which contains most of the same information.</p> <h2>DISCLAIMER</h2>
<p>``The protocol contains many management mechanisms that are not intended for normal applications. Not all mechanisms are needed to build a particular user interface. It is important to keep in mind that the protocol is intended to provide mechanism, not policy.'' -- Robert W. Scheifler</p> <h2>BASIC METHODS</h2> <h3>new</h3>
<pre>  $x = X11::Protocol-&gt;new();
  $x = X11::Protocol-&gt;new($display_name);
  $x = X11::Protocol-&gt;new($connection);
  $x = X11::Protocol-&gt;new($display_name, [$auth_type, $auth_data]);
  $x = X11::Protocol-&gt;new($connection, [$auth_type, $auth_data]);
</pre>
<p>Open a connection to a server. $display_name should be an X display name, of the form 'host:display_num.screen_num'; if no arguments are supplied, the contents of the DISPLAY environment variable are used. Alternatively, a pre-opened connection, of one of the X11::Protocol::Connection classes (see X11::Protocol::Connection, X11::Protocol::Connection::FileHandle, X11::Protocol::Connection::Socket, X11::Protocol::Connection::UNIXFH, X11::Protocol::Connection::INETFH, X11::Protocol::Connection::UNIXSocket, X11::Protocol::Connection::INETSocket) can be given. The authorization data is obtained using X11::Auth or the second argument. If the display is specified by $display_name, rather than $connection, a <b>choose_screen()</b> is also performed, defaulting to screen 0 if the '.screen_num' of the display name is not present. Returns the new protocol object.</p> <h3>new_rsrc</h3>
<pre>  $x-&gt;new_rsrc;
</pre>
<p>Returns a new resource identifier. A unique resource ID is required for every object that the server creates on behalf of the client: windows, fonts, cursors, etc. (IDs are chosen by the client instead of the server for efficiency -- the client doesn't have to wait for the server to acknowledge the creation before starting to use the object).</p>
<p>Note that the total number of available resource IDs, while large, is finite. Beginning from the establishment of a connection, resource IDs are allocated sequentially from a range whose size is server dependent (commonly 2**21, about 2 million). If this limit is reached and the server does not support the XC_MISC extension, subsequent calls to new_rsrc will croak. If the server does support this extension, the module will attempt to request a new range of free IDs from the server. This should allow the program to continue, but it is an imperfect solution, as over time the set of available IDs may fragment, requiring increasingly frequent round-trip range requests from the server. For long-running programs, the best approach may be to keep track of free IDs as resources are destroyed. In the current version, however, no special support is provided for this.</p> <h3>handle_input</h3>
<pre>  $x-&gt;handle_input;
</pre>
<p>Get one chunk of information from the server, and do something with it. If it's an error, handle it using the protocol object's handler ('error_handler' -- default is kill the program with an explanatory message). If it's an event, pass it to the chosen event handler, or put it in a queue if the handler is 'queue'. If it's a reply to a request, save using the object's 'replies' hash for further processing.</p> <h3>atom_name</h3>
<pre>  $name = $x-&gt;atom_name($atom);
</pre>
<p>Return the string corresponding to the atom $atom. This is similar to the GetAtomName request, but caches the result for efficiency.</p> <h3>atom</h3>
<pre>  $atom = $x-&gt;atom($name);
</pre>
<p>The inverse operation; Return the (numeric) atom corresponding to $name. This is similar to the InternAtom request, but caches the result.</p> <h3>choose_screen</h3>
<pre>  $x-&gt;choose_screen($screen_num);
</pre>
<p>Indicate that you prefer to use a particular screen of the display. Per-screen information, such as 'root', 'width_in_pixels', and 'white_pixel' will be made available as</p>

<pre>  $x-&gt;{'root'}
</pre>
<p>instead of</p>

<pre>  $x-&gt;{'screens'}[$screen_num]{'root'}
</pre> <h2>SYMBOLIC CONSTANTS</h2>
<p>Generally, symbolic constants used by the protocol, like 'CopyFromParent' or 'PieSlice' are passed to methods as strings, and converted into numbers by the module. Their names are the same as those in the protocol specification, including capitalization, but with hyphens ('-') changed to underscores ('_') to look more perl-ish. If you want to do the conversion yourself for some reason, the following methods are available:</p> <h3>num</h3>
<pre>  $num = $x-&gt;num($type, $str)
</pre>
<p>Given a string representing a constant and a string specifying what type of constant it is, return the corresponding number. $type should be a name like 'VisualClass' or 'GCLineStyle'. If the name is not recognized, it is returned intact.</p> <h3>interp</h3>
<pre>  $name = $x-&gt;interp($type, $num)
</pre>
<p>The inverse operation; given a number and string specifying its type, return a string representing the constant.</p>
<p>You can disable <b>interp()</b> and the module's internal interpretation of numbers by setting $x-&gt;{'do_interp'} to zero. Of course, this isn't very useful, unless you have you own definitions for all the constants.</p>
<p>Here is a list of available constant types:</p>

<pre>  AccessMode, AllowEventsMode, AutoRepeatMode, BackingStore,
  BitGravity, Bool, ChangePropertyMode, CirculateDirection,
  CirculatePlace, Class, ClipRectangleOrdering, CloseDownMode,
  ColormapNotifyState, CoordinateMode, CrossingNotifyDetail,
  CrossingNotifyMode, DeviceEvent, DrawDirection, Error, EventMask,
  Events, FocusDetail, FocusMode, GCArcMode, GCCapStyle, GCFillRule,
  GCFillStyle, GCFunction, GCJoinStyle, GCLineStyle, GCSubwindowMode,
  GrabStatus, HostChangeMode, HostFamily, ImageFormat,
  InputFocusRevertTo, KeyMask, LedMode, MapState, MappingChangeStatus,
  MappingNotifyRequest, PointerEvent, PolyShape, PropertyNotifyState,
  Request, ScreenSaver, ScreenSaverAction, Significance, SizeClass,
  StackMode, SyncMode, VisibilityState, VisualClass, WinGravity
</pre> <h2>SERVER INFORMATION</h2>
<p>At connection time, the server sends a large amount of information about itself to the client. This information is stored in the protocol object for future reference. It can be read directly, like</p>

<pre>  $x-&gt;{'release_number'}
</pre>
<p>or, for object oriented True Believers, using a method:</p>

<pre>  $x-&gt;release_number
</pre>
<p>The method method also has a one argument form for setting variables, but it isn't really useful for some of the more complex structures.</p>
<p>Here is an example of what the object's information might look like:</p>

<pre>  'connection' =&gt; X11::Connection::UNIXSocket(0x814526fd),
  'byte_order' =&gt; 'l',
  'protocol_major_version' =&gt; 11,
  'protocol_minor_version' =&gt; 0,
  'authorization_protocol_name' =&gt; 'MIT-MAGIC-COOKIE-1',
  'release_number' =&gt; 3110,
  'resource_id_base' =&gt; 0x1c000002,
  'motion_buffer_size' =&gt; 0,
  'maximum_request_length' =&gt; 65535, # units of 4 bytes
  'image_byte_order' =&gt; 'LeastSiginificant',
  'bitmap_bit_order' =&gt; 'LeastSiginificant',
  'bitmap_scanline_unit' =&gt; 32,
  'bitmap_scanline_pad' =&gt; 32,
  'min_keycode' =&gt; 8,
  'max_keycode' =&gt; 134,
  'vendor' =&gt; 'The XFree86 Project, Inc',
  'pixmap_formats' =&gt; {1 =&gt; {'bits_per_pixel' =&gt; 1,
                             'scanline_pad' =&gt; 32},
                       8 =&gt; {'bits_per_pixel' =&gt; 8,
                             'scanline_pad' =&gt; 32}},
  'screens' =&gt; [{'root' =&gt; 43, 'width_in_pixels' =&gt; 800,
                 'height_in_pixels' =&gt; 600,
                 'width_in_millimeters' =&gt; 271,
                 'height_in_millimeters' =&gt; 203,
                 'root_depth' =&gt; 8,
                 'root_visual' =&gt; 34,
                 'default_colormap' =&gt; 33,
                 'white_pixel' =&gt; 0, 'black_pixel' =&gt; 1,
                 'min_installed_maps' =&gt; 1,
                 'max_installed_maps' =&gt; 1,
                 'backing_stores' =&gt; 'Always',
                 'save_unders' =&gt; 1,
                 'current_input_masks' =&gt; 0x58003d,
                 'allowed_depths' =&gt;
                    [{'depth' =&gt; 1, 'visuals' =&gt; []},
                     {'depth' =&gt; 8, 'visuals' =&gt; [
                        {'visual_id' =&gt; 34, 'blue_mask' =&gt; 0,
                         'green_mask' =&gt; 0, 'red_mask' =&gt; 0, 
                         'class' =&gt; 'PseudoColor',
                         'bits_per_rgb_value' =&gt; 6,
                         'colormap_entries' =&gt; 256},
                        {'visual_id' =&gt; 35, 'blue_mask' =&gt; 0xc0,
                         'green_mask' =&gt; 0x38, 'red_mask' =&gt; 0x7, 
                         'class' =&gt; 'DirectColor',
                         'bits_per_rgb_value' =&gt; 6,
                         'colormap_entries' =&gt; 8}, ...]}]],
  'visuals' =&gt; {34 =&gt; {'depth' =&gt; 8, 'class' =&gt; 'PseudoColor',
                       'red_mask' =&gt; 0, 'green_mask' =&gt; 0,
                       'blue_mask'=&gt; 0, 'bits_per_rgb_value' =&gt; 6,
                       'colormap_entries' =&gt; 256},
                35 =&gt; {'depth' =&gt; 8, 'class' =&gt; 'DirectColor',
                       'red_mask' =&gt; 0x7, 'green_mask' =&gt; 0x38,
                       'blue_mask'=&gt; 0xc0, 'bits_per_rgb_value' =&gt; 6,
                       'colormap_entries' =&gt; 8}, ...}
  'error_handler' =&gt; &amp;\X11::Protocol::default_error_handler,
  'event_handler' =&gt; sub {},
  'do_interp' =&gt; 1
</pre> <h2>REQUESTS</h2> <h3>request</h3>
<pre>  $x-&gt;request('CreateWindow', ...);
  $x-&gt;req('CreateWindow', ...);
  $x-&gt;CreateWindow(...);
</pre>
<p>Send a protocol request to the server, and get the reply, if any. For names of and information about individual requests, see below and/or the protocol reference manual.</p> <h3>robust_req</h3>
<pre>  $x-&gt;robust_req('CreateWindow', ...);
</pre>
<p>Like <b>request()</b>, but if the server returns an error, return the error information rather than calling the error handler (which by default just croaks). If the request succeeds, returns an array reference containing whatever <b>request()</b> would have. Otherwise, returns the error type, the major and minor opcodes of the failed request, and the extra error information, if any. Note that even if the request normally wouldn't have a reply, this method still has to wait for a round-trip time to see whether an error occurred. If you're concerned about performance, you should design your error handling to be asynchronous.</p> <h3>add_reply</h3>
<pre>  $x-&gt;add_reply($sequence_num, \$var);
</pre>
<p>Add a stub for an expected reply to the object's 'replies' hash. When a reply numbered $sequence_num comes, it will be stored in $var.</p> <h3>delete_reply</h3>
<pre>  $x-&gt;delete_reply($sequence_num);
</pre>
<p>Delete the entry in 'replies' for the specified reply. (This should be done after the reply is received).</p> <h3>send</h3>
<pre>  $x-&gt;send('CreateWindow', ...);
</pre>
<p>Send a request, but do not wait for a reply. You must handle the reply, if any, yourself, using <b>add_reply()</b>, <b>handle_input()</b>, <b>delete_reply()</b>, and <b>unpack_reply()</b>, generally in that order.</p> <h3>unpack_reply</h3>
<pre>  $x-&gt;unpack_reply('GetWindowAttributes', $data);
</pre>
<p>Interpret the raw reply data $data, according to the reply format for the named request. Returns data in the same format as &quot;request($request_name, ...)&quot;.</p>
<p>This section includes only a short calling summary for each request; for full descriptions, see the protocol standard. Argument order is usually the same as listed in the spec, but you generally don't have to pass lengths of strings or arrays, since perl keeps track. Symbolic constants are generally passed as strings. Most replies are returned as lists, but when there are many values, a hash is used. Lists usually come last; when there is more than one, each is passed by reference. In lists of multi-part structures, each element is a list ref. Parenthesis are inserted in arg lists for clarity, but are optional. Requests are listed in order by major opcode, so related requests are usually close together. Replies follow the '=&gt;'.</p>

<pre>  $x-&gt;CreateWindow($wid, $parent, $class, $depth, $visual, ($x, $y),
                   $width, $height, $border_width,
                   'attribute' =&gt; $value, ...)
  $x-&gt;ChangeWindowAttributes($window, 'attribute' =&gt; $value, ...)
  $x-&gt;GetWindowAttributes($window)
  =&gt;
  ('backing_store' =&gt; $backing_store, ...)
</pre>
<p>This is an example of a return value that is meant to be assigned to a hash.</p>

<pre>  $x-&gt;DestroyWindow($win)
  $x-&gt;DestroySubwindows($win)
  $x-&gt;ChangeSaveSet($window, $mode)
  $x-&gt;ReparentWindow($win, $parent, ($x, $y))
  $x-&gt;MapWindow($win)
  $x-&gt;MapSubwindows($win)
  $x-&gt;UnmapWindow($win)
  $x-&gt;UnmapSubwindows($win)
  $x-&gt;ConfigureWindow($win, 'attribute' =&gt; $value, ...)
  $x-&gt;CirculateWindow($win, $direction)
</pre>
<p>Note that this request actually circulates the subwindows of $win, not the window itself.</p>

<pre>  $x-&gt;GetGeometry($drawable)
  =&gt;
  ('root' =&gt; $root, ...)
  $x-&gt;QueryTree($win)
  =&gt;
  ($root, $parent, @kids)
  $x-&gt;InternAtom($name, $only_if_exists)
  =&gt;
  $atom
  $x-&gt;GetAtomName($atom)
  =&gt;
  $name
  $x-&gt;ChangeProperty($window, $property, $type, $format, $mode, $data)
  $x-&gt;DeleteProperty($win, $atom)
  $x-&gt;GetProperty($window, $property, $type, $offset, $length, $delete)
  =&gt;
  ($value, $type, $format, $bytes_after)
</pre>
<p>Notice that the value comes first, so you can easily ignore the rest.</p>

<pre>  $x-&gt;ListProperties($window)
  =&gt;
  (@atoms)
  $x-&gt;SetSelectionOwner($selection, $owner, $time)
  $x-&gt;GetSelectionOwner($selection)
  =&gt;
  $owner
  $x-&gt;ConvertSelection($selection, $target, $property, $requestor, $time)
  $x-&gt;SendEvent($destination, $propagate, $event_mask, $event)
</pre>
<p>The $event argument should be the result of a <b>pack_event()</b> (see &quot;EVENTS&quot;)</p>

<pre>  $x-&gt;GrabPointer($grab_window, $owner_events, $event_mask,
                  $pointer_mode, $keyboard_mode, $confine_to,
                  $cursor, $time)
  =&gt;
  $status
  $x-&gt;UngrabPointer($time)
  $x-&gt;GrabButton($modifiers, $button, $grab_window, $owner_events,
                 $event_mask, $pointer_mode, $keyboard_mode,
                 $confine_to, $cursor)
  $x-&gt;UngrabButton($modifiers, $button, $grab_window)
  $x-&gt;ChangeActivePointerGrab($event_mask, $cursor, $time)
  $x-&gt;GrabKeyboard($grab_window, $owner_events, $pointer_mode,
                   $keyboard_mode, $time)
  =&gt;
  $status
  $x-&gt;UngrabKeyboard($time)
  $x-&gt;GrabKey($key, $modifiers, $grab_window, $owner_events,
              $pointer_mode, $keyboard_mode)
  $x-&gt;UngrabKey($key, $modifiers, $grab_window)
  $x-&gt;AllowEvents($mode, $time)
  $x-&gt;GrabServer
  $x-&gt;UngrabServer
  $x-&gt;QueryPointer($window)
  =&gt;
  ('root' =&gt; $root, ...)
  $x-&gt;GetMotionEvents($start, $stop, $window)
  =&gt;
  ([$time, ($x, $y)], [$time, ($x, $y)], ...)
  $x-&gt;TranslateCoordinates($src_window, $dst_window, $src_x, $src_y)
  =&gt;
  ($same_screen, $child, $dst_x, $dst_y)
  $x-&gt;WarpPointer($src_window, $dst_window, $src_x, $src_y, $src_width,
                  $src_height, $dst_x, $dst_y)
  $x-&gt;SetInputFocus($focus, $revert_to, $time)
  $x-&gt;GetInputFocus
  =&gt;
  ($focus, $revert_to)
  $x-&gt;QueryKeymap
  =&gt;
  $keys
</pre>
<p>$keys is a bit vector, so you should use <b>vec()</b> to read it.</p>

<pre>  $x-&gt;OpenFont($fid, $name)
  $x-&gt;CloseFont($font)
  $x-&gt;QueryFont($font)
  =&gt;
  ('min_char_or_byte2' =&gt; $min_char_or_byte2,
   ..., 
   'min_bounds' =&gt;
   [$left_side_bearing, $right_side_bearing, $character_width, $ascent,
    $descent, $attributes],
   ...,
   'char_infos' =&gt;
   [[$left_side_bearing, $right_side_bearing, $character_width, $ascent,
     $descent, $attributes], 
    ...], 
   'properties' =&gt; {$prop =&gt; $value, ...}
   )
  $x-&gt;QueryTextExtents($font, $string)
  =&gt;
  ('draw_direction' =&gt; $draw_direction, ...)
  $x-&gt;ListFonts($pattern, $max_names)
  =&gt;
  @names
  $x-&gt;ListFontsWithInfo($pattern, $max_names)
  =&gt;
  ({'name' =&gt; $name, ...}, {'name' =&gt; $name, ...}, ...)
</pre>
<p>The information in each hash is the same as the the information returned by QueryFont, but without per-character size information. This request is special in that it is the only request that can have more than one reply. This means you should probably only use <b>request()</b> with it, not <b>send()</b>, as the reply counting is complicated. Luckily, you never need this request anyway, as its function is completely duplicated by other requests.</p>

<pre>  $x-&gt;SetFontPath(@strings)
  $x-&gt;GetFontPath
  =&gt;
  @strings
  $x-&gt;CreatePixmap($pixmap, $drawable, $depth, $width, $height)
  $x-&gt;FreePixmap($pixmap)
  $x-&gt;CreateGC($cid, $drawable, 'attribute' =&gt; $value, ...)
  $x-&gt;ChangeGC($gc, 'attribute' =&gt; $value, ...)
  $x-&gt;CopyGC($src, $dest, 'attribute', 'attribute', ...)
  $x-&gt;SetDashes($gc, $dash_offset, (@dashes))
  $x-&gt;SetClipRectangles($gc, ($clip_x_origin, $clip_y_origin),
                        $ordering, [$x, $y, $width, $height], ...)
  $x-&gt;ClearArea($window, ($x, $y), $width, $height, $exposures)
  $x-&gt;CopyArea($src_drawable, $dst_drawable, $gc, ($src_x, $src_y),
               $width, $height, ($dst_x, $dst_y))
  $x-&gt;CopyPlane($src_drawable, $dst_drawable, $gc, ($src_x, $src_y),
                $width, $height, ($dst_x, $dst_y), $bit_plane)
  $x-&gt;PolyPoint($drawable, $gc, $coordinate_mode,
                ($x, $y), ($x, $y), ...)
  $x-&gt;PolyLine($drawable, $gc, $coordinate_mode,
               ($x, $y), ($x, $y), ...)
  $x-&gt;PolySegment($drawable, $gc, ($x, $y) =&gt; ($x, $y),
                  ($x, $y) =&gt; ($x, $y), ...)
  $x-&gt;PolyRectangle($drawable, $gc,
                    [($x, $y), $width, $height], ...)
  $x-&gt;PolyArc($drawable, $gc,
              [($x, $y), $width, $height, $angle1, $angle2], ...)
  $x-&gt;FillPoly($drawable, $gc, $shape, $coordinate_mode,
               ($x, $y), ...)
  $x-&gt;PolyFillRectangle($drawable, $gc,
                        [($x, $y), $width, $height], ...)
  $x-&gt;PolyFillArc($drawable, $gc,
                  [($x, $y), $width, $height, $angle1, $angle2], ...)
  $x-&gt;PutImage($drawable, $gc, $depth, $width, $height,
               ($dst_x, $dst_y), $left_pad, $format, $data)
</pre>
<p>Currently, the module has no code to handle the various bitmap formats that the server might specify. Therefore, this request will not work portably without a lot of work.</p>

<pre>  $x-&gt;GetImage($drawable, ($x, $y), $width, $height, $plane_mask,
               $format)
  $x-&gt;PolyText8($drawable, $gc, ($x, $y),
                ($font OR [$delta, $string]), ...)
  $x-&gt;PolyText16($drawable, $gc, ($x, $y),
                 ($font OR [$delta, $string]), ...)
  $x-&gt;ImageText8($drawable, $gc, ($x, $y), $string)
  $x-&gt;ImageText16($drawable, $gc, ($x, $y), $string)
  $x-&gt;CreateColormap($mid, $visual, $window, $alloc)
  $x-&gt;FreeColormap($cmap)
  $x-&gt;CopyColormapAndFree($mid, $src_cmap)
  $x-&gt;InstallColormap($cmap)
  $x-&gt;UninstallColormap($cmap)
  $x-&gt;ListInstalledColormaps($window)
  =&gt;
  @cmaps
  $x-&gt;AllocColor($cmap, ($red, $green, $blue))
  =&gt;
  ($pixel, ($red, $green, $blue))
  $x-&gt;AllocNamedColor($cmap, $name)
  =&gt;
  ($pixel, ($exact_red, $exact_green, $exact_blue),
   ($visual_red, $visual_green, $visual_blue))
  $x-&gt;AllocColorCells($cmap, $colors, $planes, $contiguous)
  =&gt;
  ([@pixels], [@masks])
  $x-&gt;AllocColorPlanes($cmap, $colors, ($reds, $greens, $blues),
                       $contiguous)
  =&gt;
  (($red_mask, $green_mask, $blue_mask), @pixels)
  $x-&gt;FreeColors($cmap, $plane_mask, @pixels)
  $x-&gt;StoreColors($cmap, [$pixel, $red, $green, $blue, $do_mask], ...)
</pre>
<p>The 1, 2, and 4 bits in $do_mask are do-red, do-green, and do-blue. $do_mask can be omitted, defaulting to 7, the usual case -- change the whole color.</p>

<pre>  $x-&gt;StoreNamedColor($cmap, $pixel, $name, $do_mask)
</pre>
<p>$do_mask has the same interpretation as above, but is mandatory.</p>

<pre>  $x-&gt;QueryColors($cmap, @pixels)
  =&gt;
  ([$red, $green, $blue], ...)
  $x-&gt;LookupColor($cmap, $name)
  =&gt;
  (($exact_red, $exact_green, $exact_blue),
   ($visual_red, $visual_green, $visual_blue)) 
  $x-&gt;CreateCursor($cid, $source, $mask,
                   ($fore_red, $fore_green, $fore_blue),
                   ($back_red, $back_green, $back_blue),
                   ($x, $y))
  $x-&gt;CreateGlyphCursor($cid, $source_font, $mask_font,
                        $source_char, $mask_char,
                        ($fore_red, $fore_green, $fore_blue),
                        ($back_red, $back_green, $back_blue))
                        
  $x-&gt;FreeCursor($cursor)
  $x-&gt;RecolorCursor($cursor, ($fore_red, $fore_green, $fore_blue),
                    ($back_red, $back_green, $back_blue))
  $x-&gt;QueryBestSize($class, $drawable, $width, $height)
  =&gt;
  ($width, $height)
  $x-&gt;QueryExtension($name)
  =&gt;
  ($major_opcode, $first_event, $first_error)
</pre>
<p>If the extension is not present, an empty list is returned.</p>

<pre>  $x-&gt;ListExtensions
  =&gt;
  (@names)
  $x-&gt;ChangeKeyboardMapping($first_keycode, $keysysms_per_keycode,
                            @keysyms)
  $x-&gt;GetKeyboardMapping($first_keycode, $count)
  =&gt;
  ($keysysms_per_keycode, [$keysym, ...], [$keysym, ...], ...)
  $x-&gt;ChangeKeyboardControl('attribute' =&gt; $value, ...)
  $x-&gt;GetKeyboardControl
  =&gt;
  ('global_auto_repeat' =&gt; $global_auto_repeat, ...)
  $x-&gt;Bell($percent)
  $x-&gt;ChangePointerControl($do_acceleration, $do_threshold,
                           $acceleration_numerator,
                           $acceleration_denominator, $threshold)
  $x-&gt;GetPointerControl
  =&gt;
  ($acceleration_numerator, $acceleration_denominator, $threshold)
  $x-&gt;SetScreenSaver($timeout, $interval, $prefer_blanking,
                     $allow_exposures)
  $x-&gt;GetScreenSaver
  =&gt;
  ($timeout, $interval, $prefer_blanking, $allow_exposures)
  $x-&gt;ChangeHosts($mode, $host_family, $host_address) 
  $x-&gt;ListHosts
  =&gt;
  ($mode, [$family, $host], ...)
  $x-&gt;SetAccessControl($mode)
  $x-&gt;SetCloseDownMode($mode)
  $x-&gt;KillClient($resource)
  $x-&gt;RotateProperties($win, $delta, @props)
  $x-&gt;ForceScreenSaver($mode)
  $x-&gt;SetPointerMapping(@map)
  =&gt;
  $status
  $x-&gt;GetPointerMapping
  =&gt;
  @map
  $x-&gt;SetModifierMapping(@keycodes)
  =&gt;
  $status
  $x-&gt;GetModiferMapping
  =&gt;
  @keycodes
  $x-&gt;NoOperation($length)
</pre>
<p>$length specifies the length of the entire useless request, in four byte units, and is optional.</p> <h2>EVENTS</h2>
<p>To receive events, first set the 'event_mask' attribute on a window to indicate what types of events you desire (see &quot;pack_event_mask&quot;). Then, set the protocol object's 'event_handler' to a subroutine reference that will handle the events. Alternatively, set 'event_handler' to 'queue', and retrieve events using <b>dequeue_event()</b> or <b>next_event()</b>. In both cases, events are returned as a hash. For instance, a typical MotionNotify event might look like this:</p>

<pre>  %event = ('name' =&gt; 'MotionNotify', 'sequence_number' =&gt; 12,
            'state' =&gt; 0, 'event' =&gt; 58720256, 'root' =&gt; 43,
            'child' =&gt; None, 'same_screen' =&gt; 1, 'time' =&gt; 966080746,
            'detail' =&gt; 'Normal', 'event_x' =&gt; 10, 'event_y' =&gt; 3,
            'code' =&gt; 6, 'root_x' =&gt; 319, 'root_y' =&gt; 235)
</pre> <h3>pack_event_mask</h3>
<pre>  $mask = $x-&gt;pack_event_mask('ButtonPress', 'KeyPress', 'Exposure');
</pre>
<p>Make an event mask (suitable as the 'event_mask' of a window) from a list of strings specifying event types.</p> <h3>unpack_event_mask</h3>
<pre>  @event_types = $x-&gt;unpack_event_mask($mask);
</pre>
<p>The inverse operation; convert an event mask obtained from the server into a list of names of event categories.</p> <h3>dequeue_event</h3>
<pre>  %event = $x-&gt;dequeue_event;
</pre>
<p>If there is an event waiting in the queue, return it.</p> <h3>next_event</h3>
<pre>  %event = $x-&gt;next_event;
</pre>
<p>Like Xlib's <b>XNextEvent()</b>, this function is equivalent to</p>

<pre>  $x-&gt;handle_input until %event = dequeue_event;
</pre> <h3>pack_event</h3>
<pre>  $data = $x-&gt;pack_event(%event);
</pre>
<p>Given an event in hash form, pack it into a string. This is only useful as an argument to <b>SendEvent()</b>.</p> <h3>unpack_event</h3>
<pre>  %event = $x-&gt;unpack_event($data);
</pre>
<p>The inverse operation; given the raw data for an event (32 bytes), unpack it into hash form. Normally, this is done automatically.</p> <h2>EXTENSIONS</h2>
<p>Protocol extensions add new requests, event types, and error types to the protocol. Support for them is compartmentalized in modules in the X11::Protocol::Ext:: hierarchy. For an example, see X11::Protocol::Ext::SHAPE. You can tell if the module has loaded an extension by looking at</p>

<pre>  $x-&gt;{'ext'}{$extension_name}
</pre>
<p>If the extension has been initialized, this value will be an array reference, [$major_request_number, $first_event_number, $first_error_number, $obj], where $obj is an object containing information private to the extension.</p> <h3>init_extension</h3>
<pre>  $x-&gt;init_extension($name);
</pre>
<p>Initialize an extension: query the server to find the extension's request number, then load the corresponding module. Returns 0 if the server does not support the named extension, or if no module to interface with it exists.</p> <h3>init_extensions</h3>
<pre>  $x-&gt;init_extensions;
</pre>
<p>Initialize protocol extensions. This does a ListExtensions request, then calls <b>init_extension()</b> for each extension that the server supports.</p> <h2>WRITING EXTENSIONS</h2>
<p>Internally, the X11::Protocol module is table driven. All an extension has to do is to add new add entries to the protocol object's tables. An extension module should &quot;use X11::Protocol&quot;, and should define an <b>new()</b> method</p>

<pre>  X11::Protocol::Ext::NAME
    -&gt;new($x, $request_num, $event_num, $error_num)
</pre>
<p>where $x is the protocol object and $request_num, $event_num and $error_num are the values returned by <b>QueryExtension()</b>.</p>
<p>The <b>new()</b> method should add new types of constant like</p>

<pre>  $x-&gt;{'ext_const'}{'ConstantType'} = ['Constant', 'Constant', ...]
</pre>
<p>and set up the corresponding name to number translation hashes like</p>

<pre>  $x-&gt;{'ext_const_num'}{'ConstantType'} =
    {make_num_hash($x-&gt;{'ext_const'}{'ConstantType'})}
</pre>
<p>Event names go in</p>

<pre>  $x-&gt;{'ext_const'}{'Events'}[$event_number]
</pre>
<p>while specifications for event contents go in</p>

<pre>  $x-&gt;{'ext_event'}[$event_number]
</pre>
<p>each element of which is either &quot;[\&amp;unpack_sub, \&amp;pack_sub]&quot; or &quot;[$pack_format, $field, $field, ...]&quot;, where each $field is 'name', &quot;['name', 'const_type']&quot;, or &quot;['name', ['special_name_for_zero', 'special_name_for_one']]&quot;, where 'special_name_for_one' is optional.</p>
<p>Finally,</p>

<pre>  $x-&gt;{'ext_request'}{$major_request_number}
</pre>
<p>should be an array of arrays, with each array either &quot;[$name, \&amp;packit]&quot; or &quot;[$name, \&amp;packit, \&amp;unpackit]&quot;, and</p>

<pre>  $x-&gt;{'ext_request_num'}{$request_name}
</pre>
<p>should be initialized with &quot;[$minor_num, $major_num]&quot; for each request the extension defines. For examples of code that does all of this, look at X11::Protocol::Ext::SHAPE.</p>
<p>X11::Protocol exports several functions that might be useful in extensions (note that these are <i>not</i> methods).</p> <h3>padding</h3>
<pre>  $p = padding $x;
</pre>
<p>Given an integer, compute the number need to round it up to a multiple of 4. For instance, padding(5) is 3.</p> <h3>pad</h3>
<pre>  $p = pad $str;
</pre>
<p>Given a string, return the number of extra bytes needed to make a multiple of 4. Equivalent to &quot;padding(length($str))&quot;.</p> <h3>padded</h3>
<pre>  $data = pack(padded($str), $str);
</pre>
<p>Return a format string, suitable for <b>pack()</b>, for a string padded to a multiple of 4 bytes. For instance, &quot;pack(padded('Hello'), 'Hello')&quot; gives &quot;Hello\0\0\0&quot;.</p> <h3>hexi</h3>
<pre>  $str = hexi $n;
</pre>
<p>Format a number in hexidecimal, and add a &quot;0x&quot; to the front.</p> <h3>make_num_hash</h3>
<pre>  %hash = make_num_hash(['A', 'B', 'C']);
</pre>
<p>Given a reference to a list of strings, return a hash mapping the strings onto numbers representing their position in the list, as used by &quot;$x-&gt;{'ext_const_num'}&quot;.</p> <h2>BUGS</h2>
<p>This module is too big (~2500 lines), too slow (10 sec to load on a slow machine), too inefficient (request args are copied several times), and takes up too much memory (3000K for basicwin).</p>
<p>If you have more than 65535 replies outstanding at once, sequence numbers can collide.</p>
<p>The protocol is too complex.</p> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;SMCCAM@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X(1), X11::Keysyms, X11::Protocol::Ext::SHAPE, X11::Protocol::Ext::BIG_REQUESTS, X11::Protocol::Ext::XC_MISC, X11::Protocol::Ext::DPMS, X11::Protocol::Ext::XFree86_Misc, X11::Auth, <i>X Window System Protocol (X Version 11)</i>, <i>Inter-Client Communications Conventions Manual</i>, <i>X Logical Font Description Conventions</i>.</p>
