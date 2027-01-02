---
title: "milltask(1)"
name: "milltask"
section: "1"
letter: "m"
url: "/docs/linux/man/1-milltask/"
description: "milltask – Non-realtime task controller for LinuxCNC"
---

<p><b>milltask</b> - Non-realtime task controller for LinuxCNC</p> <h2>DESCRIPTION</h2>
<p><b>milltask</b> is an internal process of LinuxCNC. It is generally not invoked directly but by an INI file setting: <b>[TASK]TASK=milltask</b>. The <b>milltask</b> process creates the <b>ini.*</b> HAL pins listed below and owned by the <b>inihal</b> component. These pins may be modified while LinuxCNC is running to alter values that are typically statically specified in an INI file.</p>
<p>The <b>inihal</b> pins are sampled in every task cycle, however, commands affected by their values typically use the value present at the time when the command is processed. Such commands include all codes handled by the interpreter (<b>G-code</b> programs and <b>MDI</b> commands) and NML <b>jogging</b> commands issued by a GUI (including <b>halui</b>). <b>Wheel jogging</b> is implemented in the realtime motion module so <b>inihal</b> pin changes (e.g., ini.*.max_velocity, ini.*.max_acceleration) may be honored as soon as altered values are propagated to the motion module.</p>
 <h2>PINS</h2> <h3>Per-joint pins (N == joint number)</h3>
<dl> 
<dt><b>ini.</b><i>N</i><b>.backlash</b></dt> 
<dd>Allows adjustment of <b>[JOINT_</b><i>N</i><b>]BACKLASH</b></dd> 
<dt><b>ini.</b><i>N</i><b>.ferror</b></dt> 
<dd>Allows adjustment of <b>[JOINT_</b><i>N</i><b>]FERROR</b></dd> 
<dt><b>ini.</b><i>N</i><b>.min_ferror</b></dt> 
<dd>Allows adjustment of <b>[JOINT_</b><i>N</i><b>]MIN_FERROR</b></dd> 
<dt><b>ini.</b><i>N</i><b>.min_limit</b></dt> 
<dd>Allows adjustment of <b>[JOINT_</b><i>N</i><b>]MIN_LIMIT</b></dd> 
<dt><b>ini.</b><i>N</i><b>.max_limit</b></dt> 
<dd>Allows adjustment of <b>[JOINT_</b><i>N</i><b>]MAX_LIMIT</b></dd> 
<dt><b>ini.</b><i>N</i><b>.max_velocity</b></dt> 
<dd>Allows adjustment of <b>[JOINT_</b><i>N</i><b>]MAX_VELOCITY</b></dd> 
<dt><b>ini.</b><i>N</i><b>.max_acceleration</b></dt> 
<dd>Allows adjustment of <b>[JOINT_</b><i>N</i><b>]MAX_ACCELERATION</b></dd> 
<dt><b>ini.</b><i>N</i><b>.home</b></dt> 
<dd>Allows adjustment of <b>[JOINT_</b><i>N</i><b>]HOME</b></dd> 
<dt><b>ini.</b><i>N</i><b>.home_offset</b></dt> 
<dd>Allows adjustment of <b>[JOINT_</b><i>N</i><b>]HOME_OFFSET</b></dd> 
<dt><b>ini.</b><i>N</i><b>.home_offset</b></dt> 
<dd>Allows adjustment of <b>[JOINT_</b><i>N</i><b>]HOME_SEQUENCE</b>  </dd>
</dl> <h3>Per-axis pins (L == axis letter)</h3>
<dl> 
<dt><b>ini.</b><i>L</i><b>.min_limit</b></dt> 
<dd>Allows adjustment of <b>[AXIS_</b><i>L</i><b>]MIN_LIMIT</b></dd> 
<dt><b>ini.</b><i>L</i><b>.max_limit</b></dt> 
<dd>Allows adjustment of <b>[AXIS_</b><i>L</i><b>]MAX_LIMIT</b></dd> 
<dt><b>ini.</b><i>L</i><b>.max_velocity</b></dt> 
<dd>Allows adjustment of <b>[AXIS_</b><i>L</i><b>]MAX_VELOCITY</b></dd> 
<dt><b>ini.</b><i>L</i><b>.max_acceleration</b></dt> 
<dd>Allows adjustment of <b>[AXIS_</b><i>L</i><b>]MAX_ACCELERATION</b>  </dd>
</dl> <h3>Global pins</h3>
<dl> 
<dt><b>ini.traj_default_acceleration</b></dt> 
<dd>Allows adjustment of <b>[TRAJ]DEFAULT_ACCELERATION</b></dd> 
<dt><b>ini.traj_default_velocity</b></dt> 
<dd>Allows adjustment of <b>[TRAJ]DEFAULT_VELOCITY</b></dd> 
<dt><b>ini.traj_max_acceleration</b></dt> 
<dd>Allows adjustment of <b>[TRAJ]MAX_ACCELERATION</b></dd> 
<dt><b>ini.traj_max_velocity</b></dt> 
<dd>Allows adjustment of <b>[TRAJ]MAX_VELOCITY</b>  </dd>
</dl> <h3>Global pins (arc_blend trajectory planner)</h3>
<dl> 
<dt><b>ini.traj_arc_blend_enable</b></dt> 
<dd>Allows adjustment of <b>[TRAJ]ARC_BLEND_ENABLE</b></dd> 
<dt><b>ini.traj_arc_blend_fallback_enable</b></dt> 
<dd>Allows adjustment of <b>[TRAJ]ARC_BLEND_FALLBACK_ENABLE</b></dd> 
<dt><b>ini.traj_arc_blend_gap_cycles</b></dt> 
<dd>Allows adjustment of <b>[TRAJ]ARC_OPTIMIZATION_DEPTH</b></dd> 
<dt><b>ini.traj_arc_blend_optimization_depth</b></dt> 
<dd>Allows adjustment of <b>[TRAJ]ARC_BLEND_GAP_CYCLES</b></dd> 
<dt><b>ini.traj_arc_blend_ramp_freq</b></dt> 
<dd>Allows adjustment of <b>[TRAJ]ARC_BLEND_RAMP_FREQ</b>  </dd>
</dl> <h2>NOTES</h2>
<p>The <b>inihal</b> pins cannot be linked or set in a HAL file that is specified by an INI file <b>[HAL]HALFILE</b> item because they are not created until <b>milltask</b> is started. The <b>inihal</b> pin values can be altered by independent halcmd programs specified by <b>[APPLICATION]APP</b> items or by GUIs that support a <b>[HAL]POSTGUI_HALFILE</b>.</p>
<p>The INI file is not automatically updated with values altered by <b>inihal</b> pin settings but can be updated using the calibration program (emccalib.tcl) when using a <b>[HAL]POSTGUI_HALFILE</b>.</p>
