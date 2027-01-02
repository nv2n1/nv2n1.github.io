---
title: "blt::busy(3)"
name: "blt-busy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-busy/"
description: "busy – Make Tk widgets busy, temporarily blocking user interactions."
---

<p>busy – Make Tk widgets busy, temporarily blocking user interactions.</p> <h2>SYNOPSIS</h2>
<p>busy hold window ?option value?...</p><p>busy release window ?window?...</p><p>busy configure window ?option value?...</p><p>busy forget window ?window?...</p><p>busy isbusy ?pattern?</p><p>busy names ?pattern?</p><p>busy status window</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>busy</b> command provides a simple means to block keyboard, button, and pointer events from Tk widgets, while overriding the widget's cursor with a configurable busy cursor.</p> <h2>INTRODUCTION</h2>
<p>There are many times in applications where you want to temporarily restrict what actions the user can take. For example, an application could have a &quot;run&quot; button that when pressed causes some processing to occur. But while the application is busy processing, you probably don't want the the user to be able to click the &quot;run&quot; button again. You may also want restrict the user from other tasks such as clicking a &quot;print&quot; button.</p>
<p>The <b>busy</b> command lets you make Tk widgets busy. This means that user interactions such as button clicks, moving the mouse, typing at the keyboard, etc. are ignored by the widget. You can set a special cursor (like a watch) that overrides the widget's normal cursor, providing feedback that the application (widget) is temporarily busy.</p>
<p>When a widget is made busy, the widget and all of its descendents will ignore events. It's easy to make an entire panel of widgets busy. You can simply make the toplevel widget (such as &quot;.&quot;) busy. This is easier and far much more efficient than recursively traversing the widget hierarchy, disabling each widget and re-configuring its cursor.</p>
<p>Often, the busy command can be used instead of Tk's <b>grab</b> command. Unlike <b>grab</b> which restricts all user interactions to one widget, with the busy command you can have more than one widget active (for example, a &quot;cancel&quot; dialog and a &quot;help&quot; button).</p> <h2>EXAMPLE</h2>
<p>You can make several widgets busy by simply making its ancestor widget busy using the <b>hold</b> operation.</p> <pre>
frame .top
button .top.button; canvas .top.canvas
pack .top.button .top.canvas
pack .top
  . . .
busy hold .top
update</pre> <p>All the widgets within <b>.top</b> (including <b>.top</b>) are now busy. Using <b>update</b> insures that <b>busy</b> command will take effect before any other user events can occur.</p>
<p>When the application is no longer busy processing, you can allow user interactions again by the <b>release</b> operation.</p>
<pre><b>	busy release .top </b>
</pre><p>The busy window has a configurable cursor. You can change the busy cursor using the <b>configure</b> operation.</p><pre><b>	busy configure .top -cursor &quot;watch&quot;</b>
</pre><p>Finally, when you no longer need to the busy window, invoke the <b>forget</b> operation to free any resources it allocated.</p><pre><b>	busy forget .top </b>
</pre><p>Destroying the widget will also clean up any resources allocated by the busy command.</p><h2>OPERATIONS</h2>
<p>The following operations are available for the <b>busy</b> command:</p>
<dl> 
<dt><b>busy hold </b><i>window</i> ?<i>option value</i>?...</dt> 
<dd>Makes the widget <i>window</i> (and its descendants in the Tk window hierarchy) busy. <i>Window</i> must be a valid path name of a Tk widget. The busy window is mapped the next time idle tasks are processed, and the widget and its descendants will be blocked from user interactions. All events in the widget window and its descendants are ignored. Normally <b>update</b> should be called immediately afterward to insure that the <b>hold</b> operation is in effect <i>before</i> the application starts its processing. The following configuration options are valid:</dd>
</dl> <dl> 
<dt><b>-cursor </b><i>cursorName</i></dt> 
<dd>Specifies the cursor to be displayed when the widget is made busy. <i>CursorName</i> can be in any form accepted by <b>Tk_GetCursor</b>. The default cursor is <b>watch</b>.</dd>
</dl> <dl> 
<dt><b>busy configure </b><i>window</i> ?<i>option value</i>?...</dt> 
<dd>Queries or modifies the <b>busy</b> command configuration options for <i>window</i>. <i>Window</i> must be the path name of a widget previously made busy by the <b>hold</b> operation. If no options are specified, a list describing all of the available options for <i>window</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list) is returned. If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns the empty string. <i>Option</i> may have any of the values accepted by the <b>hold</b> operation. <p>Please note that the option database is referenced through <i>window</i>. For example, if the widget <b>.frame</b> is to be made busy, the busy cursor can be specified for it by either <b>option</b> command:</p> <pre>	<b>option add *frame.busyCursor gumby</b>
	<b>option add *Frame.BusyCursor gumby</b>
    </pre> </dd> 
<dt><b>busy forget </b><i>window</i> ?<i>window</i>?...</dt> 
<dd>Releases resources allocated by the busy command for <i>window</i>, including the busy window. User events will again be received again by <i>window</i>. Resources are also released when <i>window</i> is destroyed. <i>Window</i> must be the name of a widget specified in the <b>hold</b> operation, otherwise an error is reported.</dd> 
<dt><b>busy isbusy </b>?<i>pattern</i>?</dt> 
<dd>Returns the pathnames of all widgets that are currently busy. If a <i>pattern</i> is given, the path names of busy widgets matching <i>pattern</i> are returned.</dd> 
<dt><b>busy names </b>?<i>pattern</i>?</dt> 
<dd>Returns the pathnames of all widgets that have previously been made busy (i.e. a busy window is allocated and associated with the widget). It makes no difference if the window is currently busy or not. If a <i>pattern</i> is given, the path names of busy widgets matching <i>pattern</i> are returned.</dd> 
<dt><b>busy release </b><i>window</i> ?<i>window</i>?...</dt> 
<dd>Restores user interactions to the widget <i>window</i> again. This differs from the <b>forget</b> operation in that the busy window is not destroyed, but simply unmapped. <i>Window</i> must be the name of a widget specified in a <b>hold</b> operation, otherwise an error is reported.</dd> 
<dt><b>busy status </b><i>window</i></dt> 
<dd>Returns the status of a widget <i>window</i> previously made busy. An error is reported if <i>window</i> was never made busy, or the <b>forget</b> operation was invoked (i.e. does not currently have a busy window associated with it). If <i>window</i> is presently can not receive user interactions, <b>1</b> is returned, otherwise <b>0</b>.  </dd>
</dl> <h2>BINDINGS</h2>
<p>The event blocking feature is implemented by creating and mapping a transparent window that completely covers the widget. When the busy window is mapped, it invisibly shields the widget and its hierarchy from all events that may be sent. Like Tk widgets, busy windows have widget names in the Tk window hierarchy. This means that you can use the <b>bind</b> command, to handle events in the busy window.</p> <pre>
busy hold .frame.canvas
bind .frame.canvas_Busy &lt;Enter&gt; { ... } </pre> 
<p>Normally the busy window is a sibling of the widget. The name of the busy window is &quot;<i>widget</i><b>_Busy</b>&quot; where <i>widget</i> is the name of the widget to be made busy. In the previous example, the pathname of the busy window is &quot;<b>.frame.canvas_Busy</b>&quot; The exception is when the widget is a toplevel widget (such as &quot;.&quot;) where the busy window can't be made a sibling. The busy window is then a child of the widget named &quot;<i>widget</i><b>._Busy</b>&quot; where <i>widget</i> is the name of the toplevel widget. In the following example, the pathname of the busy window is &quot;<b>._Busy</b>&quot;</p> <pre>
busy hold .
bind ._Busy &lt;Enter&gt; { ... } </pre>  <h2>ENTER/LEAVE EVENTS</h2>
<p>Mapping and unmapping busy windows generates Enter/Leave events for all widgets they cover. Please note this if you are tracking Enter/Leave events in widgets.</p> <h2>KEYBOARD EVENTS</h2>
<p>When a widget is made busy, the widget is prevented from gaining the keyboard focus by the busy window. But if the widget already had focus, it still may received keyboard events. To prevent this, you must move focus to another window.</p> <pre>
busy hold .frame
label .dummy
focus .dummy
update</pre> <p>The above example moves the focus from .frame immediately after invoking the <b>hold</b> so that no keyboard events will be sent to <b>.frame</b> or any of its descendants.</p> <h2>KEYWORDS</h2>
<p>busy, keyboard events, pointer events, window, cursor</p>
