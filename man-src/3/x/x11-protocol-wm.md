---
title: "X11::Protocol::WM(3)"
name: "x11-protocol-wm"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-wm/"
description: "X11::Protocol::WM – window manager things for client programs"
---

<p>X11::Protocol::WM -- window manager things for client programs</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol::WM;</code></pre><h2>DESCRIPTION</h2>
<p>This is some window manager related functions for use by client programs, as per the &quot;Inter-Client Communication Conventions Manual&quot; and some of the Net-WM &quot;Extended Window Manager Hints&quot;.</p>

<p><i>/usr/share/doc/xorg-docs/icccm/icccm.txt.gz</i></p><p>&lt;http://www.freedesktop.org/wiki/Specifications/wm-spec&gt;</p> <h3>Usual Properties</h3>
<p>Every toplevel client window should usually</p>
<ul> <li>set_wm_class() to identify itself to other programs (see &quot;WM_CLASS&quot; below).</li> <li>set_wm_name() and set_wm_icon_name() for user-visible window name (see &quot;WM_NAME, WM_ICON_NAME&quot; below).</li> <li>set_wm_client_machine_from_syshostname() and set_net_wm_pid() for the running process (see &quot;WM_CLIENT_MACHINE&quot; and &quot;_NET_WM_PID&quot; below).</li>
</ul>
<p>Then optionally,</p>
<ul> <li>If you have an icon then set_wm_hints() with a bitmap or a window (see &quot;WM_HINTS&quot; below).</li> <li>If the user gave an initial size or position on the command line then set_wm_normal_hints(). The same if the program has min/max sizes or aspect ratio desired (see &quot;WM_NORMAL_HINTS&quot; below).</li> <li>If a command to re-run the program can be constructed then set_wm_command(), and preferably keep that up-to-date with changes such as currently open file etc (see &quot;WM_COMMAND&quot; below).</li>
</ul> <h2>FUNCTIONS</h2> <h3>Text Properties</h3>
<p>Property functions taking text strings such as set_wm_name() accept either byte strings or wide char strings (Perl 5.8 up). Byte strings are presumed to be Latin-1 and set as &quot;STRING&quot; type in properties. Wide char strings are stored as &quot;STRING&quot; if entirely Latin-1, or encoded to &quot;COMPOUND_TEXT&quot; for other chars (see Encode::X11).</p>
<p>In the future perhaps the string functions could accept some sort of compound text object to represent segments of various encodings to become &quot;COMPOUND_TEXT&quot;, together with manipulations for such content etc. If text is bytes in one of the ICCCM encodings then it might save work to represent it directly as &quot;COMPOUND_TEXT&quot; segments rather than going to wide chars and back again.</p>
<dl> 
<dt>&quot;set_text_property ($X, $window, $prop, $str)&quot;</dt> 
<dd>Set the given $prop (integer atom) property on $window (integer XID) using either &quot;STRING&quot; or &quot;COMPOUND_TEXT&quot; as described above. If $str is &quot;undef&quot; then $prop is deleted. <p>$str is limited to &quot;$X-&gt;maximum_request_length()&quot;. In theory longer strings can be stored by piecewise, but there's no attempt to do that here. The maximum request limit is at least 16384 bytes and the server may allow more, possibly much more.</p> </dd>
</dl> <h3>WM_CLASS</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_wm_class ($X, $window, $instance, $class)&quot;</dt> 
<dd>Set the &quot;WM_CLASS&quot; property on $window (an XID). <p>This property may be used by the window manager to lookup settings and preferences for the program through the X Resource system (see &quot;RESOURCES&quot; in <a href="/docs/linux/man/7-x/">X</a>(7)) or similar.</p> <p>Usually the instance name is the program command such as &quot;xterm&quot; and the class name something like &quot;XTerm&quot;. Some programs have command line options to set the class and/or instance so the user can have different window manager settings applied to a particular running copy of a program.</p>  <pre>    X11::Protocol::WM::set_wm_class ($X, $window,
                                     &quot;myprog&quot;, &quot;MyProg&quot;);
    </pre> <p>$instance and $class must be ASCII or Latin-1 only. Wide-char strings which are Latin-1 are converted as necessary.</p> </dd>
</dl> <h3>WM_CLIENT_MACHINE</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_wm_client_machine ($X, $window, $hostname)&quot;</dt> 
<dd>Set the &quot;WM_CLIENT_MACHINE&quot; property on $window to $hostname (a string). <p>$hostname should be the name of the client machine as seen from the server. If $hostname is &quot;undef&quot; then the property is deleted.</p> <p>Usually a machine name is ASCII-only, but anything per &quot;Text Properties&quot; above is accepted.</p> </dd> 
<dt>&quot;X11::Protocol::WM::set_wm_client_machine_from_syshostname ($X, $window)&quot;</dt> 
<dd>Set the &quot;WM_CLIENT_MACHINE&quot; property on $window using the Sys::Hostname module. <p>If &quot;Sys::Hostname&quot; can't determine a hostname by its various gambits then currently the property is deleted. Would it be better to leave it unchanged, or return a flag to say if set?</p> <p>Some of the &quot;Sys::Hostname&quot; cases might return &quot;localhost&quot;. That's put through unchanged, on the assumption that it would be when there's no networking beyond the local host so client and server are on the same machine and name &quot;localhost&quot; suffices.</p> </dd>
</dl> <h3>WM_COMMAND</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_wm_command ($X, $window, $command, $arg...)&quot;</dt> 
<dd>Set the &quot;WM_COMMAND&quot; property on $window (an XID). <p>This should be a program name and argument strings which will restart the client. $command is the program name, followed by any argument strings.</p>  <pre>    X11::Protocol::WM::set_wm_command ($X, $window,
                                       'myprog',
                                       '--option',
                                       'filename.txt');
    </pre> <p>The command should start the client in its current state, so the command might include a filename, command line options for current settings, etc.</p> <p>Non-ASCII is allowed per &quot;Text Properties&quot; above. The ICCCM spec is for Latin-1 to work on a POSIX Latin-1 system, but how well anything else survives a session manager etc is another matter.</p> <p>A client can set this at any time, or if participating in the &quot;WM_SAVE_YOURSELF&quot; session manager protocol then it should set in response to a &quot;ClientMessage&quot; of &quot;WM_SAVE_YOURSELF&quot; .</p> <p>For reference, under &quot;mwm&quot; circa 2017, a client with &quot;WM_SAVE_YOURSELF&quot; receives that message for the &quot;mwm&quot; Close button (&quot;f.kill&quot;) and is expected to respond within a timeout (default 1 second), whereupon &quot;mwm&quot; closes the client connection (&quot;KillClient&quot;). Unfortunately if both &quot;WM_SAVE_YOURSELF&quot; and &quot;WM_DELETE_WINDOW&quot; then &quot;mwm&quot; still does the &quot;WM_SAVE_YOURSELF&quot; and close, defeating the aim of letting &quot;WM_DELETE_WINDOW&quot; query the user and perhaps not close.</p> <p>The easiest workaround would be use only &quot;WM_DELETE_WINDOW&quot;, keep &quot;WM_COMMAND&quot; always up-to-date, and be prepared to save state on connection loss. This is quite reasonable anyway actually, since a &quot;WM_SAVE_YOURSELF&quot; message is fairly limited use, given that connection loss or other termination could happen at any time so if state is important that it'd be prudent to keep it saved.</p> </dd>
</dl> <h3>WM_ICON_SIZE</h3>
<dl> 
<dt>&quot;($min_width,$min_height, $max_width,$max_height, $width_inc,$height_inc) = X11::Protocol::WM::get_wm_icon_size($X,$root)&quot;</dt> 
<dd>Return the window manager's &quot;WM_ICON_SIZE&quot; recommended icon sizes (in pixels) as a range, and increment above the minimum. If there's no &quot;WM_ICON_SIZE&quot; property then return an empty list. <p>$root is the root window to read. If omitted then read the &quot;$X-&gt;root&quot; default.</p> <p>An icon pixmap or window in &quot;WM_HINTS&quot; should be a size in this range. Many window managers don't set a preferred icon size. 32x32 might be typical on a small screen or 48x48 on a bigger screen.</p> </dd>
</dl> <h3>WM_HINTS</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_wm_hints ($X, $window, key=&gt;value, ...)&quot;</dt> 
<dd>Set the &quot;WM_HINTS&quot; property on $window (an XID). For example,  <pre>    X11::Protocol::WM::set_wm_hints
        ($X, $my_window,
         input         =&gt; 1,
         initial_state =&gt; 'NormalState',
         icon_pixmap   =&gt; $my_pixmap);
    </pre> <p>The key/value parameters are as follows.</p>  <pre>    input             integer 0 or 1
    initial_state     enum string or number
    icon_pixmap       pixmap (XID integer), depth 1
    icon_window       window (XID integer)
    icon_x            \ integer coordinate
    icon_y            / integer coordinate
    icon_mask         pixmap (XID integer)
    window_group      window (XID integer)
    urgency           boolean
    </pre> <p>&quot;input&quot; is 1 if the client wants the window manager to give $window the keyboard input focus. This will be with &quot;$X-&gt;SetInputFocus()&quot;, or if &quot;WM_TAKE_FOCUS&quot; is in &quot;WM_PROTOCOLS&quot; then instead by a &quot;ClientMessage&quot;.</p> <p>&quot;input&quot; is 0 if the window manager should not give the client the focus. This is either because $window is output-only, or if &quot;WM_TAKE_FOCUS&quot; is in &quot;WM_PROTOCOLS&quot; then because the client will do a SetInputFocus() to itself on an appropriate button press etc.</p> <p>&quot;initial_state&quot; is a string or number. The ICCCM allows &quot;NormalState&quot; or &quot;IconicState&quot; as initial states.</p>  <pre>    &quot;NormalState&quot;       1
    &quot;IconicState&quot;       3
    </pre> <p>&quot;icon_pixmap&quot; should be a bitmap, ie. a pixmap (XID) with depth 1. The window manager will draw it in suitable contrasting colours. &quot;1&quot; pixels are foreground and &quot;0&quot; is background. &quot;icon_mask&quot; bitmap is applied to the displayed icon. It can be used to make a non-rectangular icon.</p> <p>&quot;icon_window&quot; is a window which the window manager may show when $window is iconified. This can be used for a multi-colour icon, done either by a background or by client drawing (in response to &quot;Expose&quot; events, or updated periodically for a clock, etc). The &quot;icon_window&quot; should be a child of the root and should use the default visual and colormap of the screen. The window manager might resize the window and/or border.</p> <p>The window manager might set a &quot;WM_ICON_SIZE&quot; property on the root window for good icon sizes. See &quot;WM_ICON_SIZE&quot; above.</p> <p>&quot;window_group&quot; is the XID of a window which is the group leader of a group of top-level windows being used by the client. The window manager might provide a way to manipulate the group as a whole, for example to iconify it all. If iconified then the icon hints of the leader are used for the icon. The group leader can be an unmapped window. It can be convenient to use a never-mapped window as the leader for all subsequent windows.</p> <p>&quot;urgency&quot; true means the window is important and the window manager should draw the user's attention to it in some way. The client can change this hint at any time to change the current importance.</p> </dd> 
<dt>&quot;(key =&gt; $value, ...) = X11::Protocol::WM::get_wm_hints ($X, $window)&quot;</dt> 
<dd>Return the &quot;WM_HINTS&quot; property from $window. The return is a list of key/value pairs as per set_wm_hints() above  <pre>    input =&gt; 1,
    icon_pixmap =&gt; 1234,
    ...
    </pre> <p>Only fields with their flag bits set in the hints are included in the return. If there's no &quot;WM_HINTS&quot; at all or or its flags field is zero then the return is an empty list.</p> <p>The return can be put into a hash to get fields by name,</p>  <pre>    my %hints = X11::Protocol::WM::get_wm_hints ($X, $window);
    if (exists $hints{'icon_pixmap'}) {
      print &quot;icon_pixmap is &quot;, $hints{'icon_pixmap'}, &quot;\n&quot;;
    }
    </pre> <p>&quot;initial_state&quot; is a string such as &quot;NormalState&quot;. The pixmaps and windows are string &quot;None&quot; if set but zero (which is probably unusual). If &quot;$X-&gt;{'do_interp'}&quot; is disabled then all are numbers.</p> <p>X11R2 Xlib had a bug in its XSetWMHints() which chopped off the &quot;window_group&quot; value from the hints stored. The &quot;window_group&quot; field is omitted from the return if the data read is missing that field.</p> </dd> 
<dt>&quot;(key =&gt; $value, ...) = X11::Protocol::WM::change_wm_hints ($X, $window, key=&gt;value, ...)&quot;</dt> 
<dd>Change some fields of the &quot;WM_HINTS&quot; property on $window. The given key/value fields are changed. Other fields are left alone. For example,  <pre>    X11::Protocol::WM::set_wm_hints ($X, $window,
                                     urgency =&gt; 1);
    </pre> <p>A value &quot;undef&quot; means delete a field,</p>  <pre>    X11::Protocol::WM::set_wm_hints ($X, $window,
                                     icon_pixmap =&gt; undef,
                                     icon_mask   =&gt; undef);
    </pre> <p>The change requires a server round-trip to fetch the current values from $window. An application might prefer to remember its desired hints and send a full set_wm_hints() each time.</p> </dd> 
<dt>&quot;$bytes = X11::Protocol::WM::pack_wm_hints ($X, key=&gt;value...)&quot;</dt> 
<dd>Pack a set of values into a byte string of &quot;WM_HINTS&quot; format. The key/value arguments are per set_wm_hints() above and the result is the raw bytes stored in a &quot;WM_HINTS&quot; property. <p>The $X argument is not actually used currently, but is present in case &quot;initial_state&quot; or other values might use an &quot;$X-&gt;num()&quot; lookup in the future.</p> </dd> 
<dt>&quot;(key =&gt; $value, ...) = X11::Protocol::WM::unpack_wm_hints ($X, $bytes)&quot;</dt> 
<dd>Unpack a byte string as a &quot;WM_HINTS&quot; structure. The return is key/value pairs as per get_wm_hints() above. The $X parameter is used for &quot;do_interp&quot;. There's no communication with the server.</dd>
</dl> <h3>WM_NAME, WM_ICON_NAME</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_wm_name ($X, $window, $name)&quot;</dt> 
<dd>Set the &quot;WM_NAME&quot; property on $window (an integer XID) to $name (a string). <p>The window manager might display this as a title above the window, or in a menu of windows, etc. It can be a Perl 5.8 wide-char string per &quot;Text Properties&quot; above. A good window manager ought to support non-ASCII or non-Latin-1 titles, but how well it displays might depend on fonts etc.</p> </dd> 
<dt>&quot;X11::Protocol::WM::set_wm_icon_name ($X, $window, $name)&quot;</dt> 
<dd>Set the &quot;WM_ICON_NAME&quot; property on $window (an integer XID) to $name (a string). <p>The window manager might display this when $window is iconified. If $window doesn't have an icon (in &quot;WM_HINTS&quot; or from the window manager itself) then this text might be all that's shown. Either way it should be something short. It can be a Perl 5.8 wide-char string per &quot;Text Properties&quot; above.</p> </dd>
</dl> <h3>WM_NORMAL_HINTS</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_wm_normal_hints ($X, $window, key=&gt;value,...)&quot;</dt> 
<dd>Set the &quot;WM_NORMAL_HINTS&quot; property on $window (an integer XID). This is a &quot;WM_SIZE_HINTS&quot; structure which tells the window manager what sizes the client would like. For example,  <pre>    set_wm_normal_hints ($X, $window,
                         min_width =&gt; 200,
                         min_height =&gt; 100);
    </pre> <p>Generally the window manager restricts user resizing to the hint limits. Most window managers use these hints, but of course they're only hints and a good program should be prepared for other sizes even if it won't look good or can't do much useful when too big or too small etc.</p> <p>The key/value parameters are</p>  <pre>    user_position      boolean, window x,y is user specified
    user_size          boolean, window width,height is user specified
    program_position   boolean, window x,y is program specified
    program_size       boolean, window width,height is program specified
    min_width          \ integers, min size in pixels
    min_height         /
    max_width          \ integers, max size in pixels
    max_height         /
    base_width         \ integers, size base in pixels
    base_height        /
    width_inc          \ integers, size increment in pixels
    height_inc         /
    min_aspect         \  fraction 2/3 or decimal 2 or 1.5
    min_aspect_num      | or integer num/den up to 0x7FFFFFFF
    min_aspect_den      |
    max_aspect          |
    max_aspect_num      |
    max_aspect_den     /
    win_gravity        WinGravity enum &quot;NorthEast&quot; etc
    </pre> <p>&quot;user_position&quot; and &quot;user_size&quot; are flags meaning that the window's x,y or width,height (in the usual core &quot;$X-&gt;SetWindowAttributes()&quot;) were given by the user, for example from a &quot;-geometry&quot; command line option. The window manager will generally obey these values and skip any auto-placement or interactive placement it might otherwise do.</p> <p>&quot;program_position&quot; and &quot;program_size&quot; are flags meaning the window x,y or width,height were calculated by the program. The window manager might override with its own positioning or sizing policy. There's generally no need to set these fields unless the program has a definite idea of where and how big it should be. For a size it's enough to set the core window width,height and let the window manager (if there's one running) go from there.</p> <p>Items shown grouped above must be given together, so for instance if a &quot;min_width&quot; is given then &quot;min_height&quot; should be given too.</p> <p>&quot;base_width&quot;,&quot;base_height&quot; and &quot;width_inc&quot;,&quot;height_inc&quot; ask that the window be a certain base size in pixels then a multiple of &quot;inc&quot; pixels above that. This can be used by things like &quot;xterm&quot; which want a fixed size for border or scrollbar and then a multiple of the character size above that. If &quot;base_width&quot;,&quot;base_height&quot; are not given then &quot;min_width&quot;,&quot;min_height&quot; is the base size.</p> <p>&quot;base_width&quot;,&quot;base_height&quot; can be smaller than &quot;min_width&quot;,&quot;min_height&quot;. This means the size should still be a base+inc multiple, but the first such which is at least the min size. The window manager generally presents the &quot;inc&quot; multiple to the user, so that for example on an xterm the user sees a count of characters. A min size can then demand for example a minimum 1x1 or 2x2 character size.</p> <p>&quot;min_aspect&quot;,&quot;max_aspect&quot; ask that the window have a certain minimum or maximum width/height ratio. For example aspect 2/1 means it should be twice as wide as it is high. This is applied to the size above &quot;base_width&quot;,&quot;base_height&quot;, or if base not given then to the whole window size.</p> <p>&quot;min_aspect_num&quot;,&quot;min_aspect_den&quot; and &quot;max_aspect_num&quot;,&quot;max_aspect_den&quot; set numerator and denominator values directly (INT32, so maximum 0x7FFF_FFFF). Or &quot;min_aspect&quot; and &quot;max_aspect&quot; accept a single value in various forms which are turned into num/den values.</p>  <pre>    2         integer
    1.125     decimal, meaning 1125/1000
    2/3       fraction
    1.5/4.5   fraction with decimals
    </pre> <p>Values bigger than 0x7FFFFFFF in these forms are reduced proportionally as necessary. A Perl floating point value will usually have more bits of precision than 0x7FFFFFFF and is truncated to something that fits.</p> <p>&quot;win_gravity&quot; is how the client would like to be shifted to make room for any surrounding frame the window manager might add. For example if the program calculated the window size and position to ensure the north-east corner is at a desired position, then give &quot;win_gravity =&gt; &quot;NorthEast&quot;&quot; so that the window manager keeps the north-east corner the same when it applies its frame.</p> <p>&quot;win_gravity =&gt; &quot;Static&quot;&quot; means the frame is put around the window and the window not moved at all. Of course that might mean some of the frame ends up off-screen.</p> </dd> 
<dt>&quot;$bytes = X11::Protocol::WM::pack_size_hints ($X, key=&gt;value,...)&quot;</dt> 
<dd>Return a bytes string which is a &quot;WM_SIZE_HINTS&quot; structure made from the given key/value parameters. &quot;WM_SIZE_HINTS&quot; is structure type for &quot;WM_NORMAL_HINTS&quot; described above and the key/value parameters are as described above. <p>The $X parameter is used to interpret &quot;win_gravity&quot; enum values. There's no communication with the server.</p> </dd> 
<dt>&quot;($num,$den) = X11::Protocol::WM::aspect_to_num_den ($aspect)&quot;</dt> 
<dd>Return a pair of INT32 integers 0 to 0x7FFF_FFFF for the given aspect ratio $aspect. This is the conversion applied to &quot;min_aspect&quot; and &quot;max_aspect&quot; above. $aspect can be any of the integer, decimal or fraction described.</dd>
</dl> <h3>WM_PROTOCOLS</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_wm_protocols ($X, $window, $protocol,...)&quot;</dt> 
<dd>Set the &quot;WM_PROTOCOLS&quot; property on $window (an XID). Each argument is a string protocol name or an integer atom ID.  <pre>    X11::Protocol::WM::set_wm_protocols
      ($X, $window, 'WM_DELETE_WINDOW', '_NET_WM_PING')
    </pre> <p>For example &quot;WM_DELETE_WINDOW&quot; means that when the user clicks the close button the window manager sends a &quot;ClientMessage&quot; event rather than doing a KillClient(). The &quot;ClientMessage&quot; event allows a program to clean-up or ask the user about saving a document before exiting, etc.</p> </dd>
</dl> <h3>WM_STATE</h3>
<p>The window manager maintains a state for each client window it manages,</p>

<pre>    WithdrawnState
    NormalState
    IconicState
</pre>
<p>&quot;WithdrawnState&quot; means the window is not mapped and the window manager is not managing it. A newly created window (&quot;$X-&gt;CreateWindow()&quot;) is initially &quot;WithdrawnState&quot; and on first &quot;$X-&gt;MapWindow()&quot; goes to &quot;NormalState&quot; (or to &quot;IconicState&quot; if that's the initial state asked for in &quot;WM_HINTS&quot;).</p>
<p>iconify() and withdraw() below can change the state to iconic or withdrawn. A window can be restored from iconic to normal by a MapWindow().</p>
<dl> 
<dt>&quot;($state, $icon_window) = X11::Protocol::WM::get_wm_state ($X, $window)&quot;</dt> 
<dd>Return the &quot;WM_STATE&quot; property from $window. This is set by the window manager on top-level application windows. If there's no such property then the return is an empty list. <p>$state returned is an enum string, or an integer value if &quot;$X-&gt;{'do_interp'}&quot; is disabled or the value unrecognised.</p>  <pre>    &quot;WithdrawnState&quot;    0      not displayed
    &quot;NormalState&quot;       1      window displayed
    &quot;IconicState&quot;       3      iconified in some way
    &quot;ZoomState&quot;         2      \ no longer in ICCCM
    &quot;InactiveState&quot;     4      /   (zoom meant maximized)
    </pre> <p>$icon_window returned is the window (integer XID) used by the window manager to display an icon of $window. If there's no such window then $icon_window is &quot;None&quot; (or 0 if &quot;$X-&gt;{'do_interp'}&quot; is disabled).</p> <p>$icon_window might be the icon window from the client's &quot;WM_HINTS&quot; or it might be a window created by the window manager. The client can draw into it for animations etc, perhaps selecting &quot;Expose&quot; events on it to know when to redraw.</p> <p>&quot;WM_STATE&quot; is set by the window manager when a toplevel window is first mapped (or perhaps earlier), and then kept up-to-date. Generally no &quot;WM_STATE&quot; property or a &quot;WM_STATE&quot; set to WithdrawnState means the window manager is not managing the window, or not yet doing so. A client can select &quot;PropertyChange&quot; event mask in the usual way to listen for &quot;WM_STATE&quot; changes.</p> </dd> 
<dt>&quot;($state, $icon_window) = X11::Protocol::WM::unpack_wm_state ($X, $bytes)&quot;</dt> 
<dd>Unpack the bytes of a &quot;WM_STATE&quot; property to a $state and $icon_window as per get_wm_state() above. <p>$X is used for &quot;$X-&gt;{'do_interp'}&quot; but there's no communication with the server.</p> </dd> 
<dt>&quot;X11::Protocol::WM::iconify ($X, $window)&quot;</dt> 
 
<dt>&quot;X11::Protocol::WM::iconify ($X, $window, $root)&quot;</dt> 
<dd>Change $window to &quot;IconicState&quot; by sending a &quot;ClientMessage&quot; to the window manager. <p>If the window manager does not have any iconification then it might do nothing (eg. some tiling window managers). If there's no window manager running then iconification is not possible and this message will do nothing.</p> <p>$root should be the root window of $window. If not given or &quot;undef&quot; then it's obtained by a QueryTree() here. Any client can iconify any top level window.</p> <p>If $window has other windows which are &quot;WM_TRANSIENT_FOR&quot; for it then generally the window manager will iconify or hide those windows too (see &quot;WM_TRANSIENT_FOR&quot; below).</p> </dd> 
<dt>&quot;X11::Protocol::WM::withdraw ($X, $window)&quot;</dt> 
 
<dt>&quot;X11::Protocol::WM::withdraw ($X, $window, $root)&quot;</dt> 
<dd>Change $window to &quot;WithdrawnState&quot; by an &quot;$X-&gt;UnmapWindow()&quot; and a synthetic &quot;UnmapNotify&quot; message to the window manager. <p>If there's no window manager running then the UnmapWindow() unmaps and the &quot;UnmapNotify&quot; message does nothing.</p> <p>$root should be the root window of $window. If not given or &quot;undef&quot; then it's obtained by a QueryTree() here.</p> <p>If other windows are &quot;WM_TRANSIENT_FOR&quot; this $window (eg. open dialog windows) then generally the client should withdraw them too. The window manager might make such other windows inaccessible anyway.</p> <p>The ICCCM specifies an &quot;UnmapNotify&quot; message so the window manager is notified of the desired state change even if $window is already unmapped, such as in &quot;IconicState&quot; or perhaps during some window manager reparenting, etc.</p> <p>$window can be changed back to NormalState or IconicState later with &quot;$X-&gt;MapWindow()&quot; the same as for a newly created window. (And &quot;WM_HINTS&quot; &quot;initial_state&quot; can give a desired initial iconic/normal state). But before doing so be sure the window manager has recognised the withdraw(). This will be when the window manager changes the &quot;WM_STATE&quot; property to &quot;WithdrawnState&quot;, or deletes that property.</p> <p>Any client can withdraw any toplevel window, but it's unusual for a client to withdraw windows which are not its own.</p> </dd>
</dl> <h3>WM_TRANSIENT_FOR</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_wm_transient_for ($X, $window, $transient_for)&quot;</dt> 
<dd>Set the &quot;WM_TRANSIENT_FOR&quot; property on $window (an XID). <p>$transient_for is another window XID, or &quot;undef&quot; if $window is not transient for anything so &quot;WM_TRANSIENT_FOR&quot; should be deleted.</p> <p>&quot;Transient for&quot; means $window is some sort of dialog or menu related to the given $transient_for window. The window manager will generally iconify $window together with its $transient_for, etc. See set_motif_wm_hints() below for &quot;modal&quot; transients.</p> </dd>
</dl> <h3>_MOTIF_WM_HINTS</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_motif_wm_hints ($X, $window, key=&gt;value...)&quot;</dt> 
<dd>Set the &quot;MOTIF_WM_HINTS&quot; property on $window (an XID). <p>These hints control window decorations and &quot;modal&quot; state. It originated in the Motif &quot;mwm&quot; window manager but is recognised by most other window managers. It should be set on a toplevel window before mapping. Changes made later might not affect what the window manager does.</p>  <pre>    X11::Protocol::WM::set_motif_wm_hints
      ($X, $dialog_window,
       input_mode =&gt; &quot;full_application_modal&quot;);
    $X-&gt;MapWindow ($dialog_window);
    </pre> <p>Ordinary windows generally don't need to restrict their decorations etc, but something special like a clock or gadget might benefit.</p>  <pre>    X11::Protocol::WM::set_motif_wm_hints
      ($X, $my_gadget_window,
       functions   =&gt; 4+32,   # move+close
       decorations =&gt; 1+4+8); # border+title+menu
    </pre> <p>The key/value arguments are</p>  <pre>    functions   =&gt; integer bits
    decorations =&gt; integer bits
    input_mode  =&gt; enum string or integer
    status      =&gt; integer bits
    </pre> <p>&quot;functions&quot; is what actions the window manager should offer to the user in a drop-down menu or similar. It's an integer bitwise OR of the following values. If not given then the default is normally all functions.</p>  <pre>    bit    actions offered
    ---    ---------------
     1     all functions
     2     resize window
     4     move window
     8     minimize, to iconify
    16     maximize, to full-screen (with a frame still)
    32     close window
    </pre> <p>&quot;decorations&quot; is what visual decorations the window manager should show around the window. It's an integer bitwise OR of the following values. If not given then the default is normally all decorations.</p>  <pre>    bit       decorations displayed
    ---       ---------------------
     1        all decorations
     2        border around the window
     4        resizeh, handles to resize by dragging
     8        title bar, showing WM_NAME
    16        menu, drop-down menu of the &quot;functions&quot; above
    32        minimize button, to iconify
    64        maximize button, to full-screen
    </pre> <p>&quot;input_mode&quot; allows a window to be &quot;modal&quot;, meaning the user should interact only with $window. The window manager will generally keep it on top, not move the focus to other windows, etc. The value is one of the following strings or corresponding integer,</p>  <pre>      string                   integer
    &quot;modeless&quot;                    0    not modal (the default)
    &quot;primary_application_modal&quot;   1    modal to its &quot;transient for&quot;
    &quot;system_modal&quot;                2    modal to the whole display
    &quot;full_application_modal&quot;      3    modal to the current client
    </pre> <p>&quot;primary_application_modal&quot; means $window is modal for the &quot;WM_TRANSIENT_FOR&quot; set on $window (see &quot;WM_TRANSIENT_FOR&quot; above), but other windows on the display can be used normally. &quot;full_application_modal&quot; means modal for all windows of the same client, but other clients can be used normally.</p> <p>Modal behaviour is important for good user interaction and therefore ought to be implemented by a window manager, but a good program should be prepared to do something with input on other windows.</p> <p>&quot;status&quot; field is a bitwise OR of the following bits (only one currently).</p>  <pre>    bit
     1    tearoff menu window
    </pre> <p>Tearoff menu flag is intended for tearoff menus, as the name suggests.</p>  <pre>    X11::Protocol::WM::set_motif_wm_hints
      ($X, $my_tearoff_window, status =&gt; 1);
    </pre> <p>Motif &quot;mwm&quot; will expand the window to make it wide enough for the &quot;WM_NAME&quot; in the frame title bar. Otherwise a title is generally truncated to as much as fits the window's current width. Expanding can be good for tearoffs where the title bar is some originating item name etc which the user should see. But don't be surprised if this flag is ignored by other window managers.</p> <p>Perhaps in the future the individual bits above will have some symbolic names. Either constants or string values interpreted. What would a possible get_hints() return, and what might be convenient to add/subtract bits?</p> <p>See <i>/usr/include/Xm/MwmUtil.h</i> on the hints bits, and see &quot;mwm&quot; sources <i>WmWinInfo.c</i> ProcessWmWindowTitle() for the &quot;status&quot; tearoff window flag.</p> </dd>
</dl> <h3>_NET_FRAME_EXTENTS</h3>
<dl> 
<dt>&quot;my ($left,$right, $top,$bottom) = X11::Protocol::WM::get_net_frame_extents ($X, $window)&quot;</dt> 
<dd>Get the &quot;_NET_FRAME_EXTENTS&quot; property from $window. <p>This is set on top-level windows by the window manager to report how many pixels of frame or decoration it has added around $window.</p> <p>If there's no such property set then the return is an empty list. So for example</p>  <pre>    my ($left,$right,$top,$bottom)
          = get_net_frame_extents ($X, $window)
      or print &quot;no frame extents&quot;;
    my ($left,$right,$top,$bottom)
      = get_net_frame_extents ($X, $window);
    if (! defined $left) {
      print &quot;no frame extents&quot;;
    }
    </pre> <p>A client might look at the frame size if moving a window programmatically so as not to put the title bar etc off-screen. Oldish window managers might not provide this information though.</p> </dd>
</dl> <h3>_NET_WM_PID</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_net_wm_pid ($X, $window)&quot;</dt> 
 
<dt>&quot;X11::Protocol::WM::set_net_wm_pid ($X, $window, $pid)&quot;</dt> 
 
<dt>&quot;X11::Protocol::WM::set_net_wm_pid ($X, $window, undef)&quot;</dt> 
<dd>Set the &quot;_NET_WM_PID&quot; property on $window to the given $pid process ID, or to the $$ current process ID if omitted. (See perlvar for $$.) If $pid is &quot;undef&quot; then the property is deleted. <p>A window manager or similar might use the PID to forcibly kill an unresponsive client. It's only useful if &quot;WM_CLIENT_MACHINE&quot; (above) is set too, to know where the client is running.</p> </dd>
</dl> <h3>_NET_WM_STATE</h3>
<p>An EWMH compliant window manager maintains a set of state flags for each client window. A state is an atom such as &quot;_NET_WM_STATE_FULLSCREEN&quot; and each such state can be present or absent. The supported states are listed in property &quot;_NET_SUPPORTED&quot; on the root (together with other features). For example,</p>

<pre>    my @net_supported = X11::Protocol::Other::get_property_atoms
                         ($X, $X-&gt;root, $X-&gt;atom('_NET_SUPPORTED'));
    if (grep {$_ == $X-&gt;atom('_NET_WM_STATE_FULLSCREEN')}
             @net_supported) { 
      print &quot;Have _NET_WM_STATE_FULLSCREEN\n&quot;;
    }
</pre>
<p>Any client can ask the window manager to change states of any window. A client might set initial states on a new window with set_net_wm_state() below. Possible states include</p>
<dl> 
<dt>_NET_WM_STATE_MODAL</dt> 
<dd>The window is modal to its &quot;WM_TRANSIENT_FOR&quot; parent, or if &quot;WM_TRANSIENT_FOR&quot; not set then modal to its window group. <p>See &quot;_MOTIF_WM_HINTS&quot; to set modal with the Motif style hints.</p> </dd> 
<dt>_NET_WM_STATE_STICKY</dt> 
<dd>The window is kept in a fixed position on screen when the desktop scrolls.</dd> 
<dt>_NET_WM_STATE_MAXIMIZED_VERT</dt> 
 
<dt>_NET_WM_STATE_MAXIMIZED_HORZ</dt> 
<dd>The window is maximum size vertically or horizontally or both. The window still has its surrounding decoration and the size should obey size increments specified in &quot;WM_NORMAL_HINTS&quot;.</dd> 
<dt>_NET_WM_STATE_FULLSCREEN</dt> 
<dd>The window is the full screen with no decoration around it, thus being the full screen. <p>The window manager remembers the &quot;normal&quot; size of the window so that when maximize or fullscreen states are removed the previous size is restored.</p> </dd> 
<dt>_NET_WM_STATE_SHADED</dt> 
<dd>The window is &quot;shaded&quot; which generally means its title bar is displayed but none of the client window. This is an alternative to iconifying a window.</dd> 
<dt>_NET_WM_STATE_SKIP_TASKBAR</dt> 
 
<dt>_NET_WM_STATE_SKIP_PAGER</dt> 
<dd>Don't show the window on a task bar or in a pager, respectively.</dd> 
<dt>_NET_WM_STATE_HIDDEN (read-only)</dt> 
<dd>This state is set by the window manger when the window is iconified or similar and so does not appear on screen. Clients cannot change this.</dd> 
<dt>_NET_WM_STATE_ABOVE</dt> 
 
<dt>_NET_WM_STATE_BELOW</dt> 
<dd>The window is kept above or below other client windows. The stacking order maintained is roughly  <pre>     top
    +-----------------------------+
    |  _NET_WM_WINDOW_TYPE_DOCK   |   &quot;DOCK&quot; panels (etc) on top,
    +-----------------------------+   except perhaps FULLSCREEN
    |     _NET_WM_STATE_ABOVE     |   windows above those panels
    +-----------------------------+   when focused
    |            normal           |
    +-----------------------------+
    |     _NET_WM_STATE_BELOW     |
    +-----------------------------+
    | _NET_WM_WINDOW_TYPE_DESKTOP |
    +-----------------------------+
     bottom
    </pre> </dd> 
<dt>_NET_WM_STATE_DEMANDS_ATTENTION</dt> 
<dd>The window should be brought to the attention of the user in some way. A client sets this and the window manager clears it after the window has received user attention (which might mean keyboard focus or similar).</dd>
</dl>
<p>The following functions get or set the states.</p>
<dl> 
<dt>&quot;change_net_wm_state($X, $window, $action, $state, key=&gt;value,...)&quot;</dt> 
<dd>Change one of the &quot;_NET_WM_STATE&quot; state flags on $window by sending a message to the window manager. For example,  <pre>    change_net_wm_state ($X, $window, &quot;toggle&quot;, &quot;FULLSCREEN&quot;);
    </pre> <p>$window must be a managed window, ie. must have had its initial MapWindow() and not be an override-redirect. If that's not so or if there's no window manager or it doesn't have EWMH then this change message will have no effect.</p> <p>$action is a string or integer how to change the state,</p>  <pre>    &quot;remove&quot;       0
    &quot;add&quot;          1
    &quot;toggle&quot;       2
    </pre> <p>$state is a string such as &quot;FULLSCREEN&quot; or an atom integer such as &quot;$X-&gt;atom(&quot;_NET_WM_STATE_FULLSCREEN&quot;)&quot;.</p> <p>The further optional key/value parameters are</p>  <pre>    state2   =&gt; string or atom
    source   =&gt; &quot;none&quot;, &quot;normal&quot;, &quot;user&quot;, 0,1,2
    root     =&gt; integer XID, or undef
    </pre> <p>A change message can act on one or two states. For two states, the second is &quot;state2&quot;. For example to maximize vertically and horizontally in one operation,</p>  <pre>    change_net_wm_state ($X, $window, &quot;add&quot;, &quot;MAXIMIZED_VERT&quot;,
                         state2 =&gt; &quot;MAXIMIZED_HORZ&quot;);
    </pre> <p>&quot;source&quot; is where the change request came from. The default is &quot;normal&quot; which means a normal application. &quot;user&quot; is for a user-interface control program such as a pager. (&quot;none&quot;=0 is what clients prior to EWMH 1.2 gave.)</p> <p>&quot;root&quot; is the root window (integer XID) of $window. If &quot;undef&quot; or not given then it's found by &quot;$X-&gt;QueryTree()&quot;. If you already know the root then giving it avoids that round-trip query.</p> </dd> 
<dt>&quot;@strings = get_net_wm_state ($X, $window)&quot;</dt> 
 
<dt>&quot;@atoms = get_net_wm_state_atoms ($X, $window)&quot;</dt> 
<dd>Get the &quot;_NET_WM_STATE&quot; property from $window. get_net_wm_state() returns a list of strings such as &quot;FULLSCREEN&quot;. get_net_wm_state_atoms() returns a list of atom integers such as &quot;$X-&gt;atom('_NET_WM_STATE_FULLSCREEN')&quot;. In both cases, if there's no such property or if it's empty then return an empty list.</dd> 
<dt>&quot;set_net_wm_state ($X, $window, $state,...)&quot;</dt> 
<dd>Set the &quot;_NET_WM_STATE&quot; property on $window. Each $state can be  <pre>   string like &quot;FULLSCREEN&quot;
   string like &quot;_NET_WM_STATE_FULLSCREEN&quot;
   integer atom of a name like _NET_WM_STATE_FULLSCREEN
    </pre> <p>A client can set &quot;_NET_WM_STATE&quot; on a new window to tell the window manager of desired initial states. This is only a &quot;should&quot; in the EWMH spec so it might not be obeyed.</p>  <pre>    # initial desired state
    set_net_wm_state ($X, $window,
                      &quot;MAXIMIZED_HORZ&quot;, &quot;MAXIMIZED_VERT&quot;);
    </pre> <p>After the window is managed by the window manager (once mapped), clients should not set &quot;_NET_WM_STATE&quot; but instead ask the window manager with change_net_wm_state() message above.</p> </dd>
</dl> <h3>_NET_WM_USER_TIME</h3>
<dl> 
<dt>&quot;set_net_wm_user_time ($X, $window, $time)&quot;</dt> 
<dd>Set the &quot;_NET_WM_USER_TIME&quot; property on $window. <p>$time should be a server time value (an integer) from the last user keypress etc event in $window. Or when $window is created then the time from the event which caused it to be opened.</p> <p>On a newly created window, a special $time value 0 means the window should not receive the focus when mapped -- assuming the window manager recognises &quot;_NET_WM_USER_TIME&quot; of course.</p> <p>If the client has the active window it should update &quot;_NET_WM_USER_TIME&quot; for every user input. Generally KeyPress and ButtonPress events are user input, but normally KeyRelease and ButtonRelease are not since it's the Press events which are the user actively doing something.</p> <p>The window manager might use &quot;_NET_WM_USER_TIME&quot; to control focus and/or stacking order so that for example a slow popup doesn't steal the focus if you've gone to another window to do other work in the interim.</p> </dd>
</dl> <h3>_NET_WM_WINDOW_TYPE</h3>
<dl> 
<dt>&quot;X11::Protocol::WM::set_net_wm_window_type ($X, $window, $window_type)&quot;</dt> 
<dd>Set the &quot;_NET_WM_WINDOW_TYPE&quot; property on $window (an XID). $window_type can be  <pre>    string like &quot;NORMAL&quot;
    integer atom of a name like _NET_WM_WINDOW_TYPE_NORMAL
    </pre> <p>The window types from from the EWMH are as follows.</p>  <pre>    &quot;NORMAL&quot;
    &quot;DIALOG&quot;
    &quot;DESKTOP&quot;
    &quot;DOCK&quot;
    &quot;TOOLBAR&quot;
    &quot;MENU&quot;
    &quot;UTILITY&quot;
    &quot;SPLASH&quot;
    </pre> </dd>
</dl> <h3>Frame to Client</h3>
<dl> 
<dt>&quot;$window = X11::Protocol::WM::frame_window_to_client ($X, $frame)&quot;</dt> 
<dd>Return the client window (an XID) contained within window manager $frame window (an XID). $frame is usually an immediate child of the root window. <p>If no client window can be found in $frame then return &quot;undef&quot;. This might happen if $frame is an icon window or similar created by the window manager itself, or an override-redirect client without a frame, or if there's no window manager running at all. In the latter two cases $frame would be the client already.</p> <p>The strategy is to look at $frame and down the window tree seeking a &quot;WM_STATE&quot; property which the window manager puts on a client's toplevel when mapped. The search depth and total windows are limited in case the window manager does its decoration in some ridiculous way or the client uses excessive windows (which would be traversed if there's no window manager).</p>  <pre>    +-rootwin--------------------------+
    |                                  |
    |                                  |
    |    +-frame-win--------+          |
    |    | +-client-win---+ |          |
    |    | | WM_STATE ... | |          |
    |    | |              | |          |
    |    | +--------------+ |          |
    |    +------------------+          |
    |                                  |
    +----------------------------------+
    </pre> <p>Care is taken not to error out if some windows are destroyed during the search. When a window belongs to other clients it could be destroyed at any time. If $frame itself doesn't exist then the return is &quot;undef&quot;.</p> <p>This function is similar to what &quot;xwininfo&quot; and similar programs do to go from a toplevel root window child down to the client window, per <i>dmsimple.c</i> Select_Window() or Xlib XmuClientWindow(). (See also X11::Protocol::ChooseWindow.)</p> </dd>
</dl> <h3>Virtual Root</h3>
<p>Some window managers use a &quot;virtual root&quot; window covering the entire screen. Application windows or frame windows are then children of that virtual root. This can help the window manager implement a large desktop or multiple desktops, though it tends to fail in subtle ways with various root oriented programs, including for example <b><a href="/docs/linux/man/1-xsetroot/">xsetroot</a></b>(1) or the click-to-select in <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1) and <b><a href="/docs/linux/man/1-xprop/">xprop</a></b>(1).</p>
<dl> 
<dt>&quot;$window = X11::Protocol::WM::root_to_virtual_root ($X, $root)&quot;</dt> 
<dd>If the window manager is using a virtual root then return that window XID. If not then return &quot;undef&quot;. <p>The current implementation searches for a window with an &quot;__SWM_VROOT&quot; property, as per the &quot;swm&quot;, &quot;tvtwm&quot; and &quot;amiwm&quot; window managers, and as used by the &quot;xscreensaver&quot; program and perhaps some versions of KDE.</p> <p>There's nothing yet for EWMH &quot;_NET_VIRTUAL_ROOTS&quot;. Do any window managers use it? Is &quot;_NET_CURRENT_DESKTOP&quot; an index into that virtual roots list?</p> <p>(See X11::Protocol::XSetRoot for changing the background of a root or virtual root.)</p> </dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing is exported by default, but the functions can be requested in usual &quot;Exporter&quot; style,</p>

<pre>    use X11::Protocol::WM 'set_wm_hints';
    set_wm_hints ($X, $window, input =&gt; 1, ...);
</pre>
<p>Or just call with full package name</p>

<pre>    use X11::Protocol::WM;
    X11::Protocol::WM::set_wm_hints ($X, $window, input =&gt; 1, ...);
</pre>
<p>There's no &quot;:all&quot; tag since this module is meant as a grab-bag of functions and to import as-yet unknown things would be asking for name clashes.</p> <h2>BUGS</h2>
<p>Not much attention is paid to text on an EBCDIC system. Wide char strings probably work, but byte strings may go straight through whereas they ought to be re-coded to Latin-1. But the same probably applies to parts of the core &quot;X11::Protocol&quot; such as &quot;$X-&gt;atom_name()&quot; where you'd want to convert Latin-1 from the server to native EBCDIC.</p> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::Other, X11::Protocol::ChooseWindow, X11::Protocol::XSetRoot</p>
<p>&quot;Inter-Client Communication Conventions Manual&quot;, <i>/usr/share/doc/xorg-docs/icccm/icccm.txt.gz</i>, &lt;http://www.x.org/docs/ICCCM/&gt;</p>
<p>&quot;Compound Text Encoding&quot; specification. <i>/usr/share/doc/xorg-docs/ctext/ctext.txt.gz</i>, &lt;http://www.x.org/docs/CTEXT/&gt;</p>
<p>&quot;Extended Window Manager Hints&quot; which is the &quot;_NET_WM&quot; things. &lt;http://www.freedesktop.org/wiki/Specifications/wm-spec&gt;, &lt;http://mail.gnome.org/archives/wm-spec-list/&gt;</p>
<p><b><a href="/docs/linux/man/1-wmctrl/">wmctrl</a></b>(1), <b>xwit</b>(1), <a href="/docs/linux/man/7-x/">X</a>(7)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2016, 2017, 2018, 2019 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
