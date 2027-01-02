---
title: "gremlin_view(1)"
name: "gremlin_view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gremlin_view/"
description: "gremlin_view – G-code graphical preview"
---

<p>gremlin_view – G-code graphical preview</p> <h2>SYNOPSIS</h2>
<pre><code>gremlin_view</code></pre><h2>DESCRIPTION</h2>
<p><b>gremlin_view</b> is a Python wrapper for the gremlin G-code graphical preview</p>
<p>PGremlinView for gremlin with buttons for simpler embedding Standalone functionality if linuxcnc running A default ui file (gremlin_view.ui) is provided for a default button arrangement but a user may provide their own by supplying the glade_file argument. The following objects are mandatory: <br/> 'gremlin_view_window' toplevel window <br/> 'gremlin_view_hal_gremlin' hal_gremlin <br/> 'gremlin_view_box' HBox or VBox' containing hal_gremlin Optional radiobutton group names: <br/> 'select_p_view' <br/> 'select_x_view' <br/> 'select_y_view' <br/> 'select_z_view' <br/> 'select_z2_view' Optional checkbuttons names: <br/> 'enable_dro' <br/> 'show_machine_speed <br/> 'show_distance_to_go' <br/> 'show_limits' <br/> 'show_extents' <br/> 'show_tool' <br/> 'show_metric' Callbacks are provided for the following button actions <br/> on_clear_live_plotter_clicked <br/> on_enable_dro_clicked <br/> on_zoomin_pressed <br/> on_zoomout_pressed <br/> on_pan_x_minus_pressed <br/> on_pan_x_plus_pressed <br/> on_pan_y_minus_pressed <br/> on_pan_y_plus_pressed <br/> on_show_tool_clicked <br/> on_show_metric_clicked <br/> on_show_extents_clicked <br/> on_select_p_view_clicked <br/> on_select_x_view_clicked <br/> on_select_y_view_clicked <br/> on_select_z_view_clicked <br/> on_select_z2_view_clicked <br/> on_show_distance_to_go_clicked <br/> on_show_machine_speed_clicked <br/> on_show_limits_clicked</p>
 <h2>SEE ALSO</h2>
<p><b>http://wiki.linuxcnc.org/cgi-bin/wiki.pl?Gremlin</b> <b>LinuxCNC(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/LinuxCNC/.</p>
 <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by andypugh, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
