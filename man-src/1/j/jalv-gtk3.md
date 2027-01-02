---
title: "jalv.gtk3(1)"
name: "jalv-gtk3"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jalv-gtk3/"
description: "jalv.gtk3 – run an LV2 plugin with a GTK3 interface"
---

<p><code>jalv.gtk3</code> – run an LV2 plugin with a GTK3 interface</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>jalv.gtk3</code></td> <td>[<code>-dghmpstx</code>] [<code>-b</code>, <code>--buffer-size</code>=<var>size</var>] [<code>-c</code>, <code>--control</code>=<var>setting</var>] [<code>-l</code>, <code>--load</code>=<var>dir</var>] [<code>-n</code>, <code>--jack-name</code>=<var>name</var>] [<code>-P</code>, <code>--preset</code>=<var>uri</var>] [<code>-r</code>, <code>--update-frequency</code>=<var>hz</var>] [<code>-S</code>, <code>--scale-factor</code>=<var>scale</var>] [<code>-U</code>, <code>--ui-uri</code>=<var>uri</var>] [<var>plugin_state</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>jalv.gtk3</code> is a simple LV2 host that runs a single plugin. This version has a GTK3 interface that shows either generic controls or a custom plugin GUI.</p>
<p><code>jalv.gtk3</code> has one positional argument, which can be a plugin URI, preset URI, or the path to a bundle or data file that describes one. If none is given, then a plugin selector dialog is initially displayed.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-b</code>, <code>--buffer-size</code>=<var>size</var></dt> 
<dd>Buffer size for plugin &lt;=&gt; UI communication.</dd> 
<dt><code>-c</code>, <code>--control</code>=<var>setting</var></dt> 
<dd>Set control value, for example, <code>-c</code> <var>vol=1.4</var> where “vol” is the symbol of some control port on the plugin.</dd> 
<dt><code>-d</code>, <code>--dump</code></dt> 
<dd>Dump plugin &lt;=&gt; UI communication.</dd> 
<dt><code>-g</code>, <code>--generic-ui</code></dt> 
<dd>Show generic UI instead of custom plugin GUI.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print the command line options.</dd> 
<dt><code>-l</code> <var>frames</var></dt> 
<dd>Length of an audio block.</dd> 
<dt><code>-m</code>, <code>--minimal-ui</code></dt> 
<dd>Show only the plugin interface without any application extras.</dd> 
<dt><code>-n</code>, <code>--jack-name</code>=<var>name</var></dt> 
<dd>Use the given JACK client name. Note that JACK may adjust the name if necessary unless <code>-x</code> is also given.</dd> 
<dt><code>-P</code>, <code>--preset</code>=<var>uri</var></dt> 
<dd>Load the given preset before running plugin.</dd> 
<dt><code>-p</code>, <code>--print-controls</code></dt> 
<dd>Print control output changes to <code>stdout</code>.</dd> 
<dt><code>-r</code>, <code>--update-frequency</code>=<var>hz</var></dt> 
<dd>Set the UI update frequency. By default the screen refresh rate is used, typically 30 or 60 Hz.</dd> 
<dt><code>-S</code>, <code>--scale-factor</code>=<var>factor</var></dt> 
<dd>Override the UI scale factor.</dd> 
<dt><code>-s</code>, <code>--show-hidden</code></dt> 
<dd>Show controls that are normally hidden.</dd> 
<dt><code>-t</code>, <code>--trace</code></dt> 
<dd>Print debug trace messages. This enables the “trace” LV2 log, which is used by some plugins to print debugging output. Some extra internal error messages are also enabled. Note that this may print in the audio thread, which can cause dropouts.</dd> 
<dt><code>-U</code>, <code>--ui-uri</code>=<var>uri</var></dt> 
<dd>Load the UI with the given URI.</dd> 
<dt><code>-x</code>, <code>--exact-jack-name</code></dt> 
<dd>Use only the exact JACK client name given by <code>-n</code> or exit if it's unavailable.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>LV2_PATH</code></dt> 
<dd>Search path for LV2 bundles, in <code>PATH</code> format.</dd>
</dl> <h2>SEE ALSO</h2>
<p>jalv(1), jalv.qt5(1)</p> <h2>AUTHORS</h2>
<p>jalv was written by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt; with contributions by others. The original GTK interface was added by Alexandros Theodotou and Nick Lanham.</p>
