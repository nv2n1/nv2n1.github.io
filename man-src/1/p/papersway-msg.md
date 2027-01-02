---
title: "papersway-msg(1)"
name: "papersway-msg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-papersway-msg/"
description: "papersway – PaperWM-like scrollable tiling window management for Sway/i3wm"
---

<p>papersway – PaperWM-like scrollable tiling window management for Sway/i3wm</p> <h2>VERSION</h2>
<p>version 3.000</p> <h2>SYNOPSIS</h2>
<pre><code>papersway [--i3status] [--cols=N|--cols-min-width=N] [--with-ws-cmd] [--debug]</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of PaperWM-like scrollable tiling window management for Sway/i3wm. If you like Sway/i3wm's commitments to stability, avoiding scope creep etc. but dislike the window management model, papersway is an alternative.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--i3status</b></dt> 
<dd>Start a background instance of <b>i3status</b>, filter and print its output.</dd> 
<dt><b>--cols=</b><i>N</i></dt> 
<dd>Set the number of columns on a new workspace. The default, and minimum, is 2. Incompatible with <i>--cols-min-width</i>.</dd> 
<dt><b>--cols-min-width=</b><i>N</i></dt> 
<dd>Set the number of columns on a new workspace to be the maximum that will fit while maintaining a column width of at least <i>N</i> pixels (with Sway, implicitly scaled by the output's scale factor). Incompatible with <i>--cols</i>.</dd> 
<dt><b>--with-ws-cmd</b></dt> 
<dd>Don't hide the workspace buttons, and when <i>--i3status</i>, don't include information about workspaces in the status output.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable some debug printing and don't hide Sway's workspace buttons.</dd>
</dl> <h2>USAGE</h2>
<p>Here we discuss how to integrate papersway into your existing Sway/i3wm configuration file, usually found at <i>~/.config/sway/config</i> or <i>~/.config/i3/config</i>, as appropriate.</p> <h3>Activation</h3>
<p>The recommended way to activate papersway is by using it as your bar command. For Sway,</p>

<pre>    bar {
        status_command papersway --i3status
        # [ .. further bar options .. ]
    }
</pre>
<p>and for i3,</p>

<pre>    bar {
        status_command papersway --i3status --with-ws-cmd
        workspace_command papersway-ws-cmd
        # [ .. further bar options .. ]
    }
</pre>
<p>This ensures that you can see a visual representation of your paper workspaces, which will be useful while getting the hang of papersway.</p> <h3>Binding keys</h3>
<p>Here are some sample bindings to get you started.</p>

<pre>    set $mod Mod4
    bindsym $mod+Left exec papersway-msg focus left
    bindsym $mod+Down focus down
    bindsym $mod+Up focus up
    bindsym $mod+Right exec papersway-msg focus right
    bindsym $mod+Shift+Left exec papersway-msg move left
    bindsym $mod+Shift+Down move down
    bindsym $mod+Shift+Up move up
    bindsym $mod+Shift+Right move exec papersway-msg move right
    bindsym $mod+f exec papersway-msg width toggle
    bindsym $mod+o exec papersway-msg other-column
    bindsym $mod+a exec papersway-msg fresh-workspace
    bindsym $mod+n exec papersway-msg fresh-workspace send
    bindsym $mod+t exec papersway-msg fresh-workspace take
    bindsym $mod+b exec papersway-msg bury-workspace
    bindsym $mod+Shift+b exec papersway-msg bury-column
    bindsym $mod+e exec papersway-msg absorb-expel left
    bindsym $mod+r exec papersway-msg absorb-expel right
    bindsym $mod+minus exec papersway-msg cols decr
    bindsym $mod+equal exec papersway-msg cols incr
    bindsym $mod+u exec papersway-msg workspace prev_on_output
    bindsym $mod+i exec papersway-msg workspace next_on_output
    bindsym $mod+Shift+u exec papersway-msg move-to-workspace prev_on_output
    bindsym $mod+Shift+i exec papersway-msg move-to-workspace next_on_output
    bindsym $mod+c [con_mark=caffeinated] inhibit_idle none; \
        inhibit_idle open, mark caffeinated
    bindsym $mod+Shift+c [con_mark=caffeinated] inhibit_idle none, \
        mark --toggle caffeinated
    for_window [con_mark=caffeinated] inhibit_idle open
</pre>
<p>Delete any bindings you have for the <i>split</i>, <i>splith</i>, <i>splitv</i>, <i>splitt</i>, <i>layout</i>, <i>focus parent</i> and <i>focus child</i> commands, to avoid confusion (on the parts of both yourself and of papersway).</p> <h3>Other configuration</h3>
<ul> <li>Set <i>focus_wrapping</i> to <i>no</i>.</li> <li>Set <i>default_orientation</i> to <i>horizontal</i>.</li> <li>Leave <i>workspace_layout</i> with its default value, <i>default</i>.</li>
</ul> <h2>SEE ALSO</h2>
<p>&lt;https://github.com/paperwm/PaperWM&gt;, <b><a href="/docs/linux/man/1-i3status/">i3status</a></b>(1), <b>sway</b>(5)</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2019-2026 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
