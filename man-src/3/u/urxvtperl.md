---
title: "urxvtperl(3)"
name: "urxvtperl"
section: "3"
letter: "u"
url: "/docs/linux/man/3-urxvtperl/"
description: "urxvtperl – rxvt-unicode's embedded perl interpreter"
---

<p>urxvtperl – rxvt-unicode's embedded perl interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>   # create a file grab_test in some directory:
   sub on_sel_grab {
      warn "you selected ", $_[0]-&gt;selection;
      ()
   }
   # start a urxvt instance using it:
   urxvt --perl-lib path/to/somedirectory -pe grab_test</code></pre><h2>DESCRIPTION</h2>
<p>Every time a terminal object gets created, extension scripts specified via the &quot;perl&quot; resource are loaded and associated with it.</p>
<p>Scripts are compiled in a 'use strict qw(vars subs)' and 'use utf8' environment, and thus must be encoded as UTF-8.</p>
<p>Each script will only ever be loaded once, even in urxvtd, where scripts will be shared (but not enabled) for all terminals.</p>
<p>You can disable the embedded perl interpreter by setting both &quot;perl-ext&quot; and &quot;perl-ext-common&quot; resources to the empty string.</p> <h2>PREPACKAGED EXTENSIONS</h2>
<p>A number of extensions are delivered with this release. You can find them in <i>&lt;libdir&gt;/urxvt/perl/</i>, and the documentation can be viewed using <i>man urxvt-&lt;EXTENSIONNAME&gt;</i>.</p>
<p>You can activate them like this:</p>

<pre>  urxvt -pe &lt;extensionname&gt;
</pre>
<p>Or by adding them to the resource for extensions loaded by default:</p>

<pre>  URxvt.perl-ext-common: default,selection-autotransform
</pre>
<p>Extensions may add additional resources and &quot;actions&quot;, i.e., methods which can be bound to a key and invoked by the user. An extension can define the resources it support using so called META comments, described below. Similarly to builtin resources, extension resources can also be specified on the command line as long options (with &quot;.&quot; replaced by &quot;-&quot;), in which case the corresponding extension is loaded automatically. For this to work the extension <b>must</b> define META comments for its resources.</p> <h2>API DOCUMENTATION</h2> <h3>General API Considerations</h3>
<p>All objects (such as terminals, time watchers etc.) are typical reference-to-hash objects. The hash can be used to store anything you like. All members starting with an underscore (such as &quot;_ptr&quot; or &quot;_hook&quot;) are reserved for internal uses and <b>MUST NOT</b> be accessed or modified).</p>
<p>When objects are destroyed on the C++ side, the perl object hashes are emptied, so its best to store related objects such as time watchers and the like inside the terminal object so they get destroyed as soon as the terminal is destroyed.</p>
<p>Argument names also often indicate the type of a parameter. Here are some hints on what they mean:</p>
<dl> 
<dt>$text</dt> 
<dd>Rxvt-unicode's special way of encoding text, where one &quot;unicode&quot; character always represents one screen cell. See ROW_t for a discussion of this format.</dd> 
<dt>$string</dt> 
<dd>A perl text string, with an emphasis on <i>text</i>. It can store all unicode characters and is to be distinguished with text encoded in a specific encoding (often locale-specific) and binary data.</dd> 
<dt>$octets</dt> 
<dd>Either binary data or - more common - a text string encoded in a locale-specific way.</dd> 
<dt>$keysym</dt> 
<dd>an integer that is a valid X11 keysym code. You can convert a string into a keysym and viceversa by using &quot;XStringToKeysym&quot; and &quot;XKeysymToString&quot;.</dd>
</dl> <h3>Extension Objects</h3>
<p>Every perl extension is a perl class. A separate perl object is created for each terminal, and each terminal has its own set of extension objects, which are passed as the first parameter to hooks. So extensions can use their $self object without having to think about clashes with other extensions or other terminals, with the exception of methods and members that begin with an underscore character &quot;_&quot;: these are reserved for internal use.</p>
<p>Although it isn't a &quot;urxvt::term&quot; object, you can call all methods of the &quot;urxvt::term&quot; class on this object.</p>
<p>Additional methods only supported for extension objects are described in the &quot;urxvt::extension&quot; section below.</p> <h3>META comments</h3>
<p>Rxvt-unicode recognizes special meta comments in extensions that define different types of metadata. These comments are scanned whenever a terminal is created and are typically used to autoload extensions when their resources or command line parameters are used.</p>
<p>Currently, it recognises these comments below. Individual components are separated by colons (&quot;:&quot;), and should not contain colons themselves - there is also currently no escaping mechanism provided for this.</p>
<dl> 
<dt>#:META:RESOURCE:name:type:desc</dt> 
<dd>The RESOURCE comment defines a resource used by the extension, where &quot;name&quot; is the resource name, &quot;type&quot; is the resource type, &quot;boolean&quot; or &quot;string&quot;, and &quot;desc&quot; is the resource description. <p>The extension will be autoloaded when this resource is specified or used as a command line parameter.</p> <p>Example: matcher provides the &quot;matcher.launcher&quot; resource by having this comment:</p>  <pre>   #:META:RESOURCE:%.launcher:string:default launcher command
    </pre> <p>Example: load this extension when the &quot;-tr&quot; command line option or resource name is used.</p>  <pre>   #:META:RESOURCE:tr:boolean:set root pixmap as background
    </pre> </dd> 
<dt>#:META:OSC:number:desc</dt> 
<dd>The OSC comment specifies an OSC sequence, where &quot;number&quot; is the numerical OSC code and &quot;desc&quot; is a short description that is currently unused. <p>This will cause the extension to be autoloaded when the OSC sequence is used for the first time.</p> <p>Note that autoloading carries some extra responsibilities with it: although the terminal cannot really protect itself against malicious sources of command sequences, therefore relying on the programs running <i>inside</i> to sanitize data that they output, it is very common for programs to emit command sequences from untrusted sources.</p> <p>While this means that extensions should, as a defense-in-depth mechanism, always consider whether OSC sequences are safe, autoloading automatically exposes any autoloaded extension in all terminal windows, so extra care should be taken.</p> <p>Example: the background extension registers OSC 20 like this:</p>  <pre>   #:META:OSC:20:change/query background image
    </pre> </dd> 
<dt>#:META:OSC_PERL:prefix:desc</dt> 
<dd>The same as the OSC comment, but for the Perl OSC sequence (777). The &quot;prefix&quot; should be unique among extensions, of course, which is most easily arranged by using the extension name, although this is not required. <p>Example: the overlay-osc extension registers its Perl OSC like this:</p>  <pre>   #:META:OSC_PERL:overlay:man overlay-osc
    </pre> </dd>
</dl> <h3>Hooks</h3>
<p>The following subroutines can be declared in extension files, and will be called whenever the relevant event happens.</p>
<p>The first argument passed to them is an extension object as described in the in the &quot;Extension Objects&quot; section.</p>
<p><b>All</b> of these hooks must return a boolean value. If any of the called hooks returns true, then the event counts as being <i>consumed</i>, and the relevant action might not be carried out by the C++ code.</p>
<p><i>When in doubt, return a false value (preferably </i><i>&quot;()&quot;</i><i>).</i></p>
<dl> 
<dt>on_attach $term</dt> 
<dd>Called when an extension package is attached to a running terminal instance. Must return true in all cases, and runs with the same limitations as &quot;on_init&quot;. <p>Unlike &quot;on_init&quot; or &quot;on_start&quot;, this is called when the extension is attached to a terminal, regardless of whether the extension is loaded before or after the terminal is started. Extensions that need to do something before they work can do it in this callback, as opposed to e.g. &quot;on_init&quot;, which might not be called.</p> </dd> 
<dt>on_init $term</dt> 
<dd>Called after a new terminal object has been initialized, but before windows are created or the command gets run. Most methods are unsafe to call or deliver senseless data, as terminal size and other characteristics have not yet been determined. You can safely query and change resources and options, though. For many purposes the &quot;on_start&quot; hook is a better place.</dd> 
<dt>on_start $term</dt> 
<dd>Called at the very end of initialisation of a new terminal, just before trying to map (display) the toplevel and returning to the main loop.</dd> 
<dt>on_destroy $term</dt> 
<dd>Called whenever something tries to destroy terminal, when the terminal is still fully functional (not for long, though).</dd> 
<dt>on_reset $term</dt> 
<dd>Called after the screen is &quot;reset&quot; for any reason, such as resizing or control sequences. Here is where you can react on changes to size-related variables.</dd> 
<dt>on_child_start $term, $pid</dt> 
<dd>Called just after the child process has been &quot;fork&quot;ed.</dd> 
<dt>on_child_exit $term, $status</dt> 
<dd>Called just after the child process has exited. $status is the status from &quot;waitpid&quot;.</dd> 
<dt>on_sel_make $term, $eventtime</dt> 
<dd>Called whenever a selection has been made by the user, but before the selection text is copied, so changes to the beginning, end or type of the selection will be honored. <p>Returning a true value aborts selection making by urxvt, in which case you have to make a selection yourself by calling &quot;$term-&gt;selection_grab&quot;.</p> </dd> 
<dt>on_sel_grab $term, $eventtime</dt> 
<dd>Called whenever a selection has been copied, but before the selection is requested from the server. The selection text can be queried and changed by calling &quot;$term-&gt;selection&quot;. <p>Returning a true value aborts selection grabbing. It will still be highlighted.</p> </dd> 
<dt>on_sel_extend $term</dt> 
<dd>Called whenever the user tries to extend the selection (e.g. with a double click) and is either supposed to return false (normal operation), or should extend the selection itself and return true to suppress the built-in processing. This can happen multiple times, as long as the callback returns true, it will be called on every further click by the user and is supposed to enlarge the selection more and more, if possible. <p>See the <i>selection</i> example extension.</p> </dd> 
<dt>on_view_change $term, $offset</dt> 
<dd>Called whenever the view offset changes, i.e. the user or program scrolls. Offset 0 means display the normal terminal, positive values show this many lines of scrollback.</dd> 
<dt>on_scroll_back $term, $lines, $saved</dt> 
<dd>Called whenever lines scroll out of the terminal area into the scrollback buffer. $lines is the number of lines scrolled out and may be larger than the scroll back buffer or the terminal. <p>It is called before lines are scrolled out (so rows 0 .. min ($lines - 1, $nrow - 1) represent the lines to be scrolled out). $saved is the total number of lines that will be in the scrollback buffer.</p> </dd> 
<dt>on_osc_seq $term, $op, $args, $resp</dt> 
<dd>Called on every OSC sequence and can be used to suppress it or modify its behaviour. The default should be to return an empty list. A true value suppresses execution of the request completely. Make sure you don't get confused by recursive invocations when you output an OSC sequence within this callback. <p>&quot;on_osc_seq_perl&quot; should be used for new behaviour.</p> </dd> 
<dt>on_osc_seq_perl $term, $args, $resp</dt> 
<dd>Called whenever the <b>ESC ] 777 ; prefix ; string ST</b> command sequence (OSC = operating system command) is processed. Cursor position and other state information is up-to-date when this happens. For interoperability, the argument should start with the extension name (sans -osc) or some other suitable prefix, and a semicolon, to distinguish it from commands for other extensions. <p>For example, &quot;overlay-osc&quot; uses this:</p>  <pre>   sub on_osc_seq_perl {
      my ($self, $osc, $resp) = @_;
      return unless $osc =~ s/^overlay;//;
      ... process remaining $osc string
   }
    </pre> <p>Be careful not ever to trust (in a security sense) the data you receive, as its source can not easily be controlled (e-mail content, messages from other users on the same system etc.).</p> <p>For responses, $resp contains the end-of-args separator used by the sender.</p> </dd> 
<dt>on_add_lines $term, $string</dt> 
<dd>Called whenever text is about to be output, with the text as argument. You can filter/change and output the text yourself by returning a true value and calling &quot;$term-&gt;scr_add_lines&quot; yourself. Please note that this might be very slow, however, as your hook is called for <b>all</b> text being output.</dd> 
<dt>on_tt_write $term, $octets</dt> 
<dd>Called whenever some data is written to the tty/pty and can be used to suppress or filter tty input.</dd> 
<dt>on_tt_paste $term, $octets</dt> 
<dd>Called whenever text is about to be pasted, with the text as argument. You can filter/change and paste the text yourself by returning a true value and calling &quot;$term-&gt;tt_paste&quot; yourself. $octets is locale-encoded.</dd> 
<dt>on_line_update $term, $row</dt> 
<dd>Called whenever a line was updated or changed. Can be used to filter screen output (e.g. underline urls or other useless stuff). Only lines that are being shown will be filtered, and, due to performance reasons, not always immediately. <p>The row number is always the topmost row of the line if the line spans multiple rows.</p> <p>Please note that, if you change the line, then the hook might get called later with the already-modified line (e.g. if unrelated parts change), so you cannot just toggle rendition bits, but only set them.</p> </dd> 
<dt>on_refresh_begin $term</dt> 
<dd>Called just before the screen gets redrawn. Can be used for overlay or similar effects by modifying the terminal contents in refresh_begin, and restoring them in refresh_end. The built-in overlay and selection display code is run after this hook, and takes precedence.</dd> 
<dt>on_refresh_end $term</dt> 
<dd>Called just after the screen gets redrawn. See &quot;on_refresh_begin&quot;.</dd> 
<dt>on_action $term, $string</dt> 
<dd>Called whenever an action is invoked for the corresponding extension (e.g. via a &quot;extension:string&quot; builtin action bound to a key, see description of the <b>keysym</b> resource in the <b><a href="/docs/linux/man/1-urxvt/">urxvt</a></b>(1) manpage). The event is simply the action string. Note that an action event is always associated to a single extension.</dd> 
<dt>on_user_command $term, $string *DEPRECATED*</dt> 
<dd>Called whenever a user-configured event is being activated (e.g. via a &quot;perl:string&quot; action bound to a key, see description of the <b>keysym</b> resource in the <b><a href="/docs/linux/man/1-urxvt/">urxvt</a></b>(1) manpage). <p>The event is simply the action string. This interface is going away in preference to the &quot;on_action&quot; hook.</p> </dd> 
<dt>on_resize_all_windows $term, $new_width, $new_height</dt> 
<dd>Called just after the new window size has been calculated, but before windows are actually being resized or hints are being set. If this hook returns a true value, setting of the window hints is being skipped.</dd> 
<dt>on_x_event $term, $event</dt> 
<dd>Called on every X event received on the vt window (and possibly other windows). Should only be used as a last resort. Most event structure members are not passed.</dd> 
<dt>on_root_event $term, $event</dt> 
<dd>Like &quot;on_x_event&quot;, but is called for events on the root window.</dd> 
<dt>on_focus_in $term</dt> 
<dd>Called whenever the window gets the keyboard focus, before rxvt-unicode does focus in processing.</dd> 
<dt>on_focus_out $term</dt> 
<dd>Called whenever the window loses keyboard focus, before rxvt-unicode does focus out processing.</dd> 
<dt>on_configure_notify $term, $event</dt> 
 
<dt>on_property_notify $term, $event</dt> 
 
<dt>on_key_press $term, $event, $keysym, $octets</dt> 
 
<dt>on_key_release $term, $event, $keysym</dt> 
 
<dt>on_button_press $term, $event</dt> 
 
<dt>on_button_release $term, $event</dt> 
 
<dt>on_motion_notify $term, $event</dt> 
 
<dt>on_map_notify $term, $event</dt> 
 
<dt>on_unmap_notify $term, $event</dt> 
<dd>Called whenever the corresponding X event is received for the terminal. If the hook returns true, then the event will be ignored by rxvt-unicode. <p>The event is a hash with most values as named by Xlib (see the XEvent manpage), with the additional members &quot;row&quot; and &quot;col&quot;, which are the (real, not screen-based) row and column under the mouse cursor.</p> <p>&quot;on_key_press&quot; additionally receives the string rxvt-unicode would output, if any, in locale-specific encoding.</p> </dd> 
<dt>on_client_message $term, $event</dt> 
 
<dt>on_wm_protocols $term, $event</dt> 
 
<dt>on_wm_delete_window $term, $event</dt> 
<dd>Called when various types of ClientMessage events are received (all with format=32, WM_PROTOCOLS or WM_PROTOCOLS:WM_DELETE_WINDOW).</dd> 
<dt>on_bell $term</dt> 
<dd>Called on receipt of a bell character.</dd>
</dl> <h3>Variables in the &quot;urxvt&quot; Package</h3>
<dl> 
<dt>$urxvt::LIBDIR</dt> 
<dd>The rxvt-unicode library directory, where, among other things, the perl modules and scripts are stored.</dd> 
<dt>$urxvt::RESCLASS, $urxvt::RESCLASS</dt> 
<dd>The resource class and name rxvt-unicode uses to look up X resources.</dd> 
<dt>$urxvt::RXVTNAME</dt> 
<dd>The basename of the installed binaries, usually &quot;urxvt&quot;.</dd> 
<dt>$urxvt::TERM</dt> 
<dd>The current terminal. This variable stores the current &quot;urxvt::term&quot; object, whenever a callback/hook is executing.</dd> 
<dt>@urxvt::TERM_INIT</dt> 
<dd>All code references in this array will be called as methods of the next newly created &quot;urxvt::term&quot; object (during the &quot;on_init&quot; phase). The array gets cleared before the code references that were in it are being executed, so references can push themselves onto it again if they so desire. <p>This complements to the perl-eval command line option, but gets executed first.</p> </dd> 
<dt>@urxvt::TERM_EXT</dt> 
<dd>Works similar to @TERM_INIT, but contains perl package/class names, which get registered as normal extensions after calling the hooks in @TERM_INIT but before other extensions. Gets cleared just like @TERM_INIT.</dd>
</dl> <h3>Functions in the &quot;urxvt&quot; Package</h3>
<dl> 
<dt>urxvt::fatal $errormessage</dt> 
<dd>Fatally aborts execution with the given error message (which should include a trailing newline). Avoid at all costs! The only time this is acceptable (and useful) is in the init hook, where it prevents the terminal from starting up.</dd> 
<dt>urxvt::warn $string</dt> 
<dd>Calls &quot;rxvt_warn&quot; with the given string which should include a trailing newline. The module also overwrites the &quot;warn&quot; builtin with a function that calls this function. <p>Using this function has the advantage that its output ends up in the correct place, e.g. on stderr of the connecting urxvtc client.</p> <p>Messages have a size limit of 1023 bytes currently.</p> </dd> 
<dt>@terms = urxvt::termlist</dt> 
<dd>Returns all urxvt::term objects that exist in this process, regardless of whether they are started, being destroyed etc., so be careful. Only term objects that have perl extensions attached will be returned (because there is no urxvt::term object associated with others).</dd> 
<dt>$time = urxvt::NOW</dt> 
<dd>Returns the &quot;current time&quot; (as per the event loop).</dd> 
<dt>urxvt::CurrentTime</dt> 
 
<dt>urxvt::ShiftMask, LockMask, ControlMask, Mod1Mask, Mod2Mask, Mod3Mask, Mod4Mask, Mod5Mask, Button1Mask, Button2Mask, Button3Mask, Button4Mask, Button5Mask, AnyModifier</dt> 
 
<dt>urxvt::NoEventMask, KeyPressMask, KeyReleaseMask, ButtonPressMask, ButtonReleaseMask, EnterWindowMask, LeaveWindowMask, PointerMotionMask, PointerMotionHintMask, Button1MotionMask, Button2MotionMask, Button3MotionMask, Button4MotionMask, Button5MotionMask, ButtonMotionMask, KeymapStateMask, ExposureMask, VisibilityChangeMask, StructureNotifyMask, ResizeRedirectMask, SubstructureNotifyMask, SubstructureRedirectMask, FocusChangeMask, PropertyChangeMask, ColormapChangeMask, OwnerGrabButtonMask</dt> 
 
<dt>urxvt::KeyPress, KeyRelease, ButtonPress, ButtonRelease, MotionNotify, EnterNotify, LeaveNotify, FocusIn, FocusOut, KeymapNotify, Expose, GraphicsExpose, NoExpose, VisibilityNotify, CreateNotify, DestroyNotify, UnmapNotify, MapNotify, MapRequest, ReparentNotify, ConfigureNotify, ConfigureRequest, GravityNotify, ResizeRequest, CirculateNotify, CirculateRequest, PropertyNotify, SelectionClear, SelectionRequest, SelectionNotify, ColormapNotify, ClientMessage, MappingNotify</dt> 
<dd>Various constants for use in X calls and event processing.</dd> 
<dt>urxvt::PrivMode_132, PrivMode_132OK, PrivMode_rVideo, PrivMode_relOrigin, PrivMode_Screen, PrivMode_Autowrap, PrivMode_aplCUR, PrivMode_aplKP, PrivMode_HaveBackSpace, PrivMode_BackSpace, PrivMode_ShiftKeys, PrivMode_VisibleCursor, PrivMode_MouseX10, PrivMode_MouseX11, PrivMode_scrollBar, PrivMode_TtyOutputInh, PrivMode_Keypress, PrivMode_smoothScroll, PrivMode_vt52, PrivMode_LFNL, PrivMode_MouseBtnEvent, PrivMode_MouseAnyEvent, PrivMode_BracketPaste, PrivMode_ExtMouseUTF8, PrivMode_ExtMouseUrxvt, PrivMode_BlinkingCursor, PrivMode_mouse_report, PrivMode_Default</dt> 
<dd>Constants for checking DEC private modes.</dd>
</dl> <h3>RENDITION</h3>
<p>Rendition bitsets contain information about colour, font, font styles and similar information for each screen cell.</p>
<p>The following &quot;macros&quot; deal with changes in rendition sets. You should never just create a bitset, you should always modify an existing one, as they contain important information required for correct operation of rxvt-unicode.</p>
<dl> 
<dt>$rend = urxvt::DEFAULT_RSTYLE</dt> 
<dd>Returns the default rendition, as used when the terminal is starting up or being reset. Useful as a base to start when creating renditions.</dd> 
<dt>$rend = urxvt::OVERLAY_RSTYLE</dt> 
<dd>Return the rendition mask used for overlays by default.</dd> 
<dt>$rendbit = urxvt::RS_Bold, urxvt::RS_Italic, urxvt::RS_Blink, urxvt::RS_RVid, urxvt::RS_Uline</dt> 
<dd>Return the bit that enabled bold, italic, blink, reverse-video and underline, respectively. To enable such a style, just logically OR it into the bitset.</dd> 
<dt>$foreground = urxvt::GET_BASEFG $rend</dt> 
 
<dt>$background = urxvt::GET_BASEBG $rend</dt> 
<dd>Return the foreground/background colour index, respectively.</dd> 
<dt>$rend = urxvt::SET_FGCOLOR $rend, $new_colour</dt> 
 
<dt>$rend = urxvt::SET_BGCOLOR $rend, $new_colour</dt> 
 
<dt>$rend = urxvt::SET_COLOR $rend, $new_fg, $new_bg</dt> 
<dd>Replace the foreground/background colour in the rendition mask with the specified one.</dd> 
<dt>$value = urxvt::GET_CUSTOM $rend</dt> 
<dd>Return the &quot;custom&quot; value: Every rendition has 5 bits for use by extensions. They can be set and changed as you like and are initially zero.</dd> 
<dt>$rend = urxvt::SET_CUSTOM $rend, $new_value</dt> 
<dd>Change the custom value.</dd>
</dl> <h3>The &quot;urxvt::term::extension&quot; class</h3>
<p>Each extension attached to a terminal object is represented by a &quot;urxvt::term::extension&quot; object.</p>
<p>You can use these objects, which are passed to all callbacks to store any state related to the terminal and extension instance.</p>
<p>The methods (And data members) documented below can be called on extension objects, in addition to call methods documented for the &lt;urxvt::term&gt; class.</p>
<dl> 
<dt>$urxvt_term = $self-&gt;{term}</dt> 
<dd>Returns the &quot;urxvt::term&quot; object associated with this instance of the extension. This member <i>must not</i> be changed in any way.</dd> 
<dt>$self-&gt;enable ($hook_name =&gt; $cb[, $hook_name =&gt; $cb..])</dt> 
<dd>Dynamically enable the given hooks (named without the &quot;on_&quot; prefix) for this extension, replacing any hook previously installed via &quot;enable&quot; in this extension. <p>This is useful when you want to overwrite time-critical hooks only temporarily.</p> <p>To install additional callbacks for the same hook, you can use the &quot;on&quot; method of the &quot;urxvt::term&quot; class.</p> </dd> 
<dt>$self-&gt;disable ($hook_name[, $hook_name..])</dt> 
<dd>Dynamically disable the given hooks.</dd> 
<dt>$guard = $self-&gt;on ($hook_name =&gt; $cb[, $hook_name =&gt; $cb..])</dt> 
<dd>Similar to the &quot;enable&quot; enable, but installs additional callbacks for the given hook(s) (that is, it doesn't replace existing callbacks), and returns a guard object. When the guard object is destroyed the callbacks are disabled again.</dd> 
<dt>$self-&gt;bind_action ($hotkey, $action)</dt> 
 
<dt>$self-&gt;x_resource ($pattern)</dt> 
 
<dt>$self-&gt;x_resource_boolean ($pattern)</dt> 
<dd>These methods support an additional &quot;%&quot; prefix for $action or $pattern when called on an extension object, compared to the &quot;urxvt::term&quot; methods of the same name - see the description of these methods in the &quot;urxvt::term&quot; class for details.</dd>
</dl> <h3>The &quot;urxvt::anyevent&quot; Class</h3>
<p>The sole purpose of this class is to deliver an interface to the &quot;AnyEvent&quot; module - any module using it will work inside urxvt without further programming. The only exception is that you cannot wait on condition variables, but non-blocking condvar use is ok.</p>
<p>In practical terms this means is that you cannot use blocking APIs, but the non-blocking variant should work.</p> <h3>The &quot;urxvt::term&quot; Class</h3>
<dl> 
<dt>$term = new urxvt::term $envhashref, $rxvtname, [arg...]</dt> 
<dd>Creates a new terminal, very similar as if you had started it with system &quot;$rxvtname, arg...&quot;. $envhashref must be a reference to a %ENV-like hash which defines the environment of the new terminal. <p>Croaks (and probably outputs an error message) if the new instance couldn't be created. Returns &quot;undef&quot; if the new instance didn't initialise perl, and the terminal object otherwise. The &quot;init&quot; and &quot;start&quot; hooks will be called before this call returns, and are free to refer to global data (which is race free).</p> </dd> 
<dt>$term-&gt;destroy</dt> 
<dd>Destroy the terminal object (close the window, free resources etc.). Please note that urxvt will not exit as long as any event watchers (timers, io watchers) are still active.</dd> 
<dt>$term-&gt;exec_async ($cmd[, @args])</dt> 
<dd>Works like the combination of the &quot;fork&quot;/&quot;exec&quot; builtins, which executes (&quot;starts&quot;) programs in the background. This function takes care of setting the user environment before exec'ing the command (e.g. &quot;PATH&quot;) and should be preferred over explicit calls to &quot;exec&quot; or &quot;system&quot;. <p>It also sets the &quot;URXVT_EXT_WINDOWID&quot; environment variable to the window ID of the terminal (&quot;$self-&gt;parent&quot;), similar to the &quot;WINDOWID&quot; variable set for the process spawned inside the terminal.</p> <p>Returns the pid of the subprocess or &quot;undef&quot; on error.</p> </dd> 
<dt>$isset = $term-&gt;option ($optval[, $set])</dt> 
<dd>Returns true if the option specified by $optval is enabled, and optionally change it. All option values are stored by name in the hash %urxvt::OPTION. Options not enabled in this binary are not in the hash. <p>Here is a likely non-exhaustive list of option names, please see the source file <i>/src/optinc.h</i> to see the actual list:</p>  <pre> borderLess buffered console cursorBlink cursorUnderline hold iconic
 insecure intensityStyles iso14755 iso14755_52 jumpScroll loginShell
 mapAlert meta8 mouseWheelScrollPage override_redirect pastableTabs
 pointerBlank reverseVideo scrollBar scrollBar_floating scrollBar_right
 scrollTtyKeypress scrollTtyOutput scrollWithBuffer secondaryScreen
 secondaryScroll skipBuiltinGlyphs skipScroll transparent tripleclickwords
 urgentOnBell utmpInhibit visualBell disablePasteBrackets
    </pre> </dd> 
<dt>$value = $term-&gt;resource ($name[, $newval])</dt> 
<dd>Returns the current resource value associated with a given name and optionally sets a new value. Setting values is most useful in the &quot;init&quot; hook. Unset resources are returned and accepted as &quot;undef&quot;. <p>The new value must be properly encoded to a suitable character encoding before passing it to this method. Similarly, the returned value may need to be converted from the used encoding to text.</p> <p>Resource names are as defined in <i>src/rsinc.h</i>. Colours can be specified as resource names of the form &quot;color+&lt;index&gt;&quot;, e.g. &quot;color+5&quot;. (will likely change).</p> <p>Please note that resource strings will currently only be freed when the terminal is destroyed, so changing options frequently will eat memory.</p> <p>Here is a likely non-exhaustive list of resource names, not all of which are supported in every build, please see the source file <i>/src/rsinc.h</i> to see the actual list:</p>  <pre>  answerbackstring backgroundPixmap backspace_key blurradius
  boldFont boldItalicFont borderLess buffered chdir color cursorBlink
  cursorUnderline cutchars delete_key depth display_name embed ext_bwidth
  fade font geometry hold iconName iconfile imFont imLocale inputMethod
  insecure int_bwidth intensityStyles iso14755 iso14755_52 italicFont
  jumpScroll letterSpace lineSpace loginShell mapAlert meta8 modifier
  mouseWheelScrollPage name override_redirect pastableTabs path perl_eval
  perl_ext_1 perl_ext_2 perl_lib pointerBlank pointerBlankDelay
  preeditType print_pipe pty_fd reverseVideo saveLines scrollBar
  scrollBar_align scrollBar_floating scrollBar_right scrollBar_thickness
  scrollTtyKeypress scrollTtyOutput scrollWithBuffer scrollstyle
  secondaryScreen secondaryScroll shade skipBuiltinGlyphs skipScroll
  term_name title transient_for transparent tripleclickwords urgentOnBell
  utmpInhibit visualBell rewrapMode disablePasteBrackets
    </pre> </dd> 
<dt>$value = $term-&gt;x_resource ($pattern)</dt> 
<dd>Returns the X-Resource for the given pattern, excluding the program or class name, i.e. &quot;$term-&gt;x_resource (&quot;boldFont&quot;)&quot; should return the same value as used by this instance of rxvt-unicode. Returns &quot;undef&quot; if no resource with that pattern exists. <p>Extensions that define extra resources also need to call this method to access their values.</p> <p>If the method is called on an extension object (basically, from an extension), then the special prefix &quot;%.&quot; will be replaced by the name of the extension and a dot, and the lone string &quot;%&quot; will be replaced by the extension name itself. This makes it possible to code extensions so you can rename them and get a new set of resources without having to change the actual code.</p> <p>This method should only be called during the &quot;on_start&quot; hook, as there is only one resource database per display, and later invocations might return the wrong resources.</p> </dd> 
<dt>$value = $term-&gt;x_resource_boolean ($pattern)</dt> 
<dd>Like &quot;x_resource&quot;, above, but interprets the string value as a boolean and returns 1 for true values, 0 for false values and &quot;undef&quot; if the resource or option isn't specified. <p>You should always use this method to parse boolean resources.</p> </dd> 
<dt>$action = $term-&gt;lookup_keysym ($keysym, $state)</dt> 
<dd>Returns the action bound to key combination &quot;($keysym, $state)&quot;, if a binding for it exists, and &quot;undef&quot; otherwise.</dd> 
<dt>$success = $term-&gt;bind_action ($key, $action)</dt> 
<dd>Adds a key binding exactly as specified via a &quot;keysym&quot; resource. See the &quot;keysym&quot; resource in the <b><a href="/docs/linux/man/1-urxvt/">urxvt</a></b>(1) manpage. <p>To add default bindings for actions, an extension should call &quot;-&gt;bind_action&quot; in its &quot;init&quot; hook for every such binding. Doing it in the &quot;init&quot; hook allows users to override or remove the binding again.</p> <p>Example: the &quot;searchable-scrollback&quot; by default binds itself on &quot;Meta-s&quot;, using &quot;$self-&gt;bind_action&quot;, which calls &quot;$term-&gt;bind_action&quot;.</p>  <pre>   sub init {
      my ($self) = @_;
      $self-&gt;bind_action (&quot;M-s&quot; =&gt; &quot;%:start&quot;);
   }
    </pre> </dd> 
<dt>$rend = $term-&gt;rstyle ([$new_rstyle])</dt> 
<dd>Return and optionally change the current rendition. Text that is output by the terminal application will use this style.</dd> 
<dt>($row, $col) = $term-&gt;screen_cur ([$row, $col])</dt> 
<dd>Return the current coordinates of the text cursor position and optionally set it (which is usually bad as applications don't expect that).</dd> 
<dt>($row, $col) = $term-&gt;selection_mark ([$row, $col])</dt> 
 
<dt>($row, $col) = $term-&gt;selection_beg ([$row, $col])</dt> 
 
<dt>($row, $col) = $term-&gt;selection_end ([$row, $col])</dt> 
<dd>Return the current values of the selection mark, begin or end positions. <p>When arguments are given, then the selection coordinates are set to $row and $col, and the selection screen is set to the current screen.</p> </dd> 
<dt>$screen = $term-&gt;selection_screen ([$screen])</dt> 
<dd>Returns the current selection screen, and then optionally sets it.</dd> 
<dt>$term-&gt;selection_make ($eventtime[, $rectangular])</dt> 
<dd>Tries to make a selection as set by &quot;selection_beg&quot; and &quot;selection_end&quot;. If $rectangular is true (default: false), a rectangular selection will be made. This is the preferred function to make a selection.</dd> 
<dt>$success = $term-&gt;selection_grab ($eventtime[, $clipboard])</dt> 
<dd>Try to acquire ownership of the primary (clipboard if $clipboard is true) selection from the server. The corresponding text can be set with the next method. No visual feedback will be given. This function is mostly useful from within &quot;on_sel_grab&quot; hooks.</dd> 
<dt>$oldtext = $term-&gt;selection ([$newtext, $clipboard])</dt> 
<dd>Return the current selection (clipboard if $clipboard is true) text and optionally replace it by $newtext.</dd> 
<dt>$term-&gt;selection_clear ([$clipboard])</dt> 
<dd>Revoke ownership of the primary (clipboard if $clipboard is true) selection.</dd> 
<dt>$term-&gt;overlay_simple ($x, $y, $text)</dt> 
<dd>Create a simple multi-line overlay box. See the next method for details.</dd> 
<dt>$term-&gt;overlay ($x, $y, $width, $height[, $rstyle[, $border]])</dt> 
<dd>Create a new (empty) overlay at the given position with the given width/height. $rstyle defines the initial rendition style (default: &quot;OVERLAY_RSTYLE&quot;). <p>If $border is 2 (default), then a decorative border will be put around the box.</p> <p>If either $x or $y is negative, then this is counted from the right/bottom side, respectively.</p> <p>This method returns an urxvt::overlay object. The overlay will be visible as long as the perl object is referenced.</p> <p>The methods currently supported on &quot;urxvt::overlay&quot; objects are:</p> </dd>
</dl> <dl> 
<dt>$overlay-&gt;set ($x, $y, $text[, $rend])</dt> 
<dd>Similar to &quot;$term-&gt;ROW_t&quot; and &quot;$term-&gt;ROW_r&quot; in that it puts text in rxvt-unicode's special encoding and an array of rendition values at a specific position inside the overlay. <p>If $rend is missing, then the rendition will not be changed.</p> </dd> 
<dt>$overlay-&gt;hide</dt> 
<dd>If visible, hide the overlay, but do not destroy it.</dd> 
<dt>$overlay-&gt;show</dt> 
<dd>If hidden, display the overlay again.</dd>
</dl> 
<dl> 
<dt>$popup = $term-&gt;popup ($event)</dt> 
<dd>Creates a new &quot;urxvt::popup&quot; object that implements a popup menu. The $event <i>must</i> be the event causing the menu to pop up (a button event, currently).</dd> 
<dt>$cellwidth = $term-&gt;strwidth ($string)</dt> 
<dd>Returns the number of screen-cells this string would need. Correctly accounts for wide and combining characters.</dd> 
<dt>$octets = $term-&gt;locale_encode ($string)</dt> 
<dd>Convert the given text string into the corresponding locale encoding. Returns &quot;undef&quot; if $string is &quot;undef&quot;.</dd> 
<dt>$string = $term-&gt;locale_decode ($octets)</dt> 
<dd>Convert the given locale-encoded octets into a perl string. Returns &quot;undef&quot; if $octets is &quot;undef&quot;.</dd> 
<dt>$term-&gt;scr_xor_span ($beg_row, $beg_col, $end_row, $end_col[, $rstyle])</dt> 
<dd>XORs the rendition values in the given span with the provided value (default: &quot;RS_RVid&quot;), which <i>MUST NOT</i> contain font styles. Useful in refresh hooks to provide effects similar to the selection.</dd> 
<dt>$term-&gt;scr_xor_rect ($beg_row, $beg_col, $end_row, $end_col[, $rstyle1[, $rstyle2]])</dt> 
<dd>Similar to &quot;scr_xor_span&quot;, but xors a rectangle instead. Trailing whitespace will additionally be xored with the $rstyle2, which defaults to &quot;RS_RVid | RS_Uline&quot;, which removes reverse video again and underlines it instead. Both styles <i>MUST NOT</i> contain font styles.</dd> 
<dt>$term-&gt;scr_bell</dt> 
<dd>Ring the bell!</dd> 
<dt>$term-&gt;scr_add_lines ($string)</dt> 
<dd>Write the given text string to the screen, as if output by the application running inside the terminal. It may not contain command sequences (escape codes - see &quot;cmd_parse&quot; for that), but is free to use line feeds, carriage returns and tabs. The string is a normal text string, not in locale-dependent encoding. <p>Normally its not a good idea to use this function, as programs might be confused by changes in cursor position or scrolling. Its useful inside a &quot;on_add_lines&quot; hook, though.</p> </dd> 
<dt>$term-&gt;scr_change_screen ($screen)</dt> 
<dd>Switch to given screen - 0 primary, 1 secondary.</dd> 
<dt>$term-&gt;cmd_parse ($octets)</dt> 
<dd>Similar to &quot;scr_add_lines&quot;, but the argument must be in the locale-specific encoding of the terminal and can contain command sequences (escape codes) that will be interpreted.</dd> 
<dt>$term-&gt;tt_write ($octets)</dt> 
<dd>Write the octets given in $octets to the tty (i.e. as user input to the program, see &quot;cmd_parse&quot; for the opposite direction). To pass characters instead of octets, you should convert your strings first to the locale-specific encoding using &quot;$term-&gt;locale_encode&quot;.</dd> 
<dt>$term-&gt;tt_write_user_input ($octets)</dt> 
<dd>Like &quot;tt_write&quot;, but should be used when writing strings in response to the user pressing a key, to invoke the additional actions requested by the user for that case (&quot;tt_write&quot; doesn't do that). <p>The typical use case would be inside &quot;on_action&quot; hooks.</p> </dd> 
<dt>$term-&gt;tt_paste ($octets)</dt> 
<dd>Write the octets given in $octets to the tty as a paste, converting NL to CR and bracketing the data with control sequences if bracketed paste mode is set.</dd> 
<dt>$old_events = $term-&gt;pty_ev_events ([$new_events])</dt> 
<dd>Replaces the event mask of the pty watcher by the given event mask. Can be used to suppress input and output handling to the pty/tty. See the description of &quot;urxvt::timer-&gt;events&quot;. Make sure to always restore the previous value.</dd> 
<dt>$fd = $term-&gt;pty_fd</dt> 
<dd>Returns the master file descriptor for the pty in use, or -1 if no pty is used.</dd> 
<dt>$windowid = $term-&gt;parent</dt> 
<dd>Return the window id of the toplevel window.</dd> 
<dt>$windowid = $term-&gt;vt</dt> 
<dd>Return the window id of the terminal window.</dd> 
<dt>$term-&gt;vt_emask_add ($x_event_mask)</dt> 
<dd>Adds the specified events to the vt event mask. Useful e.g. when you want to receive pointer events all the times:  <pre>   $term-&gt;vt_emask_add (urxvt::PointerMotionMask);
    </pre> </dd> 
<dt>$term-&gt;set_urgency ($set)</dt> 
<dd>Enable/disable the urgency hint on the toplevel window.</dd> 
<dt>$term-&gt;focus_in</dt> 
 
<dt>$term-&gt;focus_out</dt> 
 
<dt>$term-&gt;key_press ($state, $keycode[, $time])</dt> 
 
<dt>$term-&gt;key_release ($state, $keycode[, $time])</dt> 
<dd>Deliver various fake events to to terminal.</dd> 
<dt>$window_width = $term-&gt;width ([$new_value])</dt> 
 
<dt>$window_height = $term-&gt;height ([$new_value])</dt> 
 
<dt>$font_width = $term-&gt;fwidth ([$new_value])</dt> 
 
<dt>$font_height = $term-&gt;fheight ([$new_value])</dt> 
 
<dt>$font_ascent = $term-&gt;fbase ([$new_value])</dt> 
 
<dt>$terminal_rows = $term-&gt;nrow ([$new_value])</dt> 
 
<dt>$terminal_columns = $term-&gt;ncol ([$new_value])</dt> 
 
<dt>$has_focus = $term-&gt;focus ([$new_value])</dt> 
 
<dt>$is_mapped = $term-&gt;mapped ([$new_value])</dt> 
 
<dt>$max_scrollback = $term-&gt;saveLines ([$new_value])</dt> 
 
<dt>$nrow_plus_saveLines = $term-&gt;total_rows ([$new_value])</dt> 
 
<dt>$topmost_scrollback_row = $term-&gt;top_row ([$new_value])</dt> 
<dd>Return various integers describing terminal characteristics. If an argument is given, changes the value and returns the previous one.</dd> 
<dt>$x_display = $term-&gt;display_id</dt> 
<dd>Return the DISPLAY used by rxvt-unicode.</dd> 
<dt>$lc_ctype = $term-&gt;locale</dt> 
<dd>Returns the LC_CTYPE category string used by this rxvt-unicode.</dd> 
<dt>$env = $term-&gt;env</dt> 
<dd>Returns a copy of the environment in effect for the terminal as a hashref similar to &quot;\%ENV&quot;.</dd> 
<dt>@envv = $term-&gt;envv</dt> 
<dd>Returns the environment as array of strings of the form &quot;VAR=VALUE&quot;.</dd> 
<dt>@argv = $term-&gt;argv</dt> 
<dd>Return the argument vector as this terminal, similar to @ARGV, but includes the program name as first element.</dd> 
<dt>$modifiermask = $term-&gt;ModLevel3Mask</dt> 
 
<dt>$modifiermask = $term-&gt;ModMetaMask</dt> 
 
<dt>$modifiermask = $term-&gt;ModNumLockMask</dt> 
<dd>Return the modifier masks corresponding to the &quot;ISO Level 3 Shift&quot; (often AltGr), the meta key (often Alt) and the num lock key, if applicable.</dd> 
<dt>$screen = $term-&gt;current_screen</dt> 
<dd>Returns the currently displayed screen (0 primary, 1 secondary).</dd> 
<dt>$cursor_is_hidden = $term-&gt;hidden_cursor</dt> 
<dd>Returns whether the cursor is currently hidden or not.</dd> 
<dt>$priv_modes = $term-&gt;priv_modes</dt> 
<dd>Returns a bitset with the state of DEC private modes. <p>Example:</p>  <pre>  if ($term-&gt;priv_modes &amp; urxvt::PrivMode_mouse_report) {
      # mouse reporting is turned on
  }
    </pre> </dd> 
<dt>$view_start = $term-&gt;view_start ([$newvalue])</dt> 
<dd>Returns the row number of the topmost displayed line and changes it, if an argument is given. Values greater than or equal to 0 display the terminal contents. Lower values scroll this many lines into the scrollback buffer.</dd> 
<dt>$term-&gt;want_refresh</dt> 
<dd>Requests a screen refresh. At the next opportunity, rxvt-unicode will compare the on-screen display with its stored representation. If they differ, it redraws the differences. <p>Used after changing terminal contents to display them.</p> </dd> 
<dt>$term-&gt;refresh_check</dt> 
<dd>Checks if a refresh has been requested and, if so, schedules one.</dd> 
<dt>$text = $term-&gt;ROW_t ($row_number[, $new_text[, $start_col]])</dt> 
<dd>Returns the text of the entire row with number $row_number. Row &quot;$term-&gt;top_row&quot; is the topmost terminal line, row &quot;$term-&gt;nrow-1&quot; is the bottommost terminal line. Nothing will be returned if a nonexistent line is requested. <p>If $new_text is specified, it will replace characters in the current line, starting at column $start_col (default 0), which is useful to replace only parts of a line. The font index in the rendition will automatically be updated.</p> <p>$text is in a special encoding: tabs and wide characters that use more than one cell when displayed are padded with $urxvt::NOCHAR (chr 65535) characters. Characters with combining characters and other characters that do not fit into the normal text encoding will be replaced with characters in the private use area.</p> <p>You have to obey this encoding when changing text. The advantage is that &quot;substr&quot; and similar functions work on screen cells and not on characters.</p> <p>The methods &quot;$term-&gt;special_encode&quot; and &quot;$term-&gt;special_decode&quot; can be used to convert normal strings into this encoding and vice versa.</p> </dd> 
<dt>$rend = $term-&gt;ROW_r ($row_number[, $new_rend[, $start_col]])</dt> 
<dd>Like &quot;$term-&gt;ROW_t&quot;, but returns an arrayref with rendition bitsets. Rendition bitsets contain information about colour, font, font styles and similar information. See also &quot;$term-&gt;ROW_t&quot;. <p>When setting rendition, the font mask will be ignored.</p> <p>See the section on RENDITION, above.</p> </dd> 
<dt>$length = $term-&gt;ROW_l ($row_number[, $new_length])</dt> 
<dd>Returns the number of screen cells that are in use (&quot;the line length&quot;). Unlike the urxvt core, this returns &quot;$term-&gt;ncol&quot; if the line is joined with the following one.</dd> 
<dt>$bool = $term-&gt;is_longer ($row_number)</dt> 
<dd>Returns true if the row is part of a multiple-row logical &quot;line&quot; (i.e. joined with the following row), which means all characters are in use and it is continued on the next row (and possibly a continuation of the previous row(s)).</dd> 
<dt>$line = $term-&gt;line ($row_number)</dt> 
<dd>Create and return a new &quot;urxvt::line&quot; object that stores information about the logical line that row $row_number is part of. It supports the following methods:</dd>
</dl> <dl> 
<dt>$text = $line-&gt;t ([$new_text])</dt> 
<dd>Returns or replaces the full text of the line, similar to &quot;ROW_t&quot;</dd> 
<dt>$rend = $line-&gt;r ([$new_rend])</dt> 
<dd>Returns or replaces the full rendition array of the line, similar to &quot;ROW_r&quot;</dd> 
<dt>$length = $line-&gt;l</dt> 
<dd>Returns the length of the line in cells, similar to &quot;ROW_l&quot;.</dd> 
<dt>$rownum = $line-&gt;beg</dt> 
 
<dt>$rownum = $line-&gt;end</dt> 
<dd>Return the row number of the first/last row of the line, respectively.</dd> 
<dt>$offset = $line-&gt;offset_of ($row, $col)</dt> 
<dd>Returns the character offset of the given row|col pair within the logical line. Works for rows outside the line, too, and returns corresponding offsets outside the string.</dd> 
<dt>($row, $col) = $line-&gt;coord_of ($offset)</dt> 
<dd>Translates a string offset into terminal coordinates again.</dd>
</dl> 
<dl> 
<dt>$text = $term-&gt;special_encode ($string)</dt> 
<dd>Converts a perl string into the special encoding used by rxvt-unicode, where one character corresponds to one screen cell. See &quot;$term-&gt;ROW_t&quot; for details.</dd> 
<dt>$string = $term-&gt;special_decode ($text)</dt> 
<dd>Converts rxvt-unicode's text representation into a perl string. See &quot;$term-&gt;ROW_t&quot; for details.</dd> 
<dt>$success = $term-&gt;grab_button ($button, $modifiermask[, $window = $term-&gt;vt])</dt> 
 
<dt>$term-&gt;ungrab_button ($button, $modifiermask[, $window = $term-&gt;vt])</dt> 
<dd>Register/unregister a synchronous button grab. See the XGrabButton manpage.</dd> 
<dt>$success = $term-&gt;grab ($eventtime[, $sync])</dt> 
<dd>Calls XGrabPointer and XGrabKeyboard in asynchronous (default) or synchronous ($sync is true). Also remembers the grab timestamp.</dd> 
<dt>$term-&gt;allow_events_async</dt> 
<dd>Calls XAllowEvents with AsyncBoth for the most recent grab.</dd> 
<dt>$term-&gt;allow_events_sync</dt> 
<dd>Calls XAllowEvents with SyncBoth for the most recent grab.</dd> 
<dt>$term-&gt;allow_events_replay</dt> 
<dd>Calls XAllowEvents with both ReplayPointer and ReplayKeyboard for the most recent grab.</dd> 
<dt>$term-&gt;ungrab</dt> 
<dd>Calls XUngrabPointer and XUngrabKeyboard for the most recent grab. Is called automatically on evaluation errors, as it is better to lose the grab in the error case as the session.</dd> 
<dt>$atom = $term-&gt;XInternAtom ($atom_name[, $only_if_exists])</dt> 
 
<dt>$atom_name = $term-&gt;XGetAtomName ($atom)</dt> 
 
<dt>@atoms = $term-&gt;XListProperties ($window)</dt> 
 
<dt>($type,$format,$octets) = $term-&gt;XGetWindowProperty ($window, $property)</dt> 
 
<dt>$term-&gt;XChangeProperty ($window, $property, $type, $format, $octets)</dt> 
 
<dt>$term-&gt;XDeleteProperty ($window, $property)</dt> 
 
<dt>$window = $term-&gt;DefaultRootWindow</dt> 
 
<dt>$term-&gt;XReparentWindow ($window, $parent, [$x, $y])</dt> 
 
<dt>$term-&gt;XMapWindow ($window)</dt> 
 
<dt>$term-&gt;XUnmapWindow ($window)</dt> 
 
<dt>$term-&gt;XMoveResizeWindow ($window, $x, $y, $width, $height)</dt> 
 
<dt>($x, $y, $child_window) = $term-&gt;XTranslateCoordinates ($src, $dst, $x, $y)</dt> 
 
<dt>$term-&gt;XChangeInput ($window, $add_events[, $del_events])</dt> 
 
<dt>$keysym = $term-&gt;XStringToKeysym ($string)</dt> 
 
<dt>$string = $term-&gt;XKeysymToString ($keysym)</dt> 
<dd>Various X or X-related functions. The $term object only serves as the source of the display, otherwise those functions map more-or-less directly onto the X functions of the same name.</dd>
</dl> <h3>The &quot;urxvt::popup&quot; Class</h3>
<dl> 
<dt>$popup-&gt;add_title ($title)</dt> 
<dd>Adds a non-clickable title to the popup.</dd> 
<dt>$popup-&gt;add_separator ([$sepchr])</dt> 
<dd>Creates a separator, optionally using the character given as $sepchr.</dd> 
<dt>$popup-&gt;add_button ($text, $cb)</dt> 
<dd>Adds a clickable button to the popup. $cb is called whenever it is selected.</dd> 
<dt>$popup-&gt;add_toggle ($text, $initial_value, $cb)</dt> 
<dd>Adds a toggle/checkbox item to the popup. The callback gets called whenever it gets toggled, with a boolean indicating its new value as its first argument.</dd> 
<dt>$popup-&gt;show</dt> 
<dd>Displays the popup (which is initially hidden).</dd>
</dl> <h3>The &quot;urxvt::timer&quot; Class</h3>
<p>This class implements timer watchers/events. Time is represented as a fractional number of seconds since the epoch. Example:</p>

<pre>   $term-&gt;{overlay} = $term-&gt;overlay (-1, 0, 8, 1, urxvt::OVERLAY_RSTYLE, 0);
   $term-&gt;{timer} = urxvt::timer
                    -&gt;new
                    -&gt;interval (1)
                    -&gt;cb (sub {
                       $term-&gt;{overlay}-&gt;set (0, 0,
                          sprintf &quot;%2d:%02d:%02d&quot;, (localtime urxvt::NOW)[2,1,0]);
                    });
</pre>
<dl> 
<dt>$timer = new urxvt::timer</dt> 
<dd>Create a new timer object in started state. It is scheduled to fire immediately.</dd> 
<dt>$timer = $timer-&gt;cb (sub { my ($timer) = @_; ... })</dt> 
<dd>Set the callback to be called when the timer triggers.</dd> 
<dt>$timer = $timer-&gt;set ($tstamp[, $interval])</dt> 
<dd>Set the time the event is generated to $tstamp (and optionally specifies a new $interval).</dd> 
<dt>$timer = $timer-&gt;interval ($interval)</dt> 
<dd>By default (and when $interval is 0), the timer will automatically stop after it has fired once. If $interval is non-zero, then the timer is automatically rescheduled at the given intervals.</dd> 
<dt>$timer = $timer-&gt;start</dt> 
<dd>Start the timer.</dd> 
<dt>$timer = $timer-&gt;start ($tstamp[, $interval])</dt> 
<dd>Set the event trigger time to $tstamp and start the timer. Optionally also replaces the interval.</dd> 
<dt>$timer = $timer-&gt;after ($delay[, $interval])</dt> 
<dd>Like &quot;start&quot;, but sets the expiry timer to c&lt;urxvt::NOW + $delay&gt;.</dd> 
<dt>$timer = $timer-&gt;stop</dt> 
<dd>Stop the timer.</dd>
</dl> <h3>The &quot;urxvt::iow&quot; Class</h3>
<p>This class implements io watchers/events. Example:</p>

<pre>  $term-&gt;{socket} = ...
  $term-&gt;{iow} = urxvt::iow
                 -&gt;new
                 -&gt;fd (fileno $term-&gt;{socket})
                 -&gt;events (urxvt::EV_READ)
                 -&gt;start
                 -&gt;cb (sub {
                   my ($iow, $revents) = @_;
                   # $revents must be 1 here, no need to check
                   sysread $term-&gt;{socket}, my $buf, 8192
                      or end-of-file;
                 });
</pre>
<dl> 
<dt>$iow = new urxvt::iow</dt> 
<dd>Create a new io watcher object in stopped state.</dd> 
<dt>$iow = $iow-&gt;cb (sub { my ($iow, $reventmask) = @_; ... })</dt> 
<dd>Set the callback to be called when io events are triggered. $reventmask is a bitset as described in the &quot;events&quot; method.</dd> 
<dt>$iow = $iow-&gt;fd ($fd)</dt> 
<dd>Set the file descriptor (not handle) to watch.</dd> 
<dt>$iow = $iow-&gt;events ($eventmask)</dt> 
<dd>Set the event mask to watch. The only allowed values are &quot;urxvt::EV_READ&quot; and &quot;urxvt::EV_WRITE&quot;, which might be ORed together, or &quot;urxvt::EV_NONE&quot;.</dd> 
<dt>$iow = $iow-&gt;start</dt> 
<dd>Start watching for requested events on the given handle.</dd> 
<dt>$iow = $iow-&gt;stop</dt> 
<dd>Stop watching for events on the given file handle.</dd>
</dl> <h3>The &quot;urxvt::iw&quot; Class</h3>
<p>This class implements idle watchers, that get called automatically when the process is idle. They should return as fast as possible, after doing some useful work.</p>
<dl> 
<dt>$iw = new urxvt::iw</dt> 
<dd>Create a new idle watcher object in stopped state.</dd> 
<dt>$iw = $iw-&gt;cb (sub { my ($iw) = @_; ... })</dt> 
<dd>Set the callback to be called when the watcher triggers.</dd> 
<dt>$timer = $timer-&gt;start</dt> 
<dd>Start the watcher.</dd> 
<dt>$timer = $timer-&gt;stop</dt> 
<dd>Stop the watcher.</dd>
</dl> <h3>The &quot;urxvt::pw&quot; Class</h3>
<p>This class implements process watchers. They create an event whenever a process exits, after which they stop automatically.</p>

<pre>   my $pid = fork;
   ...
   $term-&gt;{pw} = urxvt::pw
                    -&gt;new
                    -&gt;start ($pid)
                    -&gt;cb (sub {
                       my ($pw, $exit_status) = @_;
                       ...
                    });
</pre>
<dl> 
<dt>$pw = new urxvt::pw</dt> 
<dd>Create a new process watcher in stopped state.</dd> 
<dt>$pw = $pw-&gt;cb (sub { my ($pw, $exit_status) = @_; ... })</dt> 
<dd>Set the callback to be called when the timer triggers.</dd> 
<dt>$pw = $timer-&gt;start ($pid)</dt> 
<dd>Tells the watcher to start watching for process $pid.</dd> 
<dt>$pw = $pw-&gt;stop</dt> 
<dd>Stop the watcher.</dd>
</dl> <h2>ENVIRONMENT</h2> <h3>URXVT_PERL_VERBOSITY</h3>
<p>This variable controls the verbosity level of the perl extension. Higher numbers indicate more verbose output.</p>
<dl> 
<dt>== 0 - fatal messages only</dt> 
 
<dt>&gt;= 2 - general warnings (default level)</dt> 
 
<dt>&gt;= 3 - script loading and management</dt> 
 
<dt>&gt;=10 - all called hooks</dt> 
 
<dt>&gt;=11 - hook return values</dt> 

</dl> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://software.schmorp.de/pkg/rxvt-unicode
</pre>
