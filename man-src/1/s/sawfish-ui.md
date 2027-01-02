---
title: "sawfish-ui(1)"
name: "sawfish-ui"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sawfish-ui/"
description: "sawfish-ui – The Sawfish Configurator."
---

<p>sawfish-ui – The Sawfish Configurator.</p> <h2>SYNOPSIS</h2>
<pre><code>sawfish-ui [ --group=GROUP-NAME ] [ --flatten ] [ --single-level ] [ --socket-id=WINDOW-ID ]</code></pre><h2>DESCRIPTION</h2>
<p>This program can be used to invoke the GUI manually; if GNOME is being used, then the GNOME Control Center can also be used to customize certain classes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--group</b> 	 <b>GROUP-NAME</b> 	</dt> 
<dd>Display only <i>GROUP-NAME</i></dd> 
 
<dd><i>GROUP-NAME</i> should be one of these names Sawfish, Appearance, Bindings, Focus, Matched Windows, Minimizing/Maximizing, Miscellaneous, Move/Resize, Placement, Sounds, Workspaces</dd> 
<dt><b>--flatten</b></dt> 
<dd>display sub-groups inline instead of using a tree widget (good for control center). In normal `tree' item, don't put frame the widgets</dd> 
<dt><b>--single-level</b></dt> 
<dd>Don't display the tree widget.</dd> 
<dt><b>--socket-id</b> 	 <b>WINDOW-ID</b> 	</dt> 
<dd>This option allow the ui to be embedded in the gnome control center. This also disables the ok/cancel/etc buttons and enables a hacky protocol on stdin/stdout</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Christian Marillat marillat@debian.org for the <b>Debian GNU/Linux</b> system (but may be used by others).</p>
