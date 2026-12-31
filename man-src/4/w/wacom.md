---
title: "wacom(4)"
name: "wacom"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wacom/"
description: "wacom – Wacom input driver"
---

<p>wacom – Wacom input driver</p> <h2>SYNOPSIS</h2>
<pre><code>Section "InputClass"
  Identifier "idevname"
  MatchIsTablet "on"
  MatchDevicePath "devpath"
  Driver "wacom"
  Option "..." " ..."
  ...
EndSection</code></pre><h2>DESCRIPTION</h2>
<p><b>wacom</b> is an X input driver for Wacom devices.</p>
<p>The <b>wacom</b> driver functions as a pointer input device.</p> <h2>SUPPORTED HARDWARE</h2>
<p>This driver supports virtually all tablet devices that are supported by the Linux kernel.</p>
<p>Please check https://github.com/linuxwacom for latest updates of Wacom X and kernel drivers.</p> <h2>DRIVER-INTERNAL DEVICE HOTPLUGGING</h2>
<p>Configuration via <b>Section &quot;InputDevice&quot;</b> is discouraged as such devices cannot be hotplugged at runtime. Instead users should use <b>Section &quot;InputClass&quot;</b> as in the example above. The <b>InputClass</b> section (see <a href="/docs/linux/man/5-xorg-conf-d/">xorg.conf.d</a>(5)) assigns this driver for the device, the <b>wacom</b> driver creates multiple X devices for each physical device, one X device for each available tool. The list of tools is hardware-dependent. See <b>Option Type</b> as outlined in the <b>CONFIGURATION DETAILS</b> section.</p>
<p>These tool-specific devices are referred to as parent device and dependent device. The parent device is the one presented by the system and the one that causes the X server to load the <b>wacom</b> driver. This parent device then causes the automatic addition of several dependent devices. If the parent device is unplugged or otherwise removed, the dependent devices will be automatically removed as well.</p>
<p>Dependent devices may be assigned tool-specific options through additional <b>InputClass</b> sections. We recommend that a <b>MatchDriver wacom</b> line is used in these sections in addition to the user-specific pattern.</p>
<p>Match directives are applied by the X server before the driver is selected. The type name of the parent device is appended by the driver. It is not possible to use a <b>MatchProduct</b> directive to match against this appended type name.</p> <h2>CONFIGURATION DETAILS</h2>
<p>Please refer to <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) or <a href="/docs/linux/man/5-xorg-conf-d/">xorg.conf.d</a>(5) for general configuration details and for options that can be used with all input drivers. This section only covers configuration details specific to this driver.</p>
<p>Multiple instances of the Wacom devices can cohabit. Each device supports the following entries:</p>
<dl> 
<dt><b>Option <i>&quot;Type&quot;</i> <i>&quot;stylus&quot;|&quot;eraser&quot;|&quot;cursor&quot;|&quot;pad&quot;|&quot;touch&quot;</i></b></dt> 
<dd>sets the type of tool the device represents. This option is mandatory. The core options, such as &quot;SendCoreEvents&quot; or &quot;AlwaysCore&quot;, are unnecessary in Gimp if you don't need to move system cursor outside of Gimp drawing area. &quot;pad&quot; is for Intuos 3 or Cintiq 21UX tablet ExpressKeys/menu strips, and Graphire 4 or Bamboo tablet buttons, wheel, and/or ring. It is required for Intuos3, CintiqV5, Graphire 4, and Bamboo if you want to use keystroke features. &quot;pad&quot; is reported as a second tool in the driver. &quot;touch&quot; is for the tablet with touch support. Right now only a few Tablet PCs have this feature.</dd> 
<dt><b>Option <i>&quot;Device&quot;</i> <i>&quot;path&quot;</i></b></dt> 
<dd>sets the path to the special file which represents serial line where the tablet is plugged. You have to specify it for each subsection with the same value if you want to have multiple devices with the same tablet. This option is mandatory only if using <b>Section &quot;InputDevice&quot; for static configuration.</b></dd> 
<dt><b>Option <i>&quot;Suppress&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>sets the position increment under which not to transmit coordinates. This entry must be specified only in the first Wacom subsection if you have multiple devices for one tablet. If you don't specify this entry, the default value, which is 2, will be used. To disable suppression, the entry should be specified as 0. When suppress is defined, an event will be sent only when at least one of the following conditions is met: <p> <br/> the change between the current X coordinate and the previous one is greater than suppress;</p> <p> <br/> the change between the current Y coordinate and the previous one is greater than suppress;</p> <p> <br/> the change between the current pressure and the previous one is greater than suppress;</p> <p> <br/> the change between the current degree of rotation and the previous one of the transducer is greater than suppress;</p> <p> <br/> the change between the current absolute wheel value and the previous one is equal to or greater than suppress;</p> <p> <br/> the change between the current tilt value and the previous one is equal to or greater than suppress (if tilt is supported);</p> <p> <br/> relative wheel value has changed;</p> <p> <br/> button value has changed;</p> <p> <br/> proximity has changed.</p> </dd> 
<dt><b>Option <i>&quot;Mode&quot;</i> <i>&quot;Relative&quot;|&quot;Absolute&quot;</i></b></dt> 
<dd>sets the mode of the device. The default value for stylus, pad and eraser is Absolute; cursor is Relative; touch defaults to Relative for tablets with touch pads and Absolute for touch screens.</dd> 
<dt><b>Option <i>&quot;TopX&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>X coordinate of the top corner of the active zone. Default to 0.</dd> 
<dt><b>Option <i>&quot;TopY&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>Y coordinate of the top corner of the active zone. Default to 0.</dd> 
<dt><b>Option <i>&quot;BottomX&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>X coordinate of the bottom corner of the active zone. Default to width of the tablet.</dd> 
<dt><b>Option <i>&quot;BottomY&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>Y coordinate of the bottom corner of the active zone. Default to height of the tablet.</dd> 
<dt><b>Option <i>&quot;ButtonsOnly&quot;</i> <i>&quot;on&quot;|&quot;off&quot;</i></b></dt> 
<dd>disables the device's motion events. Default to off.</dd> 
<dt><b>Option <i>&quot;ButtonM&quot;</i> <i>&quot;AC&quot;</i></b></dt> 
<dd>reports an action AC when button M is pressed, where M is one of the device supported button numbers, it can be 1 to 32. Wacom uses a driver-internal button mapping, where any physical button appears to the X server as the button specified by the ButtonM mapping. Hence, if two physical buttons have the same ButtonM mapping, the server will think they are the same physical button. The default action reported to the X server is mouse button M click. Because X uses buttons 4, 5, 6, and 7 as the four scrolling directions, physical buttons 4 and higher are mapped to 8 and higher by default. Only simple button presses can be configured here; for more complex actions, use <a href="/docs/linux/man/1-xsetwacom/">xsetwacom</a>(1). To ignore the button click, i.e., to not report any button click event to the X server, use &quot;0&quot; or &quot;button 0&quot;.</dd> 
<dt><b>Option <i>&quot;TPCButton&quot;</i> <i>&quot;on&quot;|&quot;off&quot;</i></b></dt> 
<dd>enables the stylus buttons as Tablet PC buttons. If enabled, the stylus reports button events only when its tip is pressed. If any button is down, pressing the tip reports a button event for the button. Otherwise if no button is down, the tip reports as usual. Default to &quot;on&quot; for Tablet PCs; &quot;off&quot; for all other models. Only available on the stylus tool.</dd> 
<dt><b>Option <i>&quot;Touch&quot;</i> <i>&quot;on&quot;|&quot;off&quot;</i></b></dt> 
<dd>enables touch events for touch devices, i.e., system cursor moves when user touches the tablet. Default to &quot;on&quot; for devices that support touch; &quot;off&quot; for all other models.</dd> 
<dt><b>Option <i>&quot;Rotate&quot;</i> <i>&quot;CW&quot;|&quot;CCW&quot;|&quot;HALF&quot;|&quot;NONE&quot;</i></b></dt> 
<dd>rotates the tablet orientation counterclockwise (CCW) or clockwise (CW) or 180 degrees (HALF). If you have specific tablet mappings, i.e. TopX/Y or BottomX/Y were set, the mapping will be applied before rotation. Rotation must be applied to the parent device (usually the stylus), rotation settings on in-driver hotplugged devices (see <b>DRIVER-INTERNAL DEVICE HOTPLUGGING</b> ) will be ignored. The default is &quot;NONE&quot;.</dd> 
<dt><b>Option <i>&quot;PressCurve&quot;</i> <i>&quot;x1,y1,x2,y2&quot;</i></b></dt> 
<dd>sets pressure curve by control points x1, y1, x2, and y2. Their values are in range from 0..100. The pressure curve is interpreted as Bezier curve with 4 control points, the first and the last control point being fixed on the coordinates 0/0 and 100/100, respectively. The middle control points are adjustible by this setting and thus define the shape of the curve. The input for linear curve (default) is &quot;0,0,100,100&quot;; slightly depressed curve (firmer) might be &quot;5,0,100,95&quot;; slightly raised curve (softer) might be &quot;0,5,95,100&quot;. The pressure curve is only applicable to devices of type stylus or eraser, other devices do not honor this setting.</dd> 
<dt><b>Option <i>&quot;Pressure2K&quot;</i> <i>&quot;bool&quot;</i></b></dt> 
<dd>reduces the pressure range to the range of 0 to 2048 for backwards compatibility with applications that have this range hardcoded. See section <b>BUGS.</b> This option should not be used unless the user runs one or more applications that rely on a hardcoded pressure range.</dd> 
<dt><b>Option <i>&quot;DebugLevel&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>sets the level of debugging info for tool-specific messages. There are 12 levels, specified by the integers between 1 and 12. All debug messages with a level less than or equal to the &quot;number&quot; will be logged into the Xorg log file. This option is only available if the driver was built with debugging support.</dd> 
<dt><b>Option <i>&quot;CommonDBG&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>sets the level of debugging info for common (i.e. not tool-specific) code paths on the tablet. There are 12 levels, specified by the integers between 1 and 12. All debug messages with a level less than or equal to the &quot;number&quot; will be logged into the Xorg log file. This option is only available if the driver was built with debugging support.</dd> 
<dt><b>Option <i>&quot;GrabDevice&quot;</i> <i>&quot;bool&quot;</i></b></dt> 
<dd>sets whether the underlying event device will be grabbed by the driver to prevent the data from leaking to /dev/input/mice. When enabled, while the X server is running, no other programs will be able to read the event stream. Default: &quot;false&quot;.</dd> 
<dt><b>Option <i>&quot;CursorProx&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>sets the distance at which a relative tool is treated as being out of proximity. Beyond this distance the cursor will stop responding to tool motion. The default value for pucks is 10 (Intuos Pro) or 42 (Intuos/Bamboo). The default value for pens is 30.</dd> 
<dt><b>Option <i>&quot;RawSample&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>Set the sample window size (a sliding average sampling window) for incoming input tool raw data points. Default: 4, range of 1 to 20.</dd> 
<dt><b>Option <i>&quot;Serial&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>sets the serial number associated with the physical device. This allows to have multiple devices of the same type (i.e. multiple pens). This option is only available on wacom V devices (Intuos series and Cintiq 21U). To see which serial number belongs to a device, you need to run the utility program, xsetwacom, which comes with linuxwacom package.</dd> 
<dt><b>Option <i>&quot;ToolSerials&quot;</i> <i>&quot;number[,type[,label]][;...]&quot;</i></b></dt> 
<dd>sets the list of serial numbered devices that need to be hotplugged for a physical device. The 'type' option may be any of &quot;pen&quot;, &quot;airbrush&quot;, &quot;artpen&quot;, or &quot;cursor&quot;. This option is only available on wacom V devices which are capable of reporting a serial number. To see if a connected device is supported, or to identify which serial number belongs to a device, you need to run the utility program, xsetwacom, that comes with this driver. In layman's terms, this option will add additional X devices for this specific tool's tip (and eraser, if applicable). This is useful for programs like gimp (which remembers tools based on the X device) to recall additional drawing tool selections for an airbrush+eraser, art pen, extra pen, etc.</dd> 
<dt><b>Option <i>&quot;Threshold&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>sets the pressure threshold used to generate a button 1 events of stylus. The threshold applies to the normalised pressure range of [0..2048]. The default is 27.</dd> 
<dt><b>Option <i>&quot;Gesture&quot;</i> <i>&quot;bool&quot;</i></b></dt> 
<dd>Enable or disable multi-finger in-driver gesture support on the device. Default: off unless the tablet supports multi-touch. Note that disabling this option may allow the desktop environment to detect multi-finger gestures instead.</dd> 
<dt><b>Option <i>&quot;ZoomDistance&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>If <b>Option <i>&quot;Gesture&quot;</i></b> is enabled, this option specifies the minimum movement distance before a zoom gesture is recognized.</dd> 
<dt><b>Option <i>&quot;ScrollDistance&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>If <b>Option <i>&quot;Gesture&quot;</i></b> is enabled, this option specifies the minimum movement distance before a scroll gesture is recognized.</dd> 
<dt><b>Option <i>&quot;TapTime&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>If <b>Option <i>&quot;Gesture&quot;</i></b> is enabled, this option determines the maximum time of a touch event to be recognized as tap. A press and release event shorter than <b>TapTime</b> generates button press and release events. Presses longer than <b>TapTime</b> do not generate button events, only motion events.</dd> 
<dt><b>Option <i>&quot;PressureRecalibration&quot;</i> <i>&quot;bool&quot;</i></b></dt> 
<dd>Allows to disable pressure recalibration. Default: true. If the initial pressure of a device is != 0 the driver recalibrates the pressure range. This is to account for worn out devices. The downside is that when the user hits the tablet very hard the initial pressure reading may be unequal to zero even for a perfectly good pen. If the consecutive pressure readings are not higher than the initial pressure by a threshold no button event will be generated. This option allows to disable the recalibration.</dd> 
<dt><b>Option <i>&quot;PanScrollThreshold&quot;</i> <i>&quot;number&quot;</i></b></dt> 
<dd>Specifies the distance the pen must move (in tablet units) before a scroll event is generated when using the &quot;pan&quot; action. Smaller values will require less distance and be more sensitive. Larger values will require more distance and be less sensitive. Default: 1300 or 2600 depending on tablet resolution (corresponds to 13 mm of distance).</dd> 
<dt><b>Option <i>&quot;SmoothPanscrollingEnabled&quot;</i> <i>&quot;bool&quot;</i></b></dt> 
<dd>Allows to disable smooth panscrolling. Default: true. If disabled, panscrolling sends legacy button events instead. This option exists for backwards compatibility with applications that have the number of axes on a device limited to 6. See section <b>BUGS</b> for more details. This option should not be used unless the user runs one or more applications that do not support more than six axes.  </dd>
</dl> <h2>TOUCH GESTURES</h2> <h3>Single finger (1FG)</h3>
<p><b>Left click:</b> tap, actual click happens after TapTime period elapses.</p>
<p><b>Left click drag:</b> tap to select, quickly (within TapTime period) touch selection again. Then drag. Available on touchpads, e.g. BambooPT, not touchscreens.</p> <h3>Two finger (2FG)</h3>
<p><b>Right click:</b> one finger down + tap second finger</p>
<p><b>Vertical scroll:</b> two fingers side by side (in any orientation) moving vertically with constant separation initiates a vertical scroll. By driver default a gesture up results in a scroll down event (the document moves up) and a gesture down results in a scroll up event (moving the document down).</p>
<p><b>Horizontal scroll:</b> two fingers side by side held at a constant distance moving horizontally initiates a horizontal scroll. A gesture to the left results in a scroll right event (the document moves left) and a gesture right results in a scroll left event (moving the document right).</p>
<p><b>Zoom in:</b> two separated fingers side by side, bring together i.e. pinch.</p>
<p><b>Zoom out:</b> two fingers side by side, spread. Not all applications support zoom.</p> <h2>BUGS</h2> <h3>Pressure range increase leads to unexpected behavior</h3>
<p>In version 0.34, the driver's pressure range increased from 2048 steps to 65536 steps. The pressure axis range is advertised through the X Input Protocol but some applications have the previous pressure range hardcoded and cannot handle pressure values above 2048. This is an application bug but for backwards-compatibility with such applications, this driver provides the <b>Pressure2K</b> option to reduce the range to 2048 steps. Note that this setting applies to the device. Once applied, all applications will see the reduced pressure range. It is not possible to provide this setting on a per-application basis.</p> <h3>Smooth panscrolling exceeds the axis limits</h3>
<p>In version 1.2.0, the driver's support for smooth panscrolling added two axes to the stylus device, bringing the total axis count to eight. The number of axes is advertised through the X Input Protocol but some applications (notably GIMP 2.xx) cannot handle more than six axes. This is an application bug but for backwards-compatibility with such applications, this driver provides the <b>SmoothPanscrollingEnabled</b> option to disable this feature and thus limit the axis count to six. Note that this setting applies to the device. Once applied, the driver will not send smooth panscroll events at all. It is not possible to provide this setting on a per-application basis.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xorg/">Xorg</a>(1), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5), <a href="/docs/linux/man/5-xorg-conf-d/">xorg.conf.d</a>(5), <a href="/docs/linux/man/7-x/">X</a>(7)</p>
<p>More information is available at https://github.com/linuxwacom/xf86-input-wacom</p> <h2>AUTHORS</h2>
<p>Peter Hutterer &lt;peter.hutterer@who-t.net&gt;, Ping Cheng &lt;pingc@wacom.com&gt;, Frederic Lepied &lt;lepied@xfree86.org&gt;, John E. Joganic &lt;jej@j-arkadia.com&gt;, Magnus Vigerlöf &lt;Magnus.Vigerlof@ipbo.se&gt;</p>
