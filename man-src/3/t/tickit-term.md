---
title: "Tickit::Term(3)"
name: "tickit-term"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-term/"
description: "\"Tickit::Term\" – terminal formatting abstraction"
---

<p>&quot;Tickit::Term&quot; – terminal formatting abstraction</p>  <h2>DESCRIPTION</h2>
<p>Provides terminal control primitives for Tickit; a number of methods that control the terminal by writing control strings. This object itself performs no actual IO work; it writes bytes to a delegated object given to the constructor called the writer.</p>
<p>This object is not normally constructed directly by the containing application; instead it is used indirectly by other parts of the &quot;Tickit&quot; distribution.</p>
<p>Note that a given program may contain multiple objects in this class that all refer to the same underlying &quot;TickitTerm&quot; instance from the C library. This is especially true of the first argument provided to event binding callbacks. This class overloads numify and stringify operations, so that instances may be compared using the &quot;==&quot; or &quot;eq&quot; operators, or used as keys in hashes, and they will act as expected. Do not rely on plain &quot;refaddr&quot; comparison however as you may get incorrect results.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $term = Tickit::Term-&gt;new( %params )
</pre>
<p>Constructs a new &quot;Tickit::Term&quot; object.</p>
<p>Takes the following named arguments at construction time:</p>
<dl> 
<dt>UTF8 =&gt; BOOL</dt> 
<dd>If defined, overrides locale detection to enable or disable UTF-8 mode. If not defined then this will be detected from the locale by using Perl's &quot;${^UTF8LOCALE}&quot; variable.</dd> 
<dt>writer =&gt; OBJECT</dt> 
<dd>An object delegated to for sending strings of terminal control bytes to the terminal itself. This object must support a single method, &quot;write&quot;, taking a string of bytes.  <pre> $writer-&gt;write( $data )
    </pre> <p>Such an interface is supported by an &quot;IO::Handle&quot; object.</p> </dd> 
<dt>output_handle =&gt; HANDLE</dt> 
<dd>Optional. If supplied, will be used as the terminal filehandle for querying the size. Even if supplied, all writing operations will use the &quot;writer&quot; function rather than performing IO operations on this filehandle.</dd> 
<dt>input_handle =&gt; HANDLE</dt> 
<dd>Optional. If supplied, will be used as the terminal filehandle for reading keypress and other events.</dd>
</dl> <h3>open_stdio</h3>
<pre>   $term = Tickit::Term-&gt;open_stdio
</pre>
<p>Convenient shortcut for obtaining a Tickit::Term instance bound to the STDIN and STDOUT streams of the process.</p> <h2>METHODS</h2> <h3>get_input_handle</h3>
<pre>   $fh = $term-&gt;get_input_handle
</pre>
<p>Returns the input handle set by the &quot;input_handle&quot; constructor arg.</p>
<p>Note that because Tickit::Term merely wraps an object provided by the lower-level <i>libtickit</i> C library, it is no longer guaranteed that this method will return the same perl-level object that was given to the constructor. The object may be newly-constructed to represent a new perl-level readable filehandle on the same file number.</p> <h3>get_output_handle</h3>
<pre>   $fh = $term-&gt;get_output_handle
</pre>
<p>Returns the output handle set by the &quot;output_handle&quot; constructor arg.</p>
<p>Note that because Tickit::Term merely wraps an object provided by the lower-level <i>libtickit</i> C library, it is no longer guaranteed that this method will return the same perl-level object that was given to the constructor. The object may be newly-constructed to represent a new perl-level writable filehandle on the same file number.</p> <h3>set_output_buffer</h3>
<pre>   $term-&gt;set_output_buffer( $len )
</pre>
<p>Sets the size of the output buffer</p> <h3>await_started</h3>
<pre>   $term-&gt;await_started( $timeout )
</pre>
<p>Waits for the terminal startup process to complete, up to the timeout given in seconds.</p> <h3>pause</h3>
<pre>   $term-&gt;pause
</pre>
<p>Suspends operation of the terminal by resetting it to its default state.</p> <h3>resume</h3>
<pre>   $term-&gt;resume
</pre>
<p>Resumes operation of the terminal after a &quot;pause&quot;.</p>
<p>Typically these two methods are used together, either side of a blocking wait around a &quot;SIGSTOP&quot;.</p>

<pre>   sub suspend
   {
      $term-&gt;pause;
      kill STOP =&gt; $$;
      $term-&gt;resume;
      $rootwin-&gt;expose;
   }
</pre> <h3>teardown</h3>
<pre>   $term-&gt;teardown
</pre>
<p>Shuts down operation of the terminal entirely, in preparation for terminating the process.</p> <h3>flush</h3>
<pre>   $term-&gt;flush
</pre>
<p>Flushes the output buffer to the terminal</p> <h3>bind_event</h3>
<pre>   $id = $term-&gt;bind_event( $ev, $code, $data )
</pre>
<p>Installs a new event handler to watch for the event specified by $ev, invoking the $code reference when it occurs. $code will be invoked with the given terminal, the event name, an event information object, and the $data value it was installed with. &quot;bind_event&quot; returns an ID value that may be used to remove the handler by calling &quot;unbind_event_id&quot;.</p>

<pre> $ret = $code-&gt;( $term, $ev, $info, $data )
</pre>
<p>The type of $info will depend on the kind of event that was received, as indicated by $ev. The information structure types are documented in Tickit::Event.</p> <h3>bind_event (with flags)</h3>
<pre>   $id = $term-&gt;bind_event( $ev, $flags, $code, $data )
</pre>
<p>The $code argument may optionally be preceded by an integer of flag values. This should be zero to apply default semantics, or a bitmask of one or more of the following constants:</p>
<dl> 
<dt>TICKIT_BIND_FIRST</dt> 
<dd>Inserts this event handler first in the chain, before any existing ones.</dd> 
<dt>TICKIT_BIND_ONESHOT</dt> 
<dd>Remove the event handler after it has been invoked the first time.</dd>
</dl> <h3>unbind_event_id</h3>
<pre>   $term-&gt;unbind_event_id( $id )
</pre>
<p>Removes an event handler that returned the given $id value.</p> <h3>refresh_size</h3>
<pre>   $term-&gt;refresh_size
</pre>
<p>If a filehandle was supplied to the constructor, fetch the size of the terminal and update the cached sizes in the object. May invoke &quot;on_resize&quot; if the new size is different.</p> <h3>set_size</h3>
<pre>   $term-&gt;set_size( $lines, $cols )
</pre>
<p>Defines the size of the terminal. Invoke &quot;on_resize&quot; if the new size is different.</p> <h3>lines</h3> <h3>cols</h3>
<pre>   $lines = $term-&gt;lines
   $cols = $term-&gt;cols
</pre>
<p>Query the size of the terminal, as set by the most recent &quot;refresh_size&quot; or &quot;set_size&quot; operation.</p> <h3>goto</h3>
<pre>   $success = $term-&gt;goto( $line, $col )
</pre>
<p>Move the cursor to the given position on the screen. If only one parameter is defined, does not alter the other. Both $line and $col are 0-based.</p>
<p>Note that not all terminals can support these partial moves. This method returns a boolean indicating success; if the terminal could not perform the move it will need to be retried using a fully-specified call.</p> <h3>move</h3>
<pre>   $term-&gt;move( $downward, $rightward )
</pre>
<p>Move the cursor relative to where it currently is.</p> <h3>scrollrect</h3>
<pre>   $success = $term-&gt;scrollrect( $top, $left, $lines, $cols, $downward, $rightward )
</pre>
<p>Attempt to scroll the rectangle of the screen defined by the first four parameters by an amount given by the latter two. Since most terminals cannot perform arbitrary rectangle scrolling, this method returns a boolean to indicate if it was successful. The caller should test this return value and fall back to another drawing strategy if the attempt was unsuccessful.</p>
<p>The cursor may move as a result of calling this method; its location is undefined if this method returns successful.</p> <h3>chpen</h3>
<pre>   $term-&gt;chpen( $pen )
   $term-&gt;chpen( %attrs )
</pre>
<p>Changes the current pen attributes to those given. Any attribute whose value is given as &quot;undef&quot; is reset. Any attributes not named are unchanged.</p>
<p>For details of the supported pen attributes, see Tickit::Pen.</p> <h3>setpen</h3>
<pre>   $term-&gt;setpen( $pen )
   $term-&gt;setpen( %attrs )
</pre>
<p>Similar to &quot;chpen&quot;, but completely defines the state of the terminal pen. Any attribute not given will be reset to its default value.</p> <h3>print</h3>
<pre>   $term-&gt;print( $text, [ $pen ] )
</pre>
<p>Print the given text to the terminal at the current cursor position.</p>
<p>An optional &quot;Tickit::Pen&quot; may be provided; if present it will be set as if given to &quot;setpen&quot; first.</p> <h3>clear</h3>
<pre>   $term-&gt;clear( [ $pen ] )
</pre>
<p>Erase the entire screen.</p>
<p>An optional &quot;Tickit::Pen&quot; may be provided; if present it will be set as if given to &quot;setpen&quot; first.</p> <h3>erasech</h3>
<pre>   $term-&gt;erasech( $count, $moveend, [ $pen ] )
</pre>
<p>Erase $count characters forwards. If $moveend is true, the cursor is moved to the end of the erased region. If defined but false, the cursor will remain where it is. If undefined, the terminal will perform whichever of these behaviours is more efficient, and the cursor will end at some undefined location.</p>
<p>Using $moveend may be more efficient than separate &quot;erasech&quot; and &quot;goto&quot; calls on terminals that do not have an erase function, as it will be implemented by printing spaces. This removes the need for two cursor jumps.</p>
<p>An optional &quot;Tickit::Pen&quot; may be provided; if present it will be set as if given to &quot;setpen&quot; first.</p> <h3>getctl_int</h3> <h3>setctl_int</h3>
<pre>   $value = $term-&gt;getctl_int( $ctl )
   $success = $term-&gt;setctl_int( $ctl, $value )
</pre>
<p>Gets or sets the value of an integer terminal control option. $ctl should be one of the following options. They can be specified either as integers, using the following named constants, or as strings giving the part following &quot;TERMCTL_&quot; in lower-case.</p>
<p>On failure, each method returns &quot;undef&quot;.</p>
<dl> 
<dt>TERMCTL_ALTSCREEN</dt> 
<dd>Enables DEC Alternate Screen mode</dd> 
<dt>TERMCTL_CURSORVIS</dt> 
<dd>Enables cursor visible mode</dd> 
<dt>TERMCTL_CURSORBLINK</dt> 
<dd>Enables cursor blinking mode</dd> 
<dt>TERMCTL_CURSORSHAPE</dt> 
<dd>Sets the shape of the cursor. $value should be one of &quot;CURSORSHAPE_BLOCK&quot;, &quot;CURSORSHAPE_UNDER&quot; or &quot;CURSORSHAPE_LEFT_BAR&quot;.</dd> 
<dt>TERMCTL_KEYPAD_APP</dt> 
<dd>Enables keypad application mode</dd> 
<dt>TERMCTL_MOUSE</dt> 
<dd>Enables mouse tracking mode. $vaule should be one of &quot;TERM_MOUSEMODE_CLICK&quot;, &quot;TERM_MOUSEMODE_DRAG&quot;, &quot;TERM_MOUSEMODE_MOVE&quot; or &quot;TERM_MOUSEMODE_OFF&quot;.</dd>
</dl> <h3>setctl_str</h3>
<pre>   $success = $term-&gt;setctl_str( $ctl, $value )
</pre>
<p>Sets the value of a string terminal control option. $ctrl should be one of the following options. They can be specified either as integers or strings, as for &quot;setctl_int&quot;.</p>
<dl> 
<dt>TERMCTL_ICON_TEXT</dt> 
 
<dt>TERMCTL_TITLE_TEXT</dt> 
 
<dt>TERMCTL_ICONTITLE_TEXT</dt> 
<dd>Sets the terminal window icon text, title, or both.</dd>
</dl> <h3>getctl</h3> <h3>setctl</h3>
<pre>   $value = $term-&gt;getctl( $ctl )
   $success = $term-&gt;setctl( $ctl, $value )
</pre>
<p>A newer form of the various typed get and set methods above. This version will interpret the given value as appropriate, depending on the control type.</p> <h3>input_push_bytes</h3>
<pre>   $term-&gt;input_push_bytes( $bytes )
</pre>
<p>Feeds more bytes of input. May result in &quot;key&quot; or &quot;mouse&quot; events.</p> <h3>input_readable</h3>
<pre>   $term-&gt;input_readable
</pre>
<p>Informs the term that the input handle may be readable. Attempts to read more bytes of input. May result in &quot;key&quot; or &quot;mouse&quot; events.</p> <h3>input_wait</h3>
<pre>   $term-&gt;input_wait( $timeout )
</pre>
<p>Block until some input is available, and process it. Returns after one round of input has been processed. May result in &quot;key&quot; or &quot;mouse&quot; events. If $timeout is defined, it will wait a period of time no longer than this time before returning, even if no input events were received.</p> <h3>check_timeout</h3>
<pre>   $timeout = $term-&gt;check_timeout
</pre>
<p>Returns a number in seconds to represent when the next timeout should occur on the terminal, or &quot;undef&quot; if nothing is waiting. May invoke expired timeouts, and cause a &quot;key&quot; event to occur.</p> <h3>emit_key</h3>
<pre>   $term-&gt;emit_key(
      type =&gt; $type, str =&gt; $str, [ mod =&gt; $mod ]
   )
</pre>
<p>Invokes the key event handlers as if an event with the given info had just been received. The &quot;mod&quot; argument is optional, a default of 0 will apply if it is missing.</p> <h3>emit_mouse</h3>
<pre>   $term-&gt;emit_mouse(
      type =&gt; $type, button =&gt; $button, line =&gt; $line, col =&gt; $col,
      [ mod =&gt; $mod ]
   )
</pre>
<p>Invokes the mouse event handlers as if an event with the given info had just been received. The &quot;mod&quot; argument is optional, a default of 0 will apply if it is missing.</p> <h2>EVENTS</h2>
<p>The following event types are emitted and may be observed by &quot;bind_event&quot;.</p> <h3>resize</h3>
<p>Emitted when the terminal itself has been resized.</p> <h3>key</h3>
<p>Emitted when a key on the keyboard is pressed.</p> <h3>mouse</h3>
<p>Emitted when a mouse button is pressed or released, the cursor moved while a button is held (a dragging event), or the wheel is scrolled.</p>
<p>Behaviour of events involving more than one mouse button is not well-specified by terminals.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Track cursor position, and optimise (or eliminate entirely) &quot;goto&quot; calls.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
