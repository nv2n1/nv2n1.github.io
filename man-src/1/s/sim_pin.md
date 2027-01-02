---
title: "sim_pin(1)"
name: "sim_pin"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sim_pin/"
description: "sim_pin – GUI for displaying and setting one or more HAL inputs"
---

<p><b>sim_pin</b> - GUI for displaying and setting one or more HAL inputs</p>
 <h2>SYNOPSIS</h2>
<p>sim_pin [Options] name1 [name2 [name3 ...]]</p><p>Options: --help (shows help text) --title title_string</p><pre><code>For bit items, the name may include a /mode= specifier:
namei/mode=[pulse | toggle | hold]
(default is toggle)</code></pre><h2>DESCRIPTION</h2>
<p>HAL boolean items (bit) and numerical items (u32, s32, float) are supported.</p>
<p>If the named input is a numerical type, the GUI displays:</p>
<p> <br/> <b>Entry</b> Entry widget for value or a valid Tcl expression. <br/> <b>Set</b> Pushbutton to set new value from Entry (or use &lt;RETURN&gt;) <br/> <b>Reset</b> Pushbutton to reset to the value present on initiation</p>
<p>If the input is a <b>bit</b> type, the GUI shows a single pushbutton that is controlled by radio-button selectors:</p>
<p> <br/> mode=<b>pulse</b> Pulse input to 1 for each pushbutton press <br/> mode=<b>toggle</b> Toggle input for each pushbutton press <br/> mode=<b>hold</b> Set input to 1 while pushbutton pressed</p>
<p>If the bit item mode begins with an uppercase letter, the radio buttons for selecting other modes are not shown</p>

 <h2>NOTE</h2>
<p>LinuxCNC or a standalone HAL application must be running</p>
<p>A named item can specify a <b>pin</b>, <b>param</b>, or <b>signal</b>. The named item must be writable:</p>
<p> <br/> <b>pin IN or I/O</b> (and not connected to a signal with a writer) <br/> <b>param RW</b> <br/> <b>signal connected to a writable pin</b></p>
 <h2>USAGE</h2>
<p><b>sim_pin</b> can be used interactively from a shell command line or started automatically from a configuration INI file.</p>
 <h2>EXAMPLE</h2>
<p>Example for INI file usage:</p>
<p> <br/> [APPLICATIONS] <br/> DELAY = 5 <br/> APP = <b>sim_pin</b> \ <br/> halui.machine.off/mode=pulse \ <br/> ini.traj_arc_blend_enable \ <br/> motion-command-handler-tmax</p>
