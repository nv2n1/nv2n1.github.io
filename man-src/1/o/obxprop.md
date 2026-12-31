---

title: "obxprop(1)"
name: "obxprop"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obxprop/"
description: "openbox – A minimalistic, highly configurable, next generation window manager with extensive standards support."
---

<p>openbox – A minimalistic, highly configurable, next generation window manager with extensive standards support.</p> <h2>SYNOPSIS</h2>
<pre><code>openbox [--help] [--display DISPLAY] [--id ID] [--root] [--] [PROPERTY ...]</code></pre><h2>DESCRIPTION</h2>
<p>obxprop is a tool for displaying the properties on an x window.</p>
<p>This tool has a similar functionality to <b>xprop</b>, but obxprop allows you to see UTF-8 strings as text.</p>
<p>You may use the <b>--id</b> option to specify a window identifier, otherwise obxprop will allow you to select a window by clicking on it.</p>
<p>Primarily, this tool exists for Openbox users to see the value of the _OB_APP_NAME, _OB_APP_CLASS, _OB_APP_ROLE, and _OB_APP_TYPE properties, which Openbox uses for matching windows against user-defined application rules.</p> <h2>OPTIONS</h2>
<p>These are the possible options that <b>openbox</b> accepts:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show a summary of the options available.</dd> 
<dt><b>--display</b> DISPLAY</dt> 
<dd>Specify the X display to use.</dd> 
<dt><b>--id</b> ID</dt> 
<dd>Specify the window identifier for the window whose properties will be displayed.</dd>
</dl>
<p>Similar to <b>xprop</b>, you may pass one or more property names to have <b>openbox</b> limit its output to only the properties requested.</p> <h2>SEE ALSO</h2>
<p>openbox (1), <a href="/docs/linux/man/1-openbox-session/">openbox-session</a>(1), <a href="/docs/linux/man/1-openbox-gnome-session/">openbox-gnome-session</a>(1), <a href="/docs/linux/man/1-openbox-kde-session/">openbox-kde-session</a>(1).</p>
<p>Please report bugs to: <b>http://bugzilla.icculus.org/</b> <b></b></p>
