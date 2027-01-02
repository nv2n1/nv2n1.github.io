---
title: "sawfish-config(1)"
name: "sawfish-config"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sawfish-config/"
description: "sawfish-config – The Sawfish Configurator."
---

<p>sawfish-config – The Sawfish Configurator.</p> <h2>SYNOPSIS</h2>
<pre><code>sawfish-config [ --group=GROUP-NAME ] [ --flatten ]</code></pre><h2>DESCRIPTION</h2>
<p>This program can be used to manually invoke the Sawfish configurator, but usually it's called from the window manager itself.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--group=</b><i>GROUP-NAME</i><b> </b></dt> 
<dd>Display only <i>GROUP-NAME</i>.</dd> 
 
<dd><i>GROUP-NAME</i> should be one of these names: Sawfish, Appearance, Bindings, Focus, Minimizing/Maximizing, Miscellaneous, Move/Resize, Sounds, Window Rules, Workspaces</dd> 
<dt><b>--flatten</b></dt> 
<dd>display sub-groups inline instead of using a tree widget. In normal `tree' item, don't put frame the widgets</dd> 
<dt><b>--disable-nls</b></dt> 
<dd>Disable internationalization of messages.</dd> 
<dt><b>--help</b></dt> 
<dd>Prints help.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Christian Marillat marillat@debian.org for the <b>Debian GNU/Linux</b> system (but may be used by others).</p>
