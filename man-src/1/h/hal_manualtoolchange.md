---
title: "hal_manualtoolchange(1)"
name: "hal_manualtoolchange"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hal_manualtoolchange/"
description: "hal_manualtoolchange – HAL non-realtime component to enable manual tool changes."
---

<p>hal_manualtoolchange – HAL non-realtime component to enable manual tool changes.</p> <h2>SYNOPSIS</h2>
<pre><code>loadusr hal_manualtoolchange</code></pre><h2>DESCRIPTION</h2>
<p>hal_manualtoolchange is a LinuxCNC non-realtime component that allows users with machines lacking automatic tool changers to make manual tool changes. In use when a M6 tool change is encountered, the motion component will stop the spindle and pause the program. The hal_manualtoolchange component will then receive a signal from the motion component causing it to display a tool change window prompting the user which tool number to load based on the last T- number programmed. The dialog will stay active until the &quot;continue&quot; button is pressed. When the &quot;continue&quot; button is pressed, hal_manualtoolchange will then signal the motion component that the tool change is complete thus allowing motion to turn the spindle back on and resume program execution.</p>
<p>Additionally, the hal_manualtoolchange component includes a hal pin for a button that can be connected to a physical button to complete the tool change and remove the window prompt (hal_manualtoolchange.change_button).</p>
<p>hal_manualtoolchange can be used even when AXIS is not used as the GUI. This component is most useful if you have presettable tools and you use the tool table.</p> <h2>PINS</h2>
<dl> 
<dt><b>hal_manualtoolchange.number s32 in</b></dt> 
<dd>Receives last programmed T- number.</dd> 
<dt><b>hal_manualtoolchange.change bit in</b></dt> 
<dd>Receives signal to do tool change.</dd> 
<dt><b>hal_manualtoolchange.changed bit out</b></dt> 
<dd>Signifies that the tool change is complete.</dd> 
<dt><b>hal_manualtoolchange.change_button bit in</b></dt> 
<dd>Pin to allow an external switch to signify that the tool change is complete.</dd>
</dl> <h2>USAGE</h2>
<p>Normal usage is to load the component in your HAL file and net the appropriate pins from the<i> motion</i> and<i> io</i> components. The following lines are typical in a HAL file when using the hal_manualtoolchange non-realtime component.</p>
<dl> 
<dt><b>loadusr -W hal_manualtoolchange</b></dt> 
<dd>This will load the hal_manualtoolchange non-realtime component waiting for the component to be ready before continuing.</dd> 
<dt><b>net tool-change iocontrol.0.tool-change =&gt; hal_manualtoolchange.change</b></dt> 
<dd>When an M6 code is run, motion sets <i> iocontrol.0.tool-change </i> to high indicating a tool change. This pin should be netted to <i> hal_manualtoolchange.change</i>. This causes the Tool change dialog to be displayed on screen and wait for the user to either click the continue button on the dialog or press an externally connected button.</dd> 
<dt><b>net tool-changed iocontrol.0.tool-changed &lt;= hal_manualtoolchange.changed</b></dt> 
<dd>When the Tool change dialog's continue button is pressed, it will set the <i>hal_manualtoolchange.changed</i> pin to high, this should be netted to the <i>iocontrol.0.tool-changed</i> pin, indicating to the motion controller that the tool change has been completed and can continue with the execution of the G-code program.</dd> 
<dt><b>net tool-number iocontrol.0.tool-prep-number =&gt; hal_manualtoolchange.number</b></dt> 
<dd>When a T- command is executed in a G-code program, the tool number will held in the <i>iocontrol.0.tool-prep-number. </i> This pin should be netted to <i>hal_manualtoolchange.number. </i> The value of this pin, the tool number is displayed in the tool change dialog to let the user know which tool should be loaded.</dd> 
<dt><b>net tool-prepare-loopback iocontrol.0.tool-prepare =&gt; iocontrol.0.tool-prepared</b></dt> 
<dd>The <i> iocontrol.0.tool-prepare </i> pin will go true when a T<i>n</i> tool prepare is requested. Since there is not automated tool changer this pin should be netted to <i> iocontrol.0.tool-prepared </i> to indocate that the tool has been prepared.</dd>
</dl>
<p>If you wish to use an external button to signal the hal_manualtoolchange component that the tool change is complete simply bring the button into HAL (via a parport input pin or a hostmot2 gpio input or similar), and wire it directly to the <i> hal_manualtoolchange.change_button </i> pin. For Example:</p>
<p><b>net tool-changed-btn hal_manualtoolchange.change_button &lt;= parport.0.pin-15-in</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-motion/">motion</a>(1), iocontrol(1), halcmd(1).</p>
