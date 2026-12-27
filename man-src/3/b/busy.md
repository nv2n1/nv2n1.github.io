---
title: "busy(3)"
name: "busy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-busy/"
description: "busy – Make Tk widgets busy, temporarily blocking user interactions"
---

<p>busy – Make Tk widgets busy, temporarily blocking user interactions</p> <h2>SYNOPSIS</h2>
<pre><code>tk busy window ?options?
tk busy hold window ?options?
tk busy configure window ?option value?...
tk busy forget window ?window ?...
tk busy current ?pattern?
tk busy status window
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tk busy</b> command provides a simple means to block mouse pointer events from Tk widgets, while overriding the widget's cursor with a configurable busy cursor. Note this command does not prevent keyboard events from being sent to the widgets made busy.</p> <h2>INTRODUCTION</h2>
<p>There are many times in applications where you want to temporarily restrict what actions the user can take. For example, an application could have a “Run” button that when pressed causes some processing to occur. However, while the application is busy processing, you probably don't want the user to be able to click the “Run” button again. You may also want restrict the user from other tasks such as clicking a “Print” button.</p>
<p>The <b>tk busy</b> command lets you make Tk widgets busy. This means that user interactions such as button clicks, moving the mouse, typing at the keyboard, etc. are ignored by the widget. You can set a special cursor (like a watch) that overrides the widget's normal cursor, providing feedback that the application (widget) is temporarily busy.</p>
<p>When a widget is made busy, the widget and all of its descendants will ignore pointer events. It's easy to make an entire panel of widgets busy. You can simply make the toplevel widget (such as “.”) busy. This is easier and far much more efficient than recursively traversing the widget hierarchy, disabling each widget and re-configuring its cursor.</p>
<p>Often, the <b>tk busy</b> command can be used instead of Tk's <b>grab</b> command. Unlike <b>grab</b> which restricts all user interactions to one widget, with the <b>tk busy</b> command you can have more than one widget active (for example, a “Cancel” dialog and a “Help” button).</p> <h3>EXAMPLE</h3>
<p>You can make several widgets busy by simply making its ancestor widget busy using the <b>hold</b> operation.</p>
 <pre>frame .top
button .top.button; canvas .top.canvas
pack .top.button .top.canvas
pack .top
# . . .
<b>tk busy</b> hold .top
update</pre> <p>All the widgets within <b>.top</b> (including <b>.top</b>) are now busy. Using <b>update</b> insures that <b>tk busy</b> command will take effect before any other user events can occur.</p>
<p>When the application is no longer busy processing, you can allow user interactions again and free any resources it allocated by the <b>forget</b> operation.</p>
 <pre><b>tk busy</b> forget .top</pre> <p>The busy window has a configurable cursor. You can change the busy cursor using the <b>configure</b> operation.</p>
 <pre><b>tk busy</b> configure .top -cursor &quot;watch&quot;</pre> <p>Destroying the widget will also clean up any resources allocated by the <b>tk</b> <b>busy</b> command.</p> <h2>OPERATIONS</h2>
<p>The following operations are available for the <b>tk busy</b> command:</p>
<dl> 
<dt><b>tk busy </b><i>window</i> ?<i>option value</i>?...</dt> 
<dd>Shortcut for <b>tk busy hold</b> command.</dd> 
<dt><b>tk busy cget </b><i>window option</i></dt> 
<dd>Queries the <b>tk busy</b> command configuration options for <i>window</i>. <i>Window</i> must be the path name of a widget previously made busy by the <b>hold</b> operation. The command returns the present value of the specified <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>hold</b> operation.</dd> 
<dt><b>tk busy configure </b><i>window</i> ?<i>option value</i>?...</dt> 
<dd>Queries or modifies the <b>tk busy</b> command configuration options for <i>window</i>. <i>Window</i> must be the path name of a widget previously made busy by the <b>hold</b> operation. If no options are specified, a list describing all of the available options for <i>window</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list) is returned. If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns the empty string. <i>Option</i> may have any of the values accepted by the <b>hold</b> operation.</dd>
</dl> <p>Please note that the option database is referenced through <i>window</i>. For example, if the widget <b>.frame</b> is to be made busy, the busy cursor can be specified for it by either <b>option</b> command:</p>
 <pre>option add *frame.busyCursor gumby
option add *Frame.BusyCursor gumby</pre> <dl> 
<dt><b>tk busy current </b>?<i>pattern</i>?</dt> 
<dd>Returns the pathnames of all widgets that are currently busy. If a <i>pattern</i> is given, only the path names of busy widgets matching <i>pattern</i> are returned.</dd> 
<dt><b>tk busy forget </b><i>window</i> ?<i>window</i>?...</dt> 
<dd>Releases resources allocated by the <b>tk busy</b> command for <i>window</i>, including the transparent window. User events will again be received by <i>window</i>. Resources are also released when <i>window</i> is destroyed. <i>Window</i> must be the name of a widget specified in the <b>hold</b> operation, otherwise an error is reported.</dd> 
<dt><b>tk busy hold </b><i>window</i> ?<i>option value</i>?...</dt> 
<dd>Makes the specified <i>window</i> (and its descendants in the Tk window hierarchy) appear busy. <i>Window</i> must be a valid path name of a Tk widget. A transparent window is put in front of the specified window. This transparent window is mapped the next time idle tasks are processed, and the specified window and its descendants will be blocked from user interactions. Normally <b>update</b> should be called immediately afterward to insure that the hold operation is in effect before the application starts its processing. The following configuration options are valid:</dd>
</dl> <dl> 
<dt><b>-cursor </b><i>cursorName</i></dt> 
<dd>Specifies the cursor to be displayed when the widget is made busy. <i>CursorName</i> can be in any form accepted by <b>Tk_GetCursor</b>. The default cursor is <b>wait</b> on Windows and <b>watch</b> on other platforms.</dd>
</dl> <dl> 
<dt><b>tk busy status </b><i>window</i></dt> 
<dd>Returns the status of a widget <i>window</i>. If <i>window</i> presently can not receive user interactions, <b>1</b> is returned, otherwise <b>0</b>.</dd>
</dl> <h2>EVENT HANDLING</h2> <h3>BINDINGS</h3>
<p>The event blocking feature is implemented by creating and mapping a transparent window that completely covers the widget. When the busy window is mapped, it invisibly shields the widget and its hierarchy from all events that may be sent. Like Tk widgets, busy windows have widget names in the Tk window hierarchy. This means that you can use the <b>bind</b> command to handle events in the busy window:</p>
 <pre><b>tk busy</b> hold .frame.canvas
bind .frame.canvas_Busy &lt;Enter&gt; { ... }</pre> <p>Normally the busy window is a sibling of the widget. The name of the busy window is “<i>widget</i><b>_Busy</b>” where <i>widget</i> is the name of the widget to be made busy. In the previous example, the pathname of the busy window is “<b>.frame.canvas_Busy</b>”. The exception is when the widget is a toplevel widget (such as “.”) where the busy window can't be made a sibling. The busy window is then a child of the widget named “<i>widget</i><b>._Busy</b>” where <i>widget</i> is the name of the toplevel widget. In the following example, the pathname of the busy window is “<b>._Busy</b>”.</p>
 <pre><b>tk busy</b> hold .
bind ._Busy &lt;Enter&gt; { ... }</pre> <h3>ENTER/LEAVE EVENTS</h3>
<p>Mapping and unmapping busy windows generates Enter/Leave events for all widgets they cover. Please note this if you are tracking Enter/Leave events in widgets.</p> <h3>KEYBOARD EVENTS</h3>
<p>When a widget is made busy, the widget is prevented from gaining the keyboard focus by a user clicking on it by the busy window. But if the widget already had focus, it still may receive keyboard events. The widget can also still receive focus through keyboard traversal. To prevent this, you must move focus to another window and make sure the focus can not go back to the widgets made busy (e.g. but restricting focus to a cancel button).</p>
 <pre>pack [frame .frame]
pack [text .frame.text]
<b>tk busy</b> hold .frame
pack [button .cancel -text &quot;Cancel&quot; -command exit]
focus .cancel
bind .cancel &lt;Tab&gt; {break}
bind .cancel &lt;Shift-Tab&gt; {break}
update</pre> <p>The above example moves the focus from .frame immediately after invoking the <b>hold</b> so that no keyboard events will be sent to <b>.frame</b> or any of its descendants. It also makes sure it's not possible to leave button <b>.cancel</b> using the keyboard.</p> <h2>PORTABILITY</h2>
<p>Note that the <b>tk busy</b> command does not currently have any effect on macOS when Tk is built using Aqua support.</p> <h2>SEE ALSO</h2>
<p>grab(3tk)</p> <h2>KEYWORDS</h2>
<p>busy, keyboard events, pointer events, window</p>
