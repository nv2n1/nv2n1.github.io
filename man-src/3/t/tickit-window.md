---
title: "Tickit::Window(3)"
name: "tickit-window"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-window/"
description: "\"Tickit::Window\" – a window for drawing operations"
---

<p>&quot;Tickit::Window&quot; – a window for drawing operations</p> <h2>SYNOPSIS</h2>
<pre><code> use Tickit;
 use Tickit::Pen;
 my $tickit = Tickit-&gt;new;
 my $rootwin = $tickit-&gt;rootwin;
 $rootwin-&gt;bind_event( expose =&gt; sub {
    my ( $win, undef, $info ) = @_;
    my $rb = $info-&gt;rb;
    $rb-&gt;clear;
    $rb-&gt;text_at(
       int( $win-&gt;lines / 2 ), int( ($win-&gt;cols - 12) / 2 ),
       "Hello, world"
    );
 });
 $rootwin-&gt;bind_event( geomchange =&gt; sub { shift-&gt;expose } );
 $rootwin-&gt;set_pen( Tickit::Pen-&gt;new( fg =&gt; "white" ) );
 $rootwin-&gt;expose;
 $tickit-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Provides coordination of widget drawing activities. A &quot;Window&quot; represents a region of the screen that a widget occupies.</p>
<p>Windows cannot directly be constructed. Instead they are obtained by sub-division of other windows, ultimately coming from the root window associated with the terminal.</p>
<p>Normally all windows are visible, but a window may be hidden by calling the &quot;hide&quot; method. After this, the window will not respond to any of the drawing methods, until it is made visible again with the &quot;show&quot; method. A hidden window will not receive focus or input events. It may still receive geometry change events if it is resized.</p> <h3>Sub Windows</h3>
<p>A division of a window made by calling &quot;make_sub&quot; or &quot;make_float&quot; obtains a window that represents some portion of the drawing area of the parent window. Child windows are stored in order; &quot;make_sub&quot; adds a new child to the end of the list, and &quot;make_float&quot; adds one at the start.</p>
<p>Higher windows (windows more towards the start of the list), will always handle input events before lower siblings. The extent of windows also obscures lower windows; drawing on lower windows may not be visible because higher windows are above it.</p> <h3>Deferred Child Window Operations</h3>
<p>In order to minimise the chances of ordering-specific bugs in window event handlers that cause child window creation, reordering or deletion, the actual child window list is only mutated after the event processing has finished, by using a Tickit &quot;later&quot; block.</p> <h2>METHODS</h2> <h3>close</h3>
<pre>   $win-&gt;close
</pre>
<p>Removes the window from its parent and clears any event handlers set using bind_event. Also recursively closes any child windows.</p>
<p>Currently this is an optional method, as child windows are stored as weakrefs, so should be destroyed when the last reference to them is dropped. Widgets should make sure to call this method anyway, because this will be changed in a future version.</p> <h3>make_sub</h3>
<pre>   $sub = $win-&gt;make_sub( $top, $left, $lines, $cols )
</pre>
<p>Constructs a new sub-window of the given geometry, and places it at the end of the child window list; below any other siblings.</p> <h3>make_hidden_sub</h3>
<pre>   $sub = $win-&gt;make_hidden_sub( $top, $left, $lines, $cols )
</pre>
<p>Constructs a new sub-window like &quot;make_sub&quot;, but the window starts initially hidden. This avoids having to call &quot;hide&quot; separately afterwards.</p> <h3>make_float</h3>
<pre>   $float = $win-&gt;make_float( $top, $left, $lines, $cols )
</pre>
<p>Constructs a new sub-window of the given geometry, and places it at the start of the child window list; above any other siblings.</p> <h3>make_popup</h3>
<pre>   $popup = $win-&gt;make_popup( $top, $left, $lines, $cols )
</pre>
<p>Constructs a new floating popup window starting at the given coordinates relative to this window. It will be sized to the given limits.</p>
<p>This window will have the root window as its parent, rather than the window the method was called on. Additionally, a popup window will steal all keyboard and mouse events that happen, regardless of focus or mouse position. It is possible that, if the window has an &quot;on_mouse&quot; handler, that it may receive mouse events from outwide the bounds of the window.</p> <h3>bind_event</h3>
<pre>   $id = $win-&gt;bind_event( $ev, $code, $data )
</pre>
<p>Installs a new event handler to watch for the event specified by $ev, invoking the $code reference when it occurs. $code will be invoked with the given window, the event name, an event information object, and the $data value it was installed with. &quot;bind_event&quot; returns an ID value that may be used to remove the handler by calling &quot;unbind_event_id&quot;.</p>

<pre> $ret = $code-&gt;( $win, $ev, $info, $data )
</pre>
<p>The type of $info will depend on the kind of event that was received, as indicated by $ev. The information structure types are documented in Tickit::Event.</p> <h3>bind_event (with flags)</h3>
<pre>   $id = $win-&gt;bind_event( $ev, $flags, $code, $data )
</pre>
<p>The $code argument may optionally be preceded by an integer of flag values. This should be zero to apply default semantics, or a bitmask of constants. The constants are documented in &quot;bind_event (with flags)&quot; in Tickit::Term.</p> <h3>unbind_event_id</h3>
<pre>   $win-&gt;unbind_event_id( $id )
</pre>
<p>Removes an event handler that returned the given $id value.</p> <h3>raise</h3>
<pre>   $win-&gt;raise
</pre> <h3>lower</h3>
<pre>   $win-&gt;lower
</pre>
<p>Moves the order of the window in its parent one higher or lower relative to its siblings.</p> <h3>raise_to_front</h3>
<pre>   $win-&gt;raise_to_front
</pre>
<p>Moves the order of the window in its parent to be the front-most among its siblings.</p> <h3>lower_to_back</h3>
<pre>   $win-&gt;lower_to_back
</pre>
<p>Moves the order of the window in its parent to be the back-most among its siblings.</p> <h3>parent</h3>
<pre>   $parentwin = $win-&gt;parent
</pre>
<p>Returns the parent window; i.e. the window on which &quot;make_sub&quot; or &quot;make_float&quot; was called to create this one</p> <h3>subwindows</h3>
<pre>   @windows = $win-&gt;subwindows
</pre>
<p>Returns a list of the subwindows of this one. They are returned in order, highest first.</p> <h3>root</h3>
<pre>   $rootwin = $win-&gt;root
</pre>
<p>Returns the root window</p> <h3>term</h3>
<pre>   $term = $win-&gt;term
</pre>
<p>Returns the Tickit::Term instance of the terminal on which this window lives.</p>
<p>Note that it is not guaranteed that this method will return the same Perl-level terminal instance that the root window was constructed with. In particular, if the root window in fact lives on a mock terminal created by Tickit::Test::MockTerm this method may &quot;forget&quot; this fact, returning an object instance simply in the &quot;Tickit::Term&quot; class instead. While the instance will still be useable as a terminal, the fact it was a mock terminal may get forgotten.</p> <h3>tickit</h3>
<pre>   $tickit = $win-&gt;tickit
</pre>
<p>Returns the Tickit instance with which this window is associated.</p> <h3>show</h3>
<pre>   $win-&gt;show
</pre>
<p>Makes the window visible. Allows drawing methods to output to the terminal. Calling this method also exposes the window, invoking the &quot;on_expose&quot; handler. Shows the cursor if this window currently has focus.</p> <h3>hide</h3>
<pre>   $win-&gt;hide
</pre>
<p>Makes the window invisible. Prevents drawing methods outputting to the terminal. Hides the cursor if this window currently has focus.</p> <h3>is_visible</h3>
<pre>   $visible = $win-&gt;is_visible
</pre>
<p>Returns true if the window is currently visible.</p> <h3>resize</h3>
<pre>   $win-&gt;resize( $lines, $cols )
</pre>
<p>Change the size of the window.</p> <h3>reposition</h3>
<pre>   $win-&gt;reposition( $top, $left )
</pre>
<p>Move the window relative to its parent.</p> <h3>change_geometry</h3>
<pre>   $win-&gt;change_geometry( $top, $left, $lines, $cols )
</pre>
<p>A combination of &quot;resize&quot; and &quot;reposition&quot;, to atomically change all the coordinates of the window. Will only invoke &quot;on_geom_changed&quot; once, rather than twice as would be the case calling the above methods individually.</p> <h3>expose</h3>
<pre>   $win-&gt;expose( $rect )
</pre>
<p>Marks the given region of the window as having been exposed, to invoke the &quot;on_expose&quot; event handler on itself, and all its child windows. The window's own handler will be invoked first, followed by all the child windows, in screen order (top to bottom, then left to right).</p>
<p>If $rect is not supplied it defaults to exposing the entire window area.</p>
<p>The &quot;on_expose&quot; event handler isn't invoked immediately; instead, the &quot;Tickit&quot; &quot;later&quot; method is used to invoke it at the next round of IO event handling. Until then, any other window could be exposed. Duplicates are suppressed; so if a window and any of its ancestors are both queued for expose, the actual handler will only be invoked once per unique region of the window.</p> <h3>getctl</h3> <h3>setctl</h3>
<pre>   $value = $win-&gt;getctl( $ctl )
   $success = $win-&gt;setctl( $ctl, $value )
</pre>
<p>Accessor and mutator for window control options. $ctl should be one of the following options:</p>
<dl> 
<dt>cursor-blink (bool)</dt> 
 
<dt>cursor-shape (int)</dt> 
 
<dt>cursor-visible (bool)</dt> 
<dd>Cursor properties to set for the terminal cursor when this window has input focus.</dd> 
<dt>focus-child-notify (bool)</dt> 
<dd>Whether the window will also receive focus events about child windows.</dd> 
<dt>steal-input (bool)</dt> 
<dd>Whether the window is currently stealing input from its siblings.</dd>
</dl> <h3>set_focus_child_notify</h3>
<pre>   $win-&gt;set_focus_child_notify( $notify )
</pre>
<p>If set to a true value, the &quot;on_focus&quot; event handler will also be invoked when descendent windows gain or lose focus, in addition to when it gains or loses focus itself. Defaults to false; meaning the &quot;on_focus&quot; handler only receives notifications about the window itself.</p> <h3>top</h3> <h3>bottom</h3> <h3>left</h3> <h3>right</h3>
<pre>   $top    = $win-&gt;top
   $bottom = $win-&gt;bottom
   $left   = $win-&gt;left
   $right  = $win-&gt;right
</pre>
<p>Returns the coordinates of the start of the window, relative to the parent window.</p> <h3>abs_top</h3> <h3>abs_left</h3>
<pre>   $top  = $win-&gt;abs_top
   $left = $win-&gt;abs_left
</pre>
<p>Returns the coordinates of the start of the window, relative to the root window.</p> <h3>cols</h3> <h3>lines</h3>
<pre>   $cols  = $win-&gt;cols
   $lines = $win-&gt;lines
</pre>
<p>Obtain the size of the window</p> <h3>selfrect</h3>
<pre>   $rect = $win-&gt;selfrect
</pre>
<p>Returns a Tickit::Rect containing representing the window's extent within itself. This will have &quot;top&quot; and &quot;left&quot; equal to 0.</p> <h3>rect</h3>
<pre>   $rect = $win-&gt;rect
</pre>
<p>Returns a Tickit::Rect containing representing the window's extent relative to its parent</p> <h3>pen</h3>
<pre>   $pen = $win-&gt;pen
</pre>
<p>Returns the current Tickit::Pen object associated with this window</p> <h3>set_pen</h3>
<pre>   $win-&gt;set_pen( $pen )
</pre>
<p>Replace the current Tickit::Pen object for this window with a new one. The object reference will be stored, allowing it to be shared with other objects. If &quot;undef&quot; is set, then a new, blank pen will be constructed.</p> <h3>getpenattr</h3>
<pre>   $val = $win-&gt;getpenattr( $attr )
</pre>
<p>Returns a single attribue from the current pen</p> <h3>get_effective_pen</h3>
<pre>   $pen = $win-&gt;get_effective_pen
</pre>
<p>Returns a new Tickit::Pen containing the effective pen attributes for the window, combined by those of all its parents.</p> <h3>get_effective_penattr</h3>
<pre>   $val = $win-&gt;get_effective_penattr( $attr )
</pre>
<p>Returns the effective value of a pen attribute. This will be the value of this window's attribute if set, or the effective value of the attribute from its parent.</p> <h3>scrollrect</h3>
<pre>   $success = $win-&gt;scrollrect( $rect, $downward, $rightward )
   $success = $win-&gt;scrollrect( $top, $left, $lines, $cols, $downward, $rightward )
   $success = $win-&gt;scrollrect( ..., $pen )
   $success = $win-&gt;scrollrect( ..., %attrs )
</pre>
<p>Attempt to scroll the rectangle of the window (either given by a &quot;Tickit::Rect&quot; or defined by the first four parameters) by an amount given by the latter two. Since most terminals cannot perform arbitrary rectangle scrolling, this method returns a boolean to indicate if it was successful. The caller should test this return value and fall back to another drawing strategy if the attempt was unsuccessful.</p>
<p>Optionally, a &quot;Tickit::Pen&quot; instance or hash of pen attributes may be provided, to override the background colour used for erased sections behind the scroll.</p>
<p>The cursor may move as a result of calling this method; its location is undefined if this method returns successful. The terminal pen, in particular the background colour, may be modified by this method even if it fails to scroll the terminal (and returns false).</p>
<p>This method will enqueue all of the required expose requests before returning, so in this case the return value is not interesting.</p> <h3>scroll</h3>
<pre>   $success = $win-&gt;scroll( $downward, $rightward )
</pre>
<p>A shortcut for calling &quot;scrollrect&quot; on the entire region of the window.</p> <h3>scroll_with_children</h3>
<pre>   $win-&gt;scroll_with_children( $downward, $rightward )
</pre>
<p>Similar to &quot;scroll&quot; but ignores child windows of this one, moving all of the terminal content paying attention only to obscuring by newer siblings of ancestor windows.</p>
<p>This method is experimental, intended only for use by Tickit::Widget::ScrollBox. After calling this method, the terminal content will have moved and the windows drawing them will be confused unless the window position was also updated. &quot;ScrollBox&quot; takes care to do this.</p> <h3>cursor_at</h3>
<pre>   $win-&gt;cursor_at( $line, $col )
</pre>
<p>Sets the position in the window at which the terminal cursor will be placed if this window has focus. This method does <i>not</i> force the window to take the focus though; for that see &quot;take_focus&quot;.</p> <h3>cursor_visible</h3>
<pre>   $win-&gt;cursor_visible( $visible )
</pre>
<p>Sets whether the terminal cursor is visible on the window when it has focus. Normally it is, but passing a false value will make the cursor hidden even when the window is focused.</p> <h3>cursor_shape</h3>
<pre>   $win-&gt;cursor_shape( $shape )
</pre>
<p>Sets the shape that the terminal cursor will have if this window has focus. This method does <i>not</i> force the window to take the focus though; for that see &quot;take_focus&quot;. Valid values for $shape are the various &quot;CURSORSHAPE_*&quot; constants from Tickit::Term.</p> <h3>take_focus</h3>
<pre>   $win-&gt;take_focus
</pre>
<p>Causes this window to take the input focus, and updates the cursor position to the stored active position given by &quot;cursor_at&quot;.</p> <h3>focus</h3>
<pre>   $win-&gt;focus( $line, $col )
</pre>
<p>A convenient shortcut combining &quot;cursor_at&quot; with &quot;take_focus&quot;; setting the focus cursor position and taking the input focus.</p> <h3>is_focused</h3>
<pre>   $focused = $win-&gt;is_focused
</pre>
<p>Returns true if this window currently has the input focus</p> <h3>is_steal_input</h3>
<pre>   $steal = $win-&gt;is_steal_input
</pre>
<p>Returns true if this window is currently stealing input from its siblings</p> <h3>set_steal_input</h3>
<pre>   $win-&gt;set_steal_input( $steal )
</pre>
<p>Controls whether this window is currently stealing input from its siblings</p> <h2>EVENTS</h2>
<p>The following event types are emitted and may be observed by &quot;bind_event&quot;.</p> <h3>key</h3>
<p>Emitted when a key on the keyboard is pressed while this window or one of its child windows has the input focus, or is set to steal input anyway.</p>
<p>The event handler should return a true value if it considers the keypress dealt with, or false to pass it up to its parent window.</p>
<p>Before passing it to its parent, a window will also try any other non-focused sibling windows of the currently-focused window in order of creation (though note this order is not necessarily the order the child widgets that own those windows were created or added to their container).</p>
<p>If no window actually handles the keypress, then every window will eventually be consulted about it, preferring windows closer to the focused one.</p>
<p>This broadcast-like behaviour allows widgets to handle keypresses that should make sense even though their window does not actually have the keyboard focus. This feature should be used sparingly, to only capture one or two keypresses that really make sense; for example to capture the &quot;PageUp&quot; and &quot;PageDown&quot; keys in a scrolling list, or a numbered function key that performs some special action.</p> <h3>mouse</h3>
<p>Emitted when a mouse button is pressed or released, the cursor moved while a button is held (a dragging event), or the wheel is scrolled.</p>
<p>The following event names may be observed:</p>
<dl> 
<dt>press</dt> 
<dd>A mouse button has been pressed down on this cell</dd> 
<dt>drag_start</dt> 
<dd>The mouse was moved while a button was held, and was initially in the given cell</dd> 
<dt>drag</dt> 
<dd>The mouse was moved while a button was held, and is now in the given cell</dd> 
<dt>drag_outside</dt> 
<dd>The mouse was moved outside of the window that handled the &quot;drag_start&quot; event, and is still being dragged.</dd> 
<dt>drag_drop</dt> 
<dd>A mouse button was released after having been moved, while in the given cell</dd> 
<dt>drag_stop</dt> 
<dd>The drag operation has finished. This event is always given directly to the window that handled the &quot;drag_start&quot; event, rather than the window on which the mouse release event happened.</dd> 
<dt>release</dt> 
<dd>A mouse button was released after being pressed</dd> 
<dt>wheel</dt> 
<dd>The mouse wheel was moved. &quot;button&quot; will indicate the wheel direction as a string &quot;up&quot; or &quot;down&quot;.</dd>
</dl>
<p>The invoked code should return a true value if it considers the mouse event dealt with, or false to pass it up to its parent window.</p>
<p>Once a dragging operation has begun via &quot;drag_start&quot;, the window that handled the event will always receive &quot;drag&quot;, &quot;drag_outside&quot;, and an eventual &quot;drag_stop&quot; event even if the mouse moves outside that window. No other window will receive a &quot;drag_outside&quot; or &quot;drag_stop&quot; event than the one that started the operation.</p> <h3>geomchange</h3>
<p>Emitted when the window is resized or repositioned; i.e. whenever its geometry changes.</p> <h3>expose</h3>
<p>Emitted when a region of the window is exposed by the expose method, or implicitly because it or another window has changed size, been shown or hidden, or the stacking order has been changed.</p>
<p>When invoked, render buffer passed in the event will have its origin set to that of the window, and its clipping will be set to the damage rectangle.</p>
<p>If any child windows overlap the region, these will be exposed first, before the containing window.</p> <h3>focus</h3>
<p>Emitted when the window gains or loses input focus.</p>
<p>If the &quot;focus-child-notify&quot; behavior is enabled, this callback is also invoked for changes of focus on descendent windows. In this case, it is passed an additional argument, being the immediate child window in which the focus chain has now changed (which may or may not be the focused window directly; it could itself be another ancestor).</p>
<p>When a window gains focus, any of its ancestors that have &quot;focus-child-notify&quot; enabled will be informed first, from the outermost inwards, before the window itself. When one loses focus, it is notified first, and then its parents from the innermost outwards.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
