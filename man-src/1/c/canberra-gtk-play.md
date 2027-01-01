---

title: "canberra-gtk-play(1)"
name: "canberra-gtk-play"
section: "1"
letter: "c"
url: "/docs/linux/man/1-canberra-gtk-play/"
description: "canberra-gtk-play – play a sound event"
---

<p>canberra-gtk-play – play a sound event</p> <h2>SYNOPSIS</h2>
<pre><code>canberra-gtk-play [ OPTIONS... ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>canberra-gtk-play</b> command.</p>
<p><b>canberra-gtk-play</b> plays sound events that are specified by the XDG Sound Theme and Name Specification.</p> <h2>OPTIONS</h2> <h3>Application Options</h3>
<dl> 
<dt><b>-v</b>,<b> --version</b></dt> 
<dd>Display version number and quit</dd> 
<dt><b>-i</b>,<b> --id=</b><i>STRING</i></dt> 
<dd>Event sound identifier</dd> 
<dt><b>-f</b>,<b> --file=</b><i>PATH</i></dt> 
<dd>Play file</dd> 
<dt><b>-d</b>,<b> --description=</b><i>STRING</i></dt> 
<dd>Event sound description</dd> 
<dt><b>-c</b>,<b> --cache-control=</b>{ <i>permanent</i>|<i>volatile</i>|<i>never</i> }</dt> 
<dd>Specify how <b>canberra-gtk-play</b> manages its cache. <i>permanent</i> will cause the sample to be cached permanently, <i>volatile</i> to be cached until the cache needs to be freed.</dd> 
<dt><b>-l</b>,<b> --loop=</b><i>INTEGER</i></dt> 
<dd>Loop how many times (default: 1)</dd> 
<dt><b>-V</b>,<b> --volume=</b><i>STRING</i></dt> 
<dd>A floating point dB value for the sample volume (ex: 0.0)</dd> 
<dt><b>--property=</b><i>STRING</i></dt> 
<dd>An arbitrary property</dd> 
<dt><b>--display=</b><i>DISPLAY</i></dt> 
<dd>X display to use</dd>
</dl> <h3>Help Options</h3>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ Options</dd>
</dl> <h3>GTK+ Options</h3>
<dl> 
<dt><b>--class=</b><i>CLASS</i></dt> 
<dd>Program class as used by the window manager</dd> 
<dt><b>--name=</b><i>NAME</i></dt> 
<dd>Program name as used by the window manager</dd> 
<dt><b>--screen=</b><i>SCREEN</i></dt> 
<dd>X screen to use</dd> 
<dt><b>--sync</b></dt> 
<dd>Make X calls synchronous</dd> 
<dt><b>--gtk-module=</b><i>MODULES</i></dt> 
<dd>Load additional GTK+ modules</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal</dd>
</dl> <h2>AUTHORS</h2>
<p><b>canberra-gtk-play</b> is Copyright 2008 Lennart Poettering.</p>
<p>This manual page was written by Francois Wendling &lt;frwendling@free.fr&gt; for the Debian GNU/Linux system (but may be used by others).</p>
