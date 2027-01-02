---
title: "sayonara-ctl(1)"
name: "sayonara-ctl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sayonara-ctl/"
description: "sayonara-ctl – control sayonara via dbus"
---

<p>sayonara-ctl – control sayonara via dbus</p> <h2>SYNOPSIS</h2>
<pre><code>sayonara-ctl command [parameter]</code></pre><h2>DESCRIPTION</h2>
<p>sayonara-ctl is intended to control sayonara via its dbus interface. This is espcially useful for desktop environments which allow the user to map keyboard shortcuts to commands.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>play</b></dt> 
<dd>Start playback</dd> 
<dt><b>play-pause</b></dt> 
<dd>Toggle between playing and pause state</dd> 
<dt><b>pause</b></dt> 
<dd>Pause playback</dd> 
<dt><b>stop</b></dt> 
<dd>Stop playback</dd> 
<dt><b>seek-us microseconds</b></dt> 
<dd>Jump to position in microseconds</dd> 
<dt><b>set-shuffle 1</b></dt> 
<dd>Enable shuffling playback</dd> 
<dt><b>set-shuffle 0</b></dt> 
<dd>Disable shuffling playback</dd> 
<dt><b>next</b></dt> 
<dd>Jump to next track</dd> 
<dt><b>previous</b></dt> 
<dd>Jump to previous track</dd> 
<dt><b>set-volume &lt;volume&gt;</b></dt> 
<dd>Adjust volume. If volume is greater 1 it is devided by 100. See examples</dd> 
<dt><b>inc-volume</b></dt> 
<dd>Increase volume</dd> 
<dt><b>dec-volume</b></dt> 
<dd>Decrease volume</dd> 
<dt><b>raise</b></dt> 
<dd>Show Sayonara if hidden</dd> 
<dt><b>quit</b></dt> 
<dd>Quit Sayonara</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>Start playback</b></dt> 
<dd>sayonara-ctl play</dd> 
<dt><b>Jump to 1min 30sec</b></dt> 
<dd>sayonara-ctl seek-us 90000000</dd> 
<dt><b>Set volume to 75%</b></dt> 
<dd>sayonara-ctl set-volume 75</dd>
</dl> <h2>BUGS</h2>
<p>Please file in new bug reports at https://gitlab.com/luciocarreras/sayonara-player</p> <h2>AUTHOR</h2>
<p>Michael Lugmair (sayonara-player@posteo.org)</p>
