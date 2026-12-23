---

title: "xev(1)"
name: "xev"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xev/"
description: "xev – print contents of X events"
---

<p>xev – print contents of X events</p> <h2>SYNOPSIS</h2>
<pre><code>xev [-display displayname] [-geometry geom]
    [-bw pixels] [-bs {NotUseful,WhenMapped,Always}] [-id
    windowid] [-root] [-s] [-name string] [-rv] [-version] [-event
    event_mask [-event event_mask ...]]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xev</i> creates a window and then asks the X server to send it <i>events</i> whenever anything happens to the window (such as it being moved, resized, typed in, clicked in, etc.). You can also attach it to an existing window. It is useful for seeing what causes events to occur and to display the information that they contain; it is essentially a debugging and development tool, and should not be needed in normal usage.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display <i>display</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-geometry <i>geom</i></b></dt> 
<dd>This option specifies the size and/or location of the window, if a window is to be created.</dd> 
<dt><b>-bw <i>pixels</i></b></dt> 
<dd>This option specifies the border width for the window.</dd> 
<dt><b>-bs <i>{NotUseful,WhenMapped,Always}</i></b></dt> 
<dd>This option specifies what kind of backing store to give the window. The default is NotUseful. Backing store refers to the the pixels saved off-screen when the X server maintains the contents of a window; NotUseful means that the xev process will redraw its contents itself, as necessary.</dd> 
<dt><b>-id <i>windowid</i></b></dt> 
<dd>This option specifies that the window with the given id should be monitored, instead of creating a new window.</dd> 
<dt><b>-root</b></dt> 
<dd>This option specifies that the root window should be monitored, instead of creating a new window.</dd> 
<dt><b>-s</b></dt> 
<dd>This option specifies that save-unders should be enabled on the window. Save unders are similar to backing store, but they refer rather to the saving of pixels off-screen when the current window obscures other windows. Save unders are only advisory, and are normally set for popup dialogs and other transient windows.</dd> 
<dt><b>-name <i>string</i></b></dt> 
<dd>This option specifies the name to assign to the created window.</dd> 
<dt><b>-rv</b></dt> 
<dd>This option specifies that the window should be in reverse video.</dd> 
<dt><b>-event <i>event_mask</i></b></dt> 
<dd>Select which events to display. The <b>-event</b> option can be specified multiple times to select multiple types of events. When not specified, all events are selected. Available event masks: keyboard mouse expose visibility structure substructure focus property colormap owner_grab_button randr button</dd> 
<dt><b>-version</b></dt> 
<dd>This option prints the program version and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<p>X(7), <a href="/docs/linux/man/1-xwininfo/">xwininfo</a>(1), <a href="/docs/linux/man/1-xdpyinfo/">xdpyinfo</a>(1), Xlib Programmers Manual, X Protocol Specification</p> <h2>AUTHOR</h2>
<p>Jim Fulton, MIT X Consortium</p>
