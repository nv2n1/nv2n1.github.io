---
title: "chatwidget(3)"
name: "chatwidget"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chatwidget/"
description: "chatwidget – Provides a multi-paned view suitable for display of chat room or irc channel information"
---

<p>chatwidget – Provides a multi-paned view suitable for display of chat room or irc channel information</p> <h2>SYNOPSIS</h2>
<p>package require Tk 8.5</p><p>package require chatwidget ?1.1.4?</p><p>::chatwidget::chatwidget path ?options?</p><p>$widget topic command args</p><p>$widget name nick args</p><p>$widget message text args</p><p>$widget hook command args</p><p>$widget names args</p><p>$widget entry args</p><p>$widget chat args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This is a composite widget designed to simplify the construction of chat applications. The widget contains display areas for chat messages, user names and topic and an entry area. It automatically handles colourization of messages per nick and manages nick completion. A system of hooks permit the application author to adjust display features. The main chat display area may be split for use displaying history or for searching.</p>
<p>The widget is made up of a number of text widget and panedwindow widgets so that the size of each part of the display may be adjusted by the user. All the text widgets may be accessed via widget passthrough commands if fine adjustment is required. The topic and names sections can also be hidden if desired.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::chatwidget::chatwidget</b> <i>path</i> ?<i>options</i>?</dt> 
<dd>Create a new chatwidget using the Tk window id <i>path</i>. Any options provided are currently passed directly to the main chat text widget.</dd>
</dl> <h2>WIDGET COMMANDS</h2>
<dl> 
<dt><b>$widget</b> topic <i>command</i> <i>args</i></dt> 
<dd>The chat widget can display a topic string, for instance the topic or name given to a multi-user chatroom or irc channel.</dd>
</dl> <dl> 
<dt><b>show</b></dt> 
<dd>Enable display of the topic.</dd> 
<dt><b>hide</b></dt> 
<dd>Disable display of the topic</dd> 
<dt><b>set </b><i>topic</i></dt> 
<dd>Set the topic text to <i>topic</i>.</dd>
</dl> <dl> 
<dt><b>$widget</b> name <i>nick</i> <i>args</i></dt> 
<dd>Control the names and tags associated with names.</dd>
</dl> <dl> 
<dt><b>list ?</b><i>-full</i>?</dt> 
<dd>Returns a list of all the user names from the names view. If ?-full? is given then the list returned is a list of lists where each sublist is made up of the nick followed by any options that have been set on this nick entry. This may be used to examine any application specific options that may be applied to a nick when using the <b>add</b> command.</dd> 
<dt><b>add </b><i>nick</i> ?<i>options</i>?</dt> 
 
<dt><b>delete </b><i>nick</i></dt> 

</dl> <dl> 
<dt><b>$widget</b> message <i>text</i> <i>args</i></dt> 
<dd>Add messages to the display. options are -nick, -time, -type, -mark -tags</dd> 
<dt><b>$widget</b> hook <i>command</i> <i>args</i></dt> 
<dd>Manage hooks. add (message, post names_group, names_nick, chatstate), remove, run</dd> 
<dt><b>$widget</b> names <i>args</i></dt> 
<dd>Passthrough to the name display text widget. See the <b>text</b> widget manual for all available commands. The chatwidget provides two additional commands <b>show</b> and <b>hide</b> which are used to control the display of this element in the widget.</dd> 
<dt><b>$widget</b> entry <i>args</i></dt> 
<dd>Passthrough to the entry text widget. See the <b>text</b> widget manual for all available commands.</dd> 
<dt><b>$widget</b> chat <i>args</i></dt> 
<dd>Passthrough to the chat text widget. See the <b>text</b> widget manual for all available commands.</dd>
</dl> <h2>EXAMPLE</h2> <pre>chatwidget::chatwidget .chat
proc speak {w msg} {$w message $msg -nick user}
.chat hook add post [list speak .chat]
pack .chat -side top -fill both -expand 1
.chat topic show
.chat topic set &quot;Chat widget demo&quot;
.chat name add &quot;admin&quot; -group admin
.chat name add &quot;user&quot; -group users -color tomato
.chat message &quot;Chatwidget ready&quot; -type system
.chat message &quot;Hello, user&quot; -nick admin
.chat message &quot;Hello, admin&quot; -nick user
</pre> <p>A more extensive example is available by examining the code for the picoirc program in the tclapps repository which ties the tcllib <b>picoirc</b> package to this <b>chatwidget</b> package to create a simple irc client.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>chatwidget</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>SEE ALSO</h2>
<p>text(3tk)</p> <h2>KEYWORDS</h2>
<p>chat, chatwidget, composite widget, irc, mega-widget, widget</p>
