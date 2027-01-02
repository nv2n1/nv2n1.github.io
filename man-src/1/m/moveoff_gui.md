---
title: "moveoff_gui(1)"
name: "moveoff_gui"
section: "1"
letter: "m"
url: "/docs/linux/man/1-moveoff_gui/"
description: "moveoff_gui – a GUI for the moveoff component"
---

<p>moveoff_gui – a GUI for the moveoff component</p>
 <h2>SYNOPSIS</h2>
<p>moveoff_gui [--help | -- -h | -?]</p><p>moveoff_gui [options]</p><h2>DESCRIPTION</h2>
<p>Moveoff_gui is a sample graphical user interface (GUI) for controlling a HAL moveoff component to implement HAL-only offsets. See the manpage (man moveoff) for <b>IMPORTANT</b> <b>limitations and warnings</b>.</p>
<p>Supported configurations must use a known kinematics module with <b>KINEMATICS_TYPE = KINEMATICS_IDENTITY</b>. The modules currently supported are: <br/> <b>trivkins</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help | -? | -- -h</b></dt> 
<dd>Show options and exit  </dd> 
<dt><b>-mode</b> <b>onpause</b> | always</dt> 
<dd>onpause: popup GUI to control offsets when program paused <br/> always: show GUI to control offsets always <br/> Default: <b>onpause</b>  </dd> 
<dt><b>-axes</b> <i>axis-names</i></dt> 
<dd>Letters from set of {x y z a b c u v w} <br/> Examples: -axes x, -axes xyz, -axes xz (no spaces) <br/> Default: <b>xyz</b>  </dd> 
<dt><b>-inc</b> <i>incrementvalue</i></dt> 
<dd>Specify one increment value per -inc (up to 4) <br/> Defaults: <b> 0.001 0.01 0.10 1.0</b>  </dd> 
<dt><b>-size</b> <i>integer</i></dt> 
<dd>Overall gui size is based on font size, typically 8 - 20 <br/> Default: <b>14</b>  </dd> 
<dt><b>-loc</b> center | +x+y</dt> 
<dd>Initial location on screen <br/> Examples: -loc center, -loc +20+100 <br/> Default: <b>center</b>  </dd> 
<dt><b>-autoresume</b></dt> 
<dd>Resume program when move-enable deasserted <br/> Default: notused  </dd> 
<dt><b>-delay</b> <i>delay secs</i></dt> 
<dd>Delay for autoresume (allow time to restore spindle speed etc) Default: <b>5</b>  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<p>These options are available for special cases:</p>

<dl> 
<dt><b>-noentry</b></dt> 
<dd>Disables creation of entry widgets <br/> Default: notused  </dd> 
<dt><b>-no_resume_inhibit</b></dt> 
<dd>Disable use of resume-inhibit to controlling gui <br/> Default: notused  </dd> 
<dt><b>-no_pause_requirement</b></dt> 
<dd>Disable check for halui.program.is-paused <br/> Default: notused  </dd> 
<dt><b>-no_cancel_autoresume</b></dt> 
<dd>Useful for retracting offsets with simple external controls <br/> Default: notused  </dd> 
<dt><b>-no_display</b></dt> 
<dd>Use when both external controls and external displays are in use <br/> Default: notused  </dd>
</dl> <h2>NOTES</h2>
<p>LinuxCNC must be running.</p>
<p>Halui must be loaded, typical INI file setting: <br/> <b>[HAL]HALUI = halui</b>.</p>
<p>The moveoff component must be loaded with the name 'mv' as: <br/> <b>loadrt moveoff names=mv personality=number_of_axes</b></p>
<p>If the pin mv.motion-enable is <b>not</b> connected when moveoff_gui is started, <b>controls will be provided</b> to enable offsets and set offset values. If the pin <b>is</b> connected, <b>only a display</b> of offsets is shown and control must be made by <b>external</b> HAL connections.</p>
<p>If a pin named *.resume-inhibit exists and is not connected, it will be set while offsets are applied. This pin may be provided by the controlling LinuxCNC GUI in use. Use of the pin may be disabled with the option -no_resume_inhibit.</p>
<p>The -autoresume option uses halui.program.resume to automatically resume program execution when the move-enable pin is deactivated and all offsets are removed. The resume pin is not activated until an additional interval (-delay delay_secs) elapses. This delay interval may be useful for restarting related equipment (a spindle motor for example) While timing the delay, a popup is offered to cancel the automatic program resumption.</p>
 <h2>USAGE</h2>
<p>The INI file in the configuration directory must provide HALFILEs to loadrt the moveoff component, connect its pins, and addf its read and write functions in the proper order. These steps can be done at runtime using an existing configuration INI file and specifying a system library HALFILE <b>hookup_moveoff.tcl</b> as illustrated below:</p>
<p><b>[HAL]</b> <br/> HALUI = halui <br/> HALFILE = user_halfile_1 <br/> etc ... <br/> HALFILE = user_halfile_n <br/> <b>HALFILE = LIB:hookup_moveoff.tcl</b></p>
<p>The <b>hookup_moveoff.tcl</b> HAL file will use INI file settings for the moveoff component control pins:</p>
<p><b>[OFFSET]</b> <br/> EPSILON = <br/> WAYPOINT_SAMPLE_SECS = <br/> WAYPOINT_THRESHOLD = <br/> BACKTRACK_ENABLE =</p>
<p>The <b>hookup_moveoff.tcl</b> will use INI file settings for the moveoff per-axis limits:</p>
<p><b>[AXIS_m]</b> <br/> OFFSET_MAX_VELOCITY = <br/> OFFSET_MAX_ACCELERATION = <br/> OFFSET_MAX_LIMIT = <br/> OFFSET_MIN_LIMIT =</p>
<p>The moveoff_gui program should be specified in the APPLICATIONS stanza of the INI file, for example:</p>
<p><b>[APPLICATIONS]</b> <br/> DELAY = delay_in_secs_to_allow_hal_connections <br/> <b>APP = moveoff_gui -option1 -option2 ...</b></p> <h2>SEE ALSO</h2>
<p>Simulation configurations that demonstrate the moveoff_gui and the moveoff component are located in:</p>
<p> <br/> configs/sim/axis/moveoff (axis-ui) <br/> configs/sim/touchy/ngcgui (touchy-ui)</p>
<p>See also <b>moveoff</b>(9) for details on the component.</p>
