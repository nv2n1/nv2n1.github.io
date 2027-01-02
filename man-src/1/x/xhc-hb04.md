---
title: "xhc-hb04(1)"
name: "xhc-hb04"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xhc-hb04/"
description: "xhc-hb04 – HAL non-realtime component for the xhc-hb04 pendant."
---

<p>xhc-hb04 – HAL non-realtime component for the xhc-hb04 pendant.</p>
 <h2>DESCRIPTION</h2>
<p>The xhc-hb04 component supports a common USB pendant that provides a number of pushbuttons, a manual pulse generator (mpg or jog wheel), and a selector switch for the wheel.</p>
<p>There are at least two hardware versions -- one with 16 buttons and a more common one with 18 buttons. The information herein is based on the 18 button device with a USB Vendor:Product code of 10CE:EB70.</p>
<p>In addition to buttons, the pendant provides an LCD display for the current stepsize multiplier (from a set of available integer values), position (absolute and relative, labeled MC and WC respectively), feedrate (override percent and value in units per minute), and spindle speed (override percent and value in revolutions per minute (RPM)). The display is managed by a rotary switch that selects one of four axes for wheel positioning, feed override, spindle override, or OFF.</p>
<p>The pendant display, its rotary selector switch, and the component pin names use designators x,y,z,a. While this arrangement presumes a machine configured as XYZA, the pins can be assigned independently as required in a HAL configuration.</p>
 <h2>UDEV</h2>
<p>The xhc-hb04 executable needs permission for reading the pendant's USB device. Debian package installs (debs) handle this automatically but Run-In-Place (RIP) builds may need a udev rules file. This file should be created (using sudo and a text editor) as:</p>

<pre><b>/etc/udev/rules.d/99-xhc-hb04.rules</b> with the single line:
ATTR{idProduct}==&quot;eb70&quot;, ATTR{idVendor}==&quot;10ce&quot;, MODE=&quot;0666&quot;, OWNER=&quot;root&quot;, GROUP=&quot;plugdev&quot;</pre>
 <h2>Standalone Usage</h2>
<p>The xhc-hb04 program can be run from the command line without LinuxCNC to test a pendant in a simulation mode. This standalone mode is used to identify the button codes produced for each button press and to verify proper counting of the jog wheel. The identified button codes can be used to create a <b>button-cfg-file</b>. When a <b>button-cfg-file</b> exists, pendant operation can be verified using the -I option to specify the file.</p>
<p>Usage:</p>
<p>$ xhc-hb04 [options]</p>
 <h2>Options</h2>
<dl> 
<dt><b>-h</b> list command line options and exit</dt> 
 
<dt><b>-I button-cfg-file</b> (see below for file format)</dt> 
 
<dt><b>-H</b> run in real-time HAL mode (simulation mode is default)</dt> 
 
<dt><b>-x</b> wait for pendant detection before creating HAL pins.</dt> 
 
<dt><b>-s </b><i> n</i> <i>n</i> is one of the following stepsize sequences</dt> 

</dl>
<p> <br/> 1: 1,10,100,1000 (default) <br/> 2: 1,5,10,20 <br/> 3: 1,10,100 <br/> 4: 1,5,10,20,50,100 <br/> 5: 1,10,50,100,1000 <br/> The stepsize selected is always multiplied by 0.001</p>
 <h2>button-cfg-file format</h2>
<p>Standard configuration files are provided in the distribution for known button configurations:</p>
<pre>   /usr/share/linuxcnc/hallib/xhc-hb04-layout1.cfg
   /usr/share/linuxcnc/hallib/xhc-hb04-layout2.cfg
or for a RIP build:
   rip_base_dir/lib/hallib/xhc-hb04-layout1.cfg
   rip_base_dir/lib/hallib/xhc-hb04-layout2.cfg</pre>
<p>layout1 describes the 16 button pendant, layout2 describes the more common 18 button pendant.</p>
<p>The button configuration file follows the same format as INI files but should use a file suffix of .cfg.</p>

<pre>File format:
  [XHC-HB04]
  BUTTON=X1:button-thename1
  BUTTON=X2:button-thename2
  BUTTON=X3:button-thename3
  etc.</pre>
<p>XN is the code reported for a button press and button-thenameN is the name to be assigned to the pin created for the button.</p>
 <h2>HAL Usage</h2>
<p>Use the -H option to specify HAL mode and other options as required:</p>
<p><i>loadusr -W </i> <b>xhc-hb04</b> <i>-H [Options]</i></p>
<p>Example: <i>loadusr -W </i> <b>xhc-hb04</b> <i>-H -I path_to_cfg_file -s 2</i></p>
 <h2>Input Pins (Control)</h2>
<dl> 
<dt>(bit in) <i>xhc-hb04.stepsize-up</i></dt> 
<dd>A 1 pulse on this pin changes the stepsize to the next higher stepsize in the stepsize sequence specified in the xhc-hb04 (loadusr) command.</dd> 
<dt>(bit in) <i>xhc-hb04.stepsize-down</i></dt> 
<dd>A 1 pulse on this pin changes the stepsize to the next lower stepsize in the stepsize sequence specified in the xhc-hb04 (loadusr) command.  </dd>
</dl> <h2>Input Pins (to the pendant LCD display)</h2>
<dl> 
<dt>(float in) <i>xhc-hb04.[xyza].pos-absolute</i></dt> 
<dd>Absolute position display. The LCD display for pos-absolute is fixed format with a sign, 4 number digits and 3 fraction digits (+XXXX.XXX), require: -9999.999 &lt;= value &lt;= 9999.999 (typically connect to: halui.axis.N.pos-feedback).</dd> 
<dt>(float in) <i>xhc-hb04.[xyza].pos-relative</i></dt> 
<dd>Relative position display (typically connect to: halui.axis.N.pos-relative). The LCD display for pos-relative is fixed format with a sign, 4 number digits and 3 fraction digits (+XXXX.XXX), require: -9999.999 &lt;= value &lt;= 9999.999.  </dd> 
<dt>(float in) <i>xhc-hb04.feed-override</i></dt> 
<dd>Feed-override value. The float value is converted to a 16 bit integer and multiplied by 100 in order to display as percent, require: 0 &lt;= pinvalue &lt;= 655 (typically connect to: halui.feed-override.value).</dd> 
<dt>(float in) <i>xhc-hb04.feed-value</i></dt> 
<dd>Current Feed-value (units/sec). The float value is converted to a 16 bit integer and multiplied by 60 in order to display as units-per-minute, require: 0 &lt;= pinvalue &lt;= 1092 (65520 units-per-minute) (typically connect to: motion.current-vel).  </dd> 
<dt>(float in) <i>xhc-hb04.spindle-override</i></dt> 
<dd>Spindle-override value. The float value is converted to a 16 bit integer and multiplied by 100 in order to display as percent, require: 0 &lt;= pinvalue &lt;= 655) (typically connect to: halui.spindle-override.value).</dd> 
<dt>(float in) <i>xhc-hb04.spindle-rps</i></dt> 
<dd>Spindle speed in RPS (revolutions per second). The float value is converted to a 16 bit integer and multiplied by 60 in order to display as RPMs, require: 0 &lt;= pinvalue &lt;= 1092 (65520 RPM) (typically connect to: spindle.N.speed-out-rps-abs).</dd> 
<dt>(bit in) <i>xhc-hb04.inch-icon</i></dt> 
<dd>Use inch icon (default is mm):  </dd>
</dl> <h2>Output Pins (Status)</h2>
<dl> 
<dt>(bit out) <i>xhc-hb04.sleeping</i></dt> 
<dd>True when the driver receives a pendant inactive (sleeping) message.</dd> 
<dt>(bit out) <i>xhc-hb04.jog.enable-off</i></dt> 
<dd>True when the pendant rotary selector switch is in the OFF position or when the pendant is sleeping.</dd> 
<dt>(bit out) <i>xhc-hb04.enable-[xyza]</i></dt> 
<dd>True when the pendant rotary selector switch is in the [xyza] position and not sleeping.</dd> 
<dt>(bit out) <i>xhc-hb04.enable-spindle-override</i></dt> 
<dd>True when the pendant rotary selector switch is in the Spindle position and not sleeping (typically connect to: halui.spindle-override-count-enable).</dd> 
<dt>(bit out) <i>xhc-hb04.enable-feed-override</i></dt> 
<dd>True when the pendant rotary selector switch is in the feed position and not sleeping (typically connect to: halui.feed-override-count-enable).</dd> 
<dt>(bit out) <i>xhc-hb04.connected</i></dt> 
<dd>True when connection to the pendant is established over the USB interface.</dd> 
<dt>(bit out) <i>xhc-hb04.require_pendant</i></dt> 
<dd>True if driver started with the -x option.</dd> 
<dt>(s32 out) <i>xhc-hb04.stepsize</i></dt> 
<dd>Current stepsize in the stepsize sequence as controlled by the stepsize-up and/or stepsize-down pins.  </dd>
</dl> <h2>Output Pins (for jogging using axis.N.jog-counts)</h2>
<dl> 
<dt>(s32 out) <i>xhc-hb04.jog.counts</i></dt> 
<dd>Number of counts of the wheel since start-up (50 counts per wheel revolution) (typically connect to axis.N.jog-counts (lowpass filtering may be helpful)).</dd> 
<dt>(s32 out) <i>xhc-hb04.jog.counts-neg</i></dt> 
<dd>The value of the xhc-hb04.jog.counts multiplied by -1.</dd> 
<dt>(float out) <i>xhc-hb04.jog.scale</i></dt> 
<dd>Value is the current stepsize multiplied by 0.001 (typically connect to axis.N.jog-scale).  </dd>
</dl> <h2>Experimental: Pins for halui plus/minus jogging.</h2>
<p>These pins provide some support for non-trivkins, world mode jogging.</p>
<dl> 
<dt>(float in) <i>xhc-hb04.jog.max-velocity</i></dt> 
<dd>Connect to halui.max-velocity.value.</dd> 
<dt>(float out) <i>xhc-hb04.jog.velocity</i></dt> 
<dd>Connect to halui.jog-speed.</dd> 
<dt>(bit out) <i>xhc-hb04.jog.plus-[xyza]</i></dt> 
<dd>Connect to halui.jog.N.plus.</dd> 
<dt>(bit out) <i>xhc-hb04.jog.minus-[xyza]</i></dt> 
<dd>Connect to halui.jog.N.minus.</dd> 
<dt>(float out) <i>xhc-hb04.jog.increment</i></dt> 
<dd>Debug pin -- abs(delta_pos).  </dd>
</dl> <h2>Button output pins (for the 18 button, layout2 pendant)</h2>
<p>The output bit type pins are TRUE when the button is pressed.</p>

<pre>ROW 1
    (bit out) xhc-hb04.button-reset
    (bit out) xhc-hb04.button-stop
ROW 2
    (bit out) xhc-hb04.button-goto-zero
    (bit out) xhc-hb04.button-rewind
    (bit out) xhc-hb04.button-start-pause
    (bit out) xhc-hb04.button-probe-z
ROW 3
   (bit out) xhc-hb04.button-spindle
   (bit out) xhc-hb04.button-half
   (bit out) xhc-hb04.button-zero
   (bit out) xhc-hb04.button-safe-z
ROW 4
   (bit out) xhc-hb04.button-home
   (bit out) xhc-hb04.button-macro-1
   (bit out) xhc-hb04.button-macro-2
   (bit out) xhc-hb04.button-macro-3
ROW 5
   (bit out) xhc-hb04.button-step
   (bit out) xhc-hb04.button-mode
   (bit out) xhc-hb04.button-macro-6
   (bit out) xhc-hb04.button-macro-7</pre>
 <h2>Synthesized button pins</h2>
<p>Additional buttons are synthesized for buttons named <b>zero</b>, <b>goto-zero</b>, and <b>half</b>. These synthesized buttons are active when the button is pressed AND the selector-switch is set to the corresponding axis [xyza].</p>

<pre>   (bit out) xhc-hb04.button-zero-[xyza]
   (bit out) xhc-hb04.button-goto-zero-[xyza]
   (bit out) xhc-hb04.button-half-[xyza]</pre>
 <h2>DEBUGGING</h2>
<p>For debugging USB activity, use environmental variable LIBUSB_DEBUG:</p>
<dl> 
<dt>export LIBUSB_DEBUG=[2 | 3 | 4]; xhc-hb04 [options]</dt> 
<dd>2:warning, 3:info, 4:debug  </dd>
</dl> <h2>Sim Configs</h2>
<p>The distribution includes several simulation configurations in the directory:</p>
<pre>   /usr/share/doc/linuxcnc/examples/sample-configs/sim/axis/xhc-hb04/
or for a RIP build:
   rip_base_dir/configs/sim/axis/xhc-hb04/</pre>
<p>These configurations use a distribution-provided script (xhc-hb04.tcl) to configure the pendant and make necessary HAL connections according to a number of INI file settings. The script uses an additional HAL component (xhc_hb04_util) to provide common functionality and includes support for a standard method for the start-pause button.</p>
<p>The settings available include: <br/> 1) specify button-cfg-file for standard layout1 or layout2 <br/> 2) select axes (up to 4 axes from set of x y z a b c u v w) <br/> 3) implement per-axis filtering coefficients <br/> 4) implement per-axis acceleration for mpg jogging <br/> 5) implement per-axis scale settings <br/> 6) select normal or velocity based jog modes <br/> 7) select stepsize sequence <br/> 8) option to initialize pin for inch or mm display icon <br/> 9) option to require pendant on startup</p>
<p>The sim configs illustrate button connections that: <br/> 1) connect pendant stepsize-up button to the step input pin. <br/> 2) connect buttons to halui.* pins <br/> 3) connect buttons to motion.* pins</p>
<p>Another script is included to monitor the pendant and report loss of USB connectivity. See the README and .txt files in the above directory for usage.</p>
<p><b>Note:</b> The sim configs use the AXIS GUI but the scripts are available with any HAL configuration or GUI. The same scripts can be used to adapt the xhc-hb04 to existing configurations provided that the halui, motion, and axis.N pins needed are not otherwise claimed. Instructions are included in README file in the directory named above.</p>
<p>Use halcmd to display the pins and signals used by the xhc-hb04.tcl script:</p>
<pre>  halcmd show pin xhc-hb04       (show all xhc-hb04 pins)
  halcmd show pin pendant_util   (show all pendant_util pins)
  halcmd show sig pendant:       (show all pendant signals)</pre>
 <h2>AUTHOR</h2>
<p>Frederick Rible (frible@teaser.fr)</p>
