---
title: "halui(1)"
name: "halui"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halui/"
description: "halui – observe HAL pins and command LinuxCNC through NML"
---

<p>halui – observe HAL pins and command LinuxCNC through NML</p> <h2>SYNOPSIS</h2>
<pre><code>halui [-ini &lt;path-to-INI&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>halui</b> is used to build a User Interface using hardware knobs and switches. It exports a big number of pins, and acts accordingly when these change.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ini filename</b></dt> 
<dd>use the <i>filename</i> as the configuration file. Note: halui must find the nml file specified in the INI, usually that file is in the same folder as the INI, so it makes sense to run halui from that folder.</dd>
</dl> <h2>USAGE</h2>
<p>When run, <b>halui</b> will export a large number of pins. A user can connect those to his physical knobs &amp; switches &amp; leds, and when a change is noticed halui triggers an appropriate event.</p>
<p><b>halui</b> expects the signals to be debounced, so if needed (bad knob contact) connect the physical button to a HAL debounce filter first.</p>
 <h2>PINS</h2> <h3>Abort</h3>
<dl> 
<dt><b>halui.abort bit in </b></dt> 
<dd>pin for clearing most errors  </dd>
</dl> <h3>Tool</h3>
<dl> 
<dt><b>halui.tool.length-offset.a float out </b></dt> 
<dd>current applied tool length offset for the A axis</dd> 
<dt><b>halui.tool.length-offset.b float out </b></dt> 
<dd>current applied tool length offset for the B axis</dd> 
<dt><b>halui.tool.length-offset.c float out </b></dt> 
<dd>current applied tool length offset for the C axis</dd> 
<dt><b>halui.tool.length-offset.u float out </b></dt> 
<dd>current applied tool length offset for the U axis</dd> 
<dt><b>halui.tool.length-offset.v float out </b></dt> 
<dd>current applied tool length offset for the V axis</dd> 
<dt><b>halui.tool.length-offset.w float out </b></dt> 
<dd>current applied tool length offset for the W axis</dd> 
<dt><b>halui.tool.length-offset.x float out </b></dt> 
<dd>current applied tool length offset for the X axis</dd> 
<dt><b>halui.tool.length-offset.y float out </b></dt> 
<dd>current applied tool length offset for the Y axis</dd> 
<dt><b>halui.tool.length-offset.z float out </b></dt> 
<dd>current applied tool length offset for the Z axis</dd> 
<dt><b>halui.tool.diameter float out </b></dt> 
<dd>Current tool diameter, or 0 if no tool is loaded.</dd> 
<dt><b>halui.tool.number u32 out </b></dt> 
<dd>current selected tool  </dd>
</dl> <h3>Spindle</h3>
<dl> 
<dt><b>halui.spindle.N.brake-is-on bit out </b></dt> 
<dd>status pin that tells us if brake is on</dd> 
<dt><b>halui.spindle.N.brake-off bit in </b></dt> 
<dd>pin for deactivating the spindle brake</dd> 
<dt><b>halui.spindle.N.brake-on bit in </b></dt> 
<dd>pin for activating the spindle brake</dd> 
<dt><b>halui.spindle.N.decrease bit in </b></dt> 
<dd>a rising edge on this pin decreases the current spindle speed by 100</dd> 
<dt><b>halui.spindle.N.forward bit in </b></dt> 
<dd>a rising edge on this pin makes the spindle go forward</dd> 
<dt><b>halui.spindle.N.increase bit in </b></dt> 
<dd>a rising edge on this pin increases the current spindle speed by 100</dd> 
<dt><b>halui.spindle.N.is-on bit out </b></dt> 
<dd>status pin telling if the spindle is on</dd> 
<dt><b>halui.spindle.N.reverse bit in </b></dt> 
<dd>a rising edge on this pin makes the spindle go reverse</dd> 
<dt><b>halui.spindle.N.runs-backward bit out </b></dt> 
<dd>status pin telling if the spindle is running backward</dd> 
<dt><b>halui.spindle.N.runs-forward bit out </b></dt> 
<dd>status pin telling if the spindle is running forward</dd> 
<dt><b>halui.spindle.N.start bit in </b></dt> 
<dd>a rising edge on this pin starts the spindle</dd> 
<dt><b>halui.spindle.N.stop bit in </b></dt> 
<dd>a rising edge on this pin stops the spindle  </dd>
</dl> <h3>Spindle Override</h3>
<dl> 
<dt>(SO = spindle override. FO = feed override)</dt> 
 
<dt><b>halui.spindle.N.override.count-enable bit in (default: <b>TRUE</b>)</b></dt> 
<dd>When TRUE, modify spindle override when counts changes.</dd> 
<dt><b>halui.spindle.N.override.counts s32 in </b></dt> 
<dd>counts X scale = spindle override percentage</dd> 
<dt><b>halui.spindle.N.override.decrease bit in </b></dt> 
<dd>pin for decreasing the SO (-=scale)</dd> 
<dt><b>halui.spindle.N.override.direct-value bit in </b></dt> 
<dd>pin to enable direct spindle override value input</dd> 
<dt><b>halui.spindle.N.override.increase bit in </b></dt> 
<dd>pin for increasing the SO (+=scale)</dd> 
<dt><b>halui.spindle.N.override.reset bit in </b></dt> 
<dd>pin for resetting the scale SO value (scale=1.0)</dd> 
<dt><b>halui.spindle.N.override.scale float in </b></dt> 
<dd>pin for setting the scale of counts for SO</dd> 
<dt><b>halui.spindle.N.override.value float out </b></dt> 
<dd>current FO value  </dd>
</dl> <h3>Program</h3>
<dl> 
<dt><b>halui.program.block-delete.is-on bit out </b></dt> 
<dd>status pin telling that block delete is on</dd> 
<dt><b>halui.program.block-delete.off bit in </b></dt> 
<dd>pin for requesting that block delete is off</dd> 
<dt><b>halui.program.block-delete.on bit in </b></dt> 
<dd>pin for requesting that block delete is on</dd> 
<dt><b>halui.program.is-idle bit out </b></dt> 
<dd>status pin telling that no program is running</dd> 
<dt><b>halui.program.is-paused bit out </b></dt> 
<dd>status pin telling that a program is paused</dd> 
<dt><b>halui.program.is-running bit out </b></dt> 
<dd>status pin telling that a program is running</dd> 
<dt><b>halui.program.optional-stop.is-on bit out </b></dt> 
<dd>status pin telling that the optional stop is on</dd> 
<dt><b>halui.program.optional-stop.off bit in </b></dt> 
<dd>pin requesting that the optional stop is off</dd> 
<dt><b>halui.program.optional-stop.on bit in </b></dt> 
<dd>pin requesting that the optional stop is on</dd> 
<dt><b>halui.program.pause bit in </b></dt> 
<dd>pin for pausing a program</dd> 
<dt><b>halui.program.resume bit in </b></dt> 
<dd>pin for resuming a program</dd> 
<dt><b>halui.program.run bit in </b></dt> 
<dd>pin for running a program</dd> 
<dt><b>halui.program.step bit in </b></dt> 
<dd>pin for stepping in a program</dd> 
<dt><b>halui.program.stop bit in </b></dt> 
<dd>pin for stopping a program (note: this pin does the same thing as halui.abort)  </dd>
</dl> <h3>Mode</h3>
<dl> 
<dt><b>halui.mode.auto bit in </b></dt> 
<dd>pin for requesting auto mode</dd> 
<dt><b>halui.mode.is-auto bit out </b></dt> 
<dd>pin for auto mode is on</dd> 
<dt><b>halui.mode.is-joint bit out </b></dt> 
<dd>pin showing joint by joint jog mode is on</dd> 
<dt><b>halui.mode.is-manual bit out </b></dt> 
<dd>pin for manual mode is on</dd> 
<dt><b>halui.mode.is-mdi bit out </b></dt> 
<dd>pin for MDI mode is on</dd> 
<dt><b>halui.mode.is-teleop bit out </b></dt> 
<dd>pin showing coordinated jog mode is on</dd> 
<dt><b>halui.mode.joint bit in </b></dt> 
<dd>pin for requesting joint by joint jog mode</dd> 
<dt><b>halui.mode.manual bit in </b></dt> 
<dd>pin for requesting manual mode</dd> 
<dt><b>halui.mode.mdi bit in </b></dt> 
<dd>pin for requesting MDI mode</dd> 
<dt><b>halui.mode.teleop bit in </b></dt> 
<dd>pin for requesting coordinated jog mode  </dd>
</dl> <h3>MDI (optional)</h3>
<dl> 
<dt><b>halui.mdi-command-XX bit in</b></dt> 
<dd><b>halui</b> looks for INI variables named [HALUI]MDI_COMMAND, and exports a pin for each command it finds. When the pin is driven TRUE, <b>halui</b> runs the specified MDI command. XX is a two digit number starting at 00. If no [HALUI]MDI_COMMAND variables are set in the INI file, no halui.mdi-command-XX pins will be exported by halui.  </dd>
</dl> <h3>Mist coolant</h3>
<dl> 
<dt><b>halui.mist.is-on bit out </b></dt> 
<dd>pin for mist is on</dd> 
<dt><b>halui.mist.off bit in </b></dt> 
<dd>pin for stopping mist</dd> 
<dt><b>halui.mist.on bit in </b></dt> 
<dd>pin for starting mist  </dd>
</dl> <h3>Max-velocity</h3>
<dl> 
<dt><b>halui.max-velocity.count-enable bit in (default: <b>TRUE</b>)</b></dt> 
<dd>When True, modify max velocity when halui.max-velocity.counts changes.</dd> 
<dt><b>halui.max-velocity.counts s32 in </b></dt> 
<dd>When .count-enable is True, halui changes the max velocity in response to changes to this pin. It's usually connected to an MPG encoder on an operator's panel or jog pendant. When .count-enable is False, halui ignores this pin.</dd> 
<dt><b>halui.max-velocity.direct-value bit in </b></dt> 
<dd>When this pin is True, halui commands the max velocity directly to (.counts * .scale). When this pin is False, halui commands the max velocity in a relative way: change max velocity by an amount equal to (change in .counts * .scale).</dd> 
<dt><b>halui.max-velocity.increase bit in </b></dt> 
<dd>A positive edge (a False to True transition) on this pin increases the max velocity by the value of the .scale pin. (Note that halui always responds to this pin, independent of the .count-enable pin.)</dd> 
<dt><b>halui.max-velocity.decrease bit in </b></dt> 
<dd>A positive edge (a False to True transition) on this pin decreases the max velocity by the value of the .scale pin. (Note that halui always responds to this pin, independent of the .count-enable pin.)</dd> 
<dt><b>halui.max-velocity.scale float in </b></dt> 
<dd>This pin controls the scale of changes to the max velocity. Each unit change in .counts, and each positive edge on .increase and .decrease, changes the max velocity by .scale. The units of the .scale pin are machine-units per second.</dd> 
<dt><b>halui.max-velocity.value float out </b></dt> 
<dd>Current value for maximum velocity, in machine-units per second.  </dd>
</dl> <h3>Machine</h3>
<dl> 
<dt><b>halui.machine.units-per-mm float out </b></dt> 
<dd>pin for machine units-per-mm (inch:1/25.4, mm:1) according to INI file setting: [TRAJ]LINEAR_UNITS</dd> 
<dt><b>halui.machine.is-on bit out </b></dt> 
<dd>pin for machine is On/Off</dd> 
<dt><b>halui.machine.off bit in </b></dt> 
<dd>pin for setting machine Off</dd> 
<dt><b>halui.machine.on bit in </b></dt> 
<dd>pin for setting machine On  </dd>
</dl> <h3>Lube</h3>
<dl> 
<dt><b>halui.lube.is-on bit out </b></dt> 
<dd>pin for lube is on</dd> 
<dt><b>halui.lube.off bit in </b></dt> 
<dd>pin for stopping lube</dd> 
<dt><b>halui.lube.on bit in </b></dt> 
<dd>pin for starting lube  </dd>
</dl> <h3>Joint (<b>N</b> = joint number (0 ... num_joints-1))</h3>
<dl> 
<dt><b>halui.joint.N.select bit in </b></dt> 
<dd>pin for selecting joint <i>N</i></dd> 
<dt><b>halui.joint.N.is-selected bit out </b></dt> 
<dd>status pin that joint <i>N</i> is selected</dd> 
<dt><b>halui.joint.N.has-fault bit out </b></dt> 
<dd>status pin telling that joint <i>N</i> has a fault</dd> 
<dt><b>halui.joint.N.home bit in </b></dt> 
<dd>pin for homing joint <i>N</i></dd> 
<dt><b>halui.joint.N.is-homed bit out </b></dt> 
<dd>status pin telling that joint <i>N</i> is homed</dd> 
<dt><b>halui.joint.N.on-hard-max-limit bit out </b></dt> 
<dd>status pin telling that joint <i>N</i> is on the positive hardware limit</dd> 
<dt><b>halui.joint.N.on-hard-min-limit bit out </b></dt> 
<dd>status pin telling that joint <i>N</i> is on the negative hardware limit</dd> 
<dt><b>halui.joint.N.on-soft-max-limit bit out </b></dt> 
<dd>status pin telling that joint <i>N</i> is on the positive software limit</dd> 
<dt><b>halui.joint.N.on-soft-min-limit bit out </b></dt> 
<dd>status pin telling that joint <i>N</i> is on the negative software limit</dd> 
<dt><b>halui.joint.N.override-limits bit out </b></dt> 
<dd>status pin telling that joint <i>N</i>'s limits are temporarily overridden</dd> 
<dt><b>halui.joint.N.unhome bit in </b></dt> 
<dd>pin for unhoming joint <i>N</i></dd> 
<dt><b>halui.joint.selected u32 out </b></dt> 
<dd>selected joint number (0 ... num_joints-1)</dd> 
<dt><b>halui.joint.selected.has-fault bit out </b></dt> 
<dd>status pin selected joint is faulted</dd> 
<dt><b>halui.joint.selected.home bit in </b></dt> 
<dd>pin for homing the selected joint</dd> 
<dt><b>halui.joint.selected.is-homed bit out </b></dt> 
<dd>status pin telling that the selected joint is homed</dd> 
<dt><b>halui.joint.selected.on-hard-max-limit bit out </b></dt> 
<dd>status pin telling that the selected joint is on the positive hardware limit</dd> 
<dt><b>halui.joint.selected.on-hard-min-limit bit out </b></dt> 
<dd>status pin telling that the selected joint is on the negative hardware limit</dd> 
<dt><b>halui.joint.selected.on-soft-max-limit bit out </b></dt> 
<dd>status pin telling that the selected joint is on the positive software limit</dd> 
<dt><b>halui.joint.selected.on-soft-min-limit bit out </b></dt> 
<dd>status pin telling that the selected joint is on the negative software limit</dd> 
<dt><b>halui.joint.selected.override-limits bit out </b></dt> 
<dd>status pin telling that the selected joint's limits are temporarily overridden</dd> 
<dt><b>halui.joint.selected.unhome bit in </b></dt> 
<dd>pin for unhoming the selected joint  </dd>
</dl> <h3>Joint jogging (<b>N</b> = joint number (0 ... num_joints-1))</h3>
<p><b>halui.joint.jog-deadband float in </b> pin for setting jog analog deadband (jog analog inputs smaller/slower than this (in absolute value) are ignored)</p>
<dl> 
<dt><b>halui.joint.jog-speed float in </b></dt> 
<dd>pin for setting jog speed for plus/minus jogging.</dd> 
<dt><b>halui.joint.N.analog float in </b></dt> 
<dd>pin for jogging the joint <i>N</i> using an float value (e.g. joystick). The value, typically set between 0.0 and ±1.0, is used as a jog-speed multiplier.</dd> 
<dt><b>halui.joint.N.increment float in </b></dt> 
<dd>pin for setting the jog increment for joint <i>N</i> when using increment-plus/minus</dd> 
<dt><b>halui.joint.N.increment-minus bit in </b></dt> 
<dd>a rising edge will will make joint <i>N</i> jog in the negative direction by the increment amount</dd> 
<dt><b>halui.joint.N.increment-plus bit in </b></dt> 
<dd>a rising edge will will make joint <i>N</i> jog in the positive direction by the increment amount</dd> 
<dt><b>halui.joint.N.minus bit in </b></dt> 
<dd>pin for jogging joint <i>N</i> in negative direction at the halui.joint.jog-speed velocity</dd> 
<dt><b>halui.joint.N.plus bit in </b></dt> 
<dd>pin for jogging joint <i>N</i> in positive direction at the halui.joint.jog-speed velocity</dd> 
<dt><b>halui.joint.selected.increment float in </b></dt> 
<dd>pin for setting the jog increment for the selected joint when using increment-plus/minus</dd> 
<dt><b>halui.joint.selected.increment-minus bit in </b></dt> 
<dd>a rising edge will will make the selected joint jog in the negative direction by the increment amount</dd> 
<dt><b>halui.joint.selected.increment-plus bit in </b></dt> 
<dd>a rising edge will will make the selected joint jog in the positive direction by the increment amount</dd> 
<dt><b>halui.joint.selected.minus bit in </b></dt> 
<dd>pin for jogging the selected joint in negative direction at the halui.joint.jog-speed velocity</dd> 
<dt><b>halui.joint.selected.plus</b></dt> 
<dd>pin for jogging the selected joint bit in in positive direction at the halui.joint.jog-speed velocity  </dd>
</dl> <h3>Axis <b>(</b><b>L</b> = axis letter (xyzabcuvw)</h3>
<dl> 
<dt><b>halui.axis.L.select bit in </b></dt> 
<dd>pin for selecting axis by letter</dd> 
<dt><b>halui.axis.L.is-selected bit out </b></dt> 
<dd>status pin that axis <i>L</i> is selected</dd> 
<dt><b>halui.axis.L.pos-commanded float out float out </b></dt> 
<dd>Commanded axis position in machine coordinates</dd> 
<dt><b>halui.axis.L.pos-feedback float out float out </b></dt> 
<dd>Feedback axis position in machine coordinates</dd> 
<dt><b>halui.axis.L.pos-relative float out float out </b></dt> 
<dd>Commanded axis position in relative coordinates  </dd>
</dl> <h3>Axis Jogging (<b>L</b> = axis letter (xyzabcuvw)</h3>
<dl> 
<dt><b>halui.axis.jog-deadband float in </b></dt> 
<dd>pin for setting jog analog deadband (jog analog inputs smaller/slower than this (in absolute value) are ignored)</dd> 
<dt><b>halui.axis.jog-speed float in </b></dt> 
<dd>pin for setting jog speed for plus/minus jogging.</dd> 
<dt><b>halui.axis.L.analog float in </b></dt> 
<dd>pin for jogging the axis L using an float value (e.g. joystick). The value, typically set between 0.0 and ±1.0, is used as a jog-speed multiplier.</dd> 
<dt><b>halui.axis.L.increment float in </b></dt> 
<dd>pin for setting the jog increment for axis L when using increment-plus/minus</dd> 
<dt><b>halui.axis.L.increment-minus bit in </b></dt> 
<dd>a rising edge will will make axis <i>L</i> jog in the negative direction by the increment amount</dd> 
<dt><b>halui.axis.L.increment-plus bit in </b></dt> 
<dd>a rising edge will will make axis <i>L</i> jog in the positive direction by the increment amount</dd> 
<dt><b>halui.axis.L.minus bit in </b></dt> 
<dd>pin for jogging axis <i>L</i> in negative direction at the halui.axis.jog-speed velocity</dd> 
<dt><b>halui.axis.L.plus bit in </b></dt> 
<dd>pin for jogging axis <i>L</i> in positive direction at the halui.axis.jog-speed velocity</dd> 
<dt><b>halui.axis.selected u32 out </b></dt> 
<dd>selected axis (by index: 0:x 1:y 2:z 3:a 4:b 5:cr 6:u 7:v 8:w)</dd> 
<dt><b>halui.axis.selected.increment float in </b></dt> 
<dd>pin for setting the jog increment for the selected axis when using increment-plus/minus</dd> 
<dt><b>halui.axis.selected.increment-minus bit in </b></dt> 
<dd>a rising edge will will make the selected axis jog in the negative direction by the increment amount</dd> 
<dt><b>halui.axis.selected.increment-plus bit in </b></dt> 
<dd>a rising edge will will make the selected axis jog in the positive direction by the increment amount</dd> 
<dt><b>halui.axis.selected.minus bit in </b></dt> 
<dd>pin for jogging the selected axis in negative direction at the halui.axis.jog-speed velocity</dd> 
<dt><b>halui.axis.selected.plus</b></dt> 
<dd>pin for jogging the selected axis bit in in positive direction at the halui.axis.jog-speed velocity  </dd>
</dl> <h3>Flood coolant</h3>
<dl> 
<dt><b>halui.flood.is-on bit out </b></dt> 
<dd>pin for flood is on</dd> 
<dt><b>halui.flood.off bit in </b></dt> 
<dd>pin for stopping flood</dd> 
<dt><b>halui.flood.on bit in </b></dt> 
<dd>pin for starting flood  </dd>
</dl> <h3>Feed Override</h3>
<dl> 
<dt><b>halui.feed-override.count-enable bit in (default: <b>TRUE</b>)</b></dt> 
<dd>When TRUE, modify feed override when counts changes.</dd> 
<dt><b>halui.feed-override.counts s32 in </b></dt> 
<dd>counts X scale = feed override percentage</dd> 
<dt><b>halui.feed-override.decrease bit in </b></dt> 
<dd>pin for decreasing the FO (-=scale)</dd> 
<dt><b>halui.feed-override.direct-value bit in </b></dt> 
<dd>pin to enable direct value feed override input</dd> 
<dt><b>halui.feed-override.increase bit in </b></dt> 
<dd>pin for increasing the FO (+=scale)</dd> 
<dt><b>halui.feed-override.reset bit in </b></dt> 
<dd>pin for resetting the FO (scale=1.0)</dd> 
<dt><b>halui.feed-override.scale float in </b></dt> 
<dd>pin for setting the scale on changing the FO</dd> 
<dt><b>halui.feed-override.value float out </b></dt> 
<dd>current feed override value  </dd>
</dl> <h3>Rapid Override</h3>
<dl> 
<dt><b>halui.rapid-override.count-enable bit in (default: <b>TRUE</b>)</b></dt> 
<dd>When TRUE, modify rapid override when counts changes.</dd> 
<dt><b>halui.rapid-override.counts s32 in </b></dt> 
<dd>counts X scale = rapid override percentage</dd> 
<dt><b>halui.rapid-override.decrease bit in </b></dt> 
<dd>pin for decreasing the rapid override (-=scale)</dd> 
<dt><b>halui.rapid-override.direct-value bit in </b></dt> 
<dd>pin to enable direct value rapid override input</dd> 
<dt><b>halui.rapid-override.increase bit in </b></dt> 
<dd>pin for increasing the rapid override (+=scale)</dd> 
<dt><b>halui.rapid-override.reset bit in </b></dt> 
<dd>pin for resetting the rapid override (scale=1.0)</dd> 
<dt><b>halui.rapid-override.scale float in </b></dt> 
<dd>pin for setting the scale on changing the rapid override</dd> 
<dt><b>halui.rapid-override.value float out </b></dt> 
<dd>current rapid override value  </dd>
</dl> <h3>E-stop</h3>
<dl> 
<dt><b>halui.estop.activate bit in </b></dt> 
<dd>pin for setting E-stop (LinuxCNC internal) On</dd> 
<dt><b>halui.estop.is-activated bit out </b></dt> 
<dd>pin for displaying E-stop state (LinuxCNC internal) On/Off</dd> 
<dt><b>halui.estop.reset bit in </b></dt> 
<dd>pin for resetting E-stop (LinuxCNC internal) Off  </dd>
</dl> <h3>Homing</h3>
<dl> 
<dt><b>halui.home-all bit in </b></dt> 
<dd>pin for requesting home-all (only available when a valid homing sequence is specified)  </dd>
</dl> <h2>SEE ALSO</h2>
<p>axis(1), iocontrol(1)</p>
 <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>Written by Alex Joni, as part of the LinuxCNC project. Updated by John Thornton</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006 Alex Joni. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
