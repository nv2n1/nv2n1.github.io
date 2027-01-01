---
title: "Tk::event(3)"
name: "tk-event"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-event/"
description: "Tk::event – Miscellaneous event facilities: define virtual events and generate events"
---

<p>Tk::event – Miscellaneous event facilities: define virtual events and generate events</p> <h2>SYNOPSIS</h2>
<pre><code>$widget-&gt;eventAction(?arg, arg, ...?);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>event</b><i>Action</i> methods provides several facilities for dealing with window system events, such as defining virtual events and synthesizing events. Virtual events are shared by all widgets of the same <b>MainWindow</b>. Different MainWindows can have different virtual event.</p>
<p>The following methods are currently supported:</p>
<dl> 
<dt><i>$widget</i><i></i>-&gt;<b>eventAdd</b>(<b>'&lt;&lt;</b><i>virtual</i><b>&gt;&gt;'</b><i>, sequence </i>?,<i>sequence, ...</i>?)</dt> 
<dd>Associates the virtual event <i>virtual</i> with the physical event sequence(s) given by the <i>sequence</i> arguments, so that the virtual event will trigger whenever any one of the <i>sequence</i>s occurs. <i>Virtual</i> may be any string value and <i>sequence</i> may have any of the values allowed for the <i>sequence</i> argument to the bind method. If <i>virtual</i> is already defined, the new physical event sequences add to the existing sequences for the event.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>eventDelete</b>(<b>'&lt;&lt;</b><i>virtual</i><b>&gt;&gt;'</b> ?,<i>sequence,</i> <i>sequence, ...</i>?)</dt> 
<dd>Deletes each of the <i>sequence</i>s from those associated with the virtual event given by <i>virtual</i>. <i>Virtual</i> may be any string value and <i>sequence</i> may have any of the values allowed for the <i>sequence</i> argument to the bind method. Any <i>sequence</i>s not currently associated with <i>virtual</i> are ignored. If no <i>sequence</i> argument is provided, all physical event sequences are removed for <i>virtual</i>, so that the virtual event will not trigger anymore.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>eventGenerate</b>(<i>event</i> ?,<i>option =&gt; value, option =&gt; value, ...</i>?)</dt> 
<dd>Generates a window event and arranges for it to be processed just as if it had come from the window system. <i>$window</i><i></i> is a reference to the window for which the event will be generated. <i>Event</i> provides a basic description of the event, such as <b>&lt;Shift-Button-2&gt;</b> or <b>&lt;&lt;Paste&gt;&gt;</b>. If <i>Window</i> is empty the whole screen is meant, and coordinates are relative to the screen. <i>Event</i> may have any of the forms allowed for the <i>sequence</i> argument of the bind method except that it must consist of a single event pattern, not a sequence. <i>Option-value</i> pairs may be used to specify additional attributes of the event, such as the x and y mouse position; see &quot;EVENT FIELDS&quot; below. If the <b>-when</b> option is not specified, the event is processed immediately: all of the handlers for the event will complete before the <b>eventGenerate</b> method returns. If the <b>-when</b> option is specified then it determines when the event is processed.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>eventInfo</b>(?'<b>&lt;&lt;</b><i>virtual</i><b>&gt;&gt;'</b>?)</dt> 
<dd>Returns information about virtual events. If the <b>&lt;&lt;</b><i>virtual</i><b>&gt;&gt;</b> argument is omitted, the return value is a list of all the virtual events that are currently defined. If <b>&lt;&lt;</b><i>virtual</i><b>&gt;&gt;</b> is specified then the return value is a list whose elements are the physical event sequences currently defined for the given virtual event; if the virtual event is not defined then <b>undef</b> is returned.</dd>
</dl> <h2>EVENT FIELDS</h2>
<p>The following options are supported for the <b>eventGenerate</b> method. These correspond to the ``%'' expansions allowed in binding callback for the bind method.</p>
<dl> 
<dt><b>-above</b> =&gt; <i>window</i></dt> 
<dd><i>Window</i> specifies the <i>above</i> field for the event, either as a window path name or as an integer window id. Valid for <b>Configure</b> events. Corresponds to the %a substitution for binding scripts.</dd> 
<dt><b>-borderwidth</b> =&gt; <i>size</i></dt> 
<dd><i>Size</i> must be a screen distance; it specifies the <i>border_width</i> field for the event. Valid for <b>Configure</b> events. Corresponds to the %B substitution for binding scripts.</dd> 
<dt><b>-button</b> =&gt; <i>number</i></dt> 
<dd><i>Number</i> must be an integer; it specifies the <i>detail</i> field for a <b>ButtonPress</b> or <b>ButtonRelease</b> event, overriding any button number provided in the base <i>event</i> argument. Corresponds to the %b substitution for binding scripts.</dd> 
<dt><b>-count</b> =&gt; <i>number</i></dt> 
<dd><i>Number</i> must be an integer; it specifies the <i>count</i> field for the event. Valid for <b>Expose</b> events. Corresponds to the %c substitution for binding scripts.</dd> 
<dt><b>-delta</b> =&gt; <i>number</i></dt> 
<dd><b>number</b> must be an integer; it specifies the <b>delta</b> field for the <b>MouseWheel</b> event. The delta refers to the direction and magnitude the mouse wheel was rotated. Note the value is not a screen distance but are units of motion in the mouse wheel. Typically these values are multiples of 120. For example, 120 should scroll the text widget up 4 lines and -240 would scroll the text widget down 8 lines. Of course, other widgets may define different behaviors for mouse wheel motion. This field corresponds to the %D substitution for binding scripts.</dd> 
<dt><b>-detail</b> =&gt; <i>detail</i></dt> 
<dd><i>Detail</i> specifies the <i>detail</i> field for the event and must be one of the following:</dd>
</dl> 
<pre> NotifyAncestor         NotifyNonlinearVirtual
 NotifyDetailNone       NotifyPointer
 NotifyInferior         NotifyPointerRoot
 NotifyNonlinear        NotifyVirtual
</pre> <p>Valid for <b>Enter</b>, <b>Leave</b>, <b>FocusIn</b> and <b>FocusOut</b> events. Corresponds to the %d substitution for binding scripts.</p> <dl> 
<dt><b>-focus</b><i> boolean</i></dt> 
<dd><i>Boolean</i> must be a boolean value; it specifies the <i>focus</i> field for the event. Valid for <b>Enter</b> and <b>Leave</b> events. Corresponds to the %f substitution for binding scripts.</dd> 
<dt><b>-height</b><i> size</i></dt> 
<dd><i>Size</i> must be a screen distance; it specifies the <i>height</i> field for the event. Valid for <b>Configure</b> events. Corresponds to the %h substitution for binding scripts.</dd> 
<dt><b>-keycode</b><i> number</i></dt> 
<dd><i>Number</i> must be an integer; it specifies the <i>keycode</i> field for the event. Valid for <b>KeyPress</b> and <b>KeyRelease</b> events. Corresponds to the %k substitution for binding scripts.</dd> 
<dt><b>-keysym</b><i> name</i></dt> 
<dd><i>Name</i> must be the name of a valid keysym, such as <b>g</b>, <b>space</b>, or <b>Return</b>; its corresponding keycode value is used as the <i>keycode</i> field for event, overriding any detail specified in the base <i>event</i> argument. Valid for <b>KeyPress</b> and <b>KeyRelease</b> events. Corresponds to the %K substitution for binding scripts.</dd> 
<dt><b>-mode</b><i> notify</i></dt> 
<dd><i>Notify</i> specifies the <i>mode</i> field for the event and must be one of <b>NotifyNormal</b>, <b>NotifyGrab</b>, <b>NotifyUngrab</b>, or <b>NotifyWhileGrabbed</b>. Valid for <b>Enter</b>, <b>Leave</b>, <b>FocusIn</b>, and <b>FocusOut</b> events. Corresponds to the %m substitution for binding scripts.</dd> 
<dt><b>-override</b><i> boolean</i></dt> 
<dd><i>Boolean</i> must be a boolean value; it specifies the <i>override_redirect</i> field for the event. Valid for <b>Map</b>, <b>Reparent</b>, and <b>Configure</b> events. Corresponds to the %o substitution for binding scripts.</dd> 
<dt><b>-place</b><i> where</i></dt> 
<dd><i>Where</i> specifies the <i>place</i> field for the event; it must be either <b>PlaceOnTop</b> or <b>PlaceOnBottom</b>. Valid for <b>Circulate</b> events. Corresponds to the %p substitution for binding scripts.</dd> 
<dt><b>-root</b><i> window</i></dt> 
<dd><i>Window</i> must be either a window path name or an integer window identifier; it specifies the <i>root</i> field for the event. Valid for <b>KeyPress</b>, <b>KeyRelease</b>, <b>ButtonPress</b>, <b>ButtonRelease</b>, <b>Enter</b>, <b>Leave</b>, and <b>Motion</b> events. Corresponds to the %R substitution for binding scripts.</dd> 
<dt><b>-rootx</b><i> coord</i></dt> 
<dd><i>Coord</i> must be a screen distance; it specifies the <i>x_root</i> field for the event. Valid for <b>KeyPress</b>, <b>KeyRelease</b>, <b>ButtonPress</b>, <b>ButtonRelease</b>, <b>Enter</b>, <b>Leave</b>, and <b>Motion</b> events. Corresponds to the %X substitution for binding scripts.</dd> 
<dt><b>-rooty</b><i> coord</i></dt> 
<dd><i>Coord</i> must be a screen distance; it specifies the <i>y_root</i> field for the event. Valid for <b>KeyPress</b>, <b>KeyRelease</b>, <b>ButtonPress</b>, <b>ButtonRelease</b>, <b>Enter</b>, <b>Leave</b>, and <b>Motion</b> events. Corresponds to the %Y substitution for binding scripts.</dd> 
<dt><b>-sendevent</b><i> boolean</i></dt> 
<dd><b>Boolean</b> must be a boolean value; it specifies the <i>send_event</i> field for the event. Valid for all events. Corresponds to the %E substitution for binding scripts.</dd> 
<dt><b>-serial</b><i> number</i></dt> 
<dd><i>Number</i> must be an integer; it specifies the <i>serial</i> field for the event. Valid for all events. Corresponds to the %# substitution for binding scripts.</dd> 
<dt><b>-state</b><i> state</i></dt> 
<dd><i>State</i> specifies the <i>state</i> field for the event. For <b>KeyPress</b>, <b>KeyRelease</b>, <b>ButtonPress</b>, <b>ButtonRelease</b>, <b>Enter</b>, <b>Leave</b>, and <b>Motion</b> events it must be an integer value. For <b>Visibility</b> events it must be one of <b>VisibilityUnobscured</b>, <b>VisibilityPartiallyObscured</b>, or <b>VisibilityFullyObscured</b>. This option overrides any modifiers such as <b>Meta</b> or <b>Control</b> specified in the base <i>event</i>. Corresponds to the %s substitution for binding scripts.</dd> 
<dt><b>-subwindow</b><i> window</i></dt> 
<dd><i>Window</i> specifies the <i>subwindow</i> field for the event, either as a path name for a Tk widget or as an integer window identifier. Valid for <b>KeyPress</b>, <b>KeyRelease</b>, <b>ButtonPress</b>, <b>ButtonRelease</b>, <b>Enter</b>, <b>Leave</b>, and <b>Motion</b> events. Similar to %S substitution for binding scripts.</dd> 
<dt><b>-time</b><i> integer</i></dt> 
<dd><i>Integer</i> must be an integer value; it specifies the <i>time</i> field for the event. Valid for <b>KeyPress</b>, <b>KeyRelease</b>, <b>ButtonPress</b>, <b>ButtonRelease</b>, <b>Enter</b>, <b>Leave</b>, <b>Motion</b>, and <b>Property</b> events. Corresponds to the %t substitution for binding scripts.</dd> 
<dt><b>-warp</b><i> boolean</i></dt> 
<dd><i>boolean</i> must be a boolean value; it specifies whether the screen pointer should be warped as well. Valid for <b>KeyPress</b>, <b>KeyRelease</b>, <b>ButtonPress</b>, <b>ButtonRelease</b>, and <b>Motion</b> events.</dd> 
<dt><b>-width</b><i> size</i></dt> 
<dd><i>Size</i> must be a screen distance; it specifies the <i>width</i> field for the event. Valid for <b>Configure</b> events. Corresponds to the %w substitution for binding scripts.</dd> 
<dt><b>-when</b><i> when</i></dt> 
<dd><i>When</i> determines when the event will be processed; it must have one of the following values:</dd>
</dl> <dl> 
<dt><b>now</b></dt> 
<dd>Process the event immediately, before the command returns. This also happens if the <b>-when</b> option is omitted.</dd> 
<dt><b>tail</b></dt> 
<dd>Place the event on perl/Tk's event queue behind any events already queued for this application.</dd> 
<dt><b>head</b></dt> 
<dd>Place the event at the front of perl/Tk's event queue, so that it will be handled before any other events already queued.</dd> 
<dt><b>mark</b></dt> 
<dd>Place the event at the front of perl/Tk's event queue but behind any other events already queued with <b>-when mark</b>. This option is useful when generating a series of events that should be processed in order but at the front of the queue.</dd>
</dl> 
<dl> 
<dt><b>-x</b><i> coord</i></dt> 
<dd><i>Coord</i> must be a screen distance; it specifies the <i>x</i> field for the event. Valid for <b>KeyPress</b>, <b>KeyRelease</b>, <b>ButtonPress</b>, <b>ButtonRelease</b>, <b>Motion</b>, <b>Enter</b>, <b>Leave</b>, <b>Expose</b>, <b>Configure</b>, <b>Gravity</b>, and <b>Reparent</b> events. Corresponds to the the %x substitution for binding scripts. If <i>Window</i> is empty the coordinate is relative to the screen, and this option corresponds to the %X substitution for binding scripts.</dd> 
<dt><b>-y</b><i> coord</i></dt> 
<dd><i>Coord</i> must be a screen distance; it specifies the <i>y</i> field for the event. Valid for <b>KeyPress</b>, <b>KeyRelease</b>, <b>ButtonPress</b>, <b>ButtonRelease</b>, <b>Motion</b>, <b>Enter</b>, <b>Leave</b>, <b>Expose</b>, <b>Configure</b>, <b>Gravity</b>, and <b>Reparent</b> events. Corresponds to the the %y substitution for binding scripts. If <i>Window</i> is empty the coordinate is relative to the screen, and this option corresponds to the %Y substitution for binding scripts. <p>Any options that are not specified when generating an event are filled with the value 0, except for <i>serial</i>, which is filled with the next X event serial number.</p> </dd>
</dl> <h2>VIRTUAL EVENT EXAMPLES</h2>
<p>In order for a virtual event binding to trigger, two things must happen. First, the virtual event must be defined with the <b>eventAdd</b> method. Second, a binding must be created for the virtual event with the <b>bind</b> method. Consider the following virtual event definitions:</p>

<pre> $widget-&gt;eventAdd('&lt;&lt;Paste&gt;&gt;' =&gt; '&lt;Control-y&gt;');
 $widget-&gt;eventAdd('&lt;&lt;Paste&gt;&gt;' =&gt; '&lt;Button-2&gt;');
 $widget-&gt;eventAdd('&lt;&lt;Save&gt;&gt;' =&gt; '&lt;Control-X&gt;&lt;Control-S&gt;');
 $widget-&gt;eventAdd('&lt;&lt;Save&gt;&gt;' =&gt; '&lt;Shift-F12&gt;');
</pre>
<p>In the <b>bind</b> method, a virtual event can be bound like any other builtin event type as follows:</p>

<pre> $entry-&gt;bind('Tk::Entry', '&lt;&lt;Paste&gt;&gt;' =&gt; sub {
                $entry-&gt;Insert($entry-&gt;selectionGet) });
</pre>
<p>The double angle brackets are used to specify that a virtual event is being bound. If the user types Control-y or presses button 2, or if a <b>&lt;&lt;Paste&gt;&gt;</b> virtual event is synthesized with <b>eventGenerate</b>, then the <b>&lt;&lt;Paste&gt;&gt;</b> binding will be invoked.</p>
<p>If a virtual binding has the exact same sequence as a separate physical binding, then the physical binding will take precedence. Consider the following example:</p>

<pre> $mw-&gt;eventAdd('&lt;&lt;Paste&gt;&gt;' =&gt; '&lt;Control-y&gt;','&lt;Meta-Control-y&gt;');
 $mw-&gt;bind('Tk::Entry', '&lt;Control-y&gt;' =&gt; sub{print 'Control-y'});
 $mw-&gt;bind('Tk::Entry', '&lt;&lt;Paste&gt;&gt;'   =&gt; sub{print 'Paste'});
</pre>
<p>When the user types Control-y the <b>&lt;Control-y&gt;</b> binding will be invoked, because a physical event is considered more specific than a virtual event, all other things being equal. However, when the user types Meta-Control-y the <b>&lt;&lt;Paste&gt;&gt;</b> binding will be invoked, because the <b>Meta</b> modifier in the physical pattern associated with the virtual binding is more specific than the <b>&lt;Control-y</b>&gt; sequence for the physical event.</p>
<p>Bindings on a virtual event may be created before the virtual event exists. Indeed, the virtual event never actually needs to be defined, for instance, on platforms where the specific virtual event would meaningless or ungeneratable.</p>
<p>When a definition of a virtual event changes at run time, all windows will respond immediately to the new definition. Starting from the preceding example, if the following code is executed:</p>

<pre> $entry-&gt;bind(ref($entry), '&lt;Control-y&gt;' =&gt; undef);
 $entry-&gt;eventAdd('&lt;&lt;Paste&gt;&gt;' =&gt; '&lt;Key-F6&gt;');
</pre>
<p>the behavior will change such in two ways. First, the shadowed <b>&lt;&lt;Paste&gt;&gt;</b> binding will emerge. Typing Control-y will no longer invoke the <b>&lt;Control-y&gt;</b> binding, but instead invoke the virtual event <b>&lt;&lt;Paste&gt;&gt;</b>. Second, pressing the F6 key will now also invoke the <b>&lt;&lt;Paste&gt;&gt;</b> binding.</p> <h2>SEE ALSO</h2>
<p>Tk::bind Tk::callbacks</p> <h2>KEYWORDS</h2>
<p>event, binding, define, handle, virtual event</p>
