---
title: "synaptics(4)"
name: "synaptics"
section: "4"
letter: "s"
url: "/docs/linux/man/4-synaptics/"
description: "synaptics – touchpad input driver"
---

<p>synaptics – touchpad input driver</p> <h2>SYNOPSIS</h2>
<pre><code>Section "InputDevice"
  Identifier "devname"
  Driver "synaptics"
  Option "Device"   "devpath"
  Option "Path"     "path"
  ...
EndSection</code></pre><h2>DESCRIPTION</h2>
<p><b>synaptics</b> is an Xorg input driver for touchpads. Even though touchpads can be handled by the normal evdev or mouse drivers, this driver allows more advanced features of the touchpad to become available. Some benefits would be:</p>
<ul> <li>Movement with adjustable, non-linear acceleration and speed.</li> <li>Button events through short touching of the touchpad.</li> <li>Double-Button events through double short touching of the touchpad.</li> <li>Dragging through short touching and holding down the finger on the touchpad (tap-and-drag gesture).</li> <li>Middle and right button events on the upper and lower corner of the touchpad.</li> <li>Vertical scrolling (button four and five events) through moving the finger on the right side of the touchpad.</li> <li>The up/down button sends button four/five events.</li> <li>Horizontal scrolling (button six and seven events) through moving the finger on the lower side of the touchpad.</li> <li>The multi-buttons send button four/five events for vertical scrolling and button six/seven events for horizontal scrolling.</li> <li>Adjustable finger detection.</li> <li>Multifinger taps: two finger for right button and three finger for middle button events. (Needs hardware support. Not all models implement this feature.)</li> <li>Pressure-dependent motion speed.</li>
</ul>
<p>Note that depending on the touchpad firmware, some of these features might be available even without using the synaptics driver. Note also that some functions are not available on all touchpad models, because they need support from the touchpad hardware/firmware. (Multifinger taps for example.)</p>
<p>The name &quot;synaptics&quot; is historical and the driver still provides the synaptics protocol parsing code. Under Linux however, the hardware-specifics are handled by the kernel and this driver will work for any touchpad that has a working kernel driver. If your device is recognized as &quot;PS/2 Mouse&quot; or similar, the kernel driver does not support your device and this driver will only provide limited functionality.</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>Please refer to <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) for general configuration details and for options that can be used with all input drivers. This section only covers configuration details specific to this driver.</p>
<p>The following driver <b>Options</b> are supported:</p>
<dl> 
<dt><b>Option &quot;Device&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>This option specifies the device file in your &quot;/dev&quot; directory which will be used to access the physical device. Normally you should use something like &quot;/dev/input/eventX&quot;, where X is some integer.</dd> 
<dt><b>Option &quot;Protocol&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>Specifies which kernel driver will be used by this driver. This is the list of supported drivers and their default use scenarios. <table> <tr> <td>auto-dev</td> <td>automatic, default (recommend)</td> </tr> <tr> <td>event</td> <td>Linux 2.6 kernel events</td> </tr> <tr> <td>psaux</td> <td>raw device access (Linux 2.4)</td> </tr> <tr> <td>psm</td> <td>FreeBSD psm driver</td> </tr> </table> </dd> 
<dt><b>Option &quot;LeftEdge&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>X coordinate for left edge. Property: &quot;Synaptics Edges&quot;</dd> 
<dt><b>Option &quot;RightEdge&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>X coordinate for right edge. Property: &quot;Synaptics Edges&quot;</dd> 
<dt><b>Option &quot;TopEdge&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Y coordinate for top edge. Property: &quot;Synaptics Edges&quot;</dd> 
<dt><b>Option &quot;BottomEdge&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Y coordinate for bottom edge. Property: &quot;Synaptics Edges&quot;</dd> 
<dt><b>Option &quot;FingerLow&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>When finger pressure drops below this value, the driver counts it as a release. Property: &quot;Synaptics Finger&quot;</dd> 
<dt><b>Option &quot;FingerHigh&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>When finger pressure goes above this value, the driver counts it as a touch. Property: &quot;Synaptics Finger&quot;</dd> 
<dt><b>Option &quot;MaxTapTime&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Maximum time (in milliseconds) for detecting a tap. Property: &quot;Synaptics Tap Durations&quot;</dd> 
<dt><b>Option &quot;MaxTapMove&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Maximum movement of the finger for detecting a tap. Property: &quot;Synaptics Tap Move&quot;</dd> 
<dt><b>Option &quot;MaxDoubleTapTime&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Maximum time (in milliseconds) for detecting a double tap. Property: &quot;Synaptics Tap Durations&quot;</dd> 
<dt><b>Option &quot;ClickTime&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>The duration of the mouse click generated by tapping. Property: &quot;Synaptics Tap Durations&quot;</dd> 
<dt><b>Option &quot;ClickPad&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Whether the device is a click pad. See <b>ClickPad support</b> for more details. Property: &quot;Synaptics ClickPad&quot;</dd> 
<dt><b>Option &quot;VertEdgeScroll&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable vertical scrolling when dragging along the right edge. Property: &quot;Synaptics Edge Scrolling&quot;</dd> 
<dt><b>Option &quot;HorizEdgeScroll&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable horizontal scrolling when dragging along the bottom edge. Property: &quot;Synaptics Edge Scrolling&quot;</dd> 
<dt><b>Option &quot;CornerCoasting&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable edge scrolling to continue while the finger stays in an edge corner. Property: &quot;Synaptics Edge Scrolling&quot;</dd> 
<dt><b>Option &quot;VertTwoFingerScroll&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable vertical scrolling when dragging with two fingers anywhere on the touchpad. Property: &quot;Synaptics Two-Finger Scrolling&quot;</dd> 
<dt><b>Option &quot;HorizTwoFingerScroll&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable horizontal scrolling when dragging with two fingers anywhere on the touchpad. Property: &quot;Synaptics Two-Finger Scrolling&quot;</dd> 
<dt><b>Option &quot;VertScrollDelta&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Move distance of the finger for a scroll event. Property: &quot;Synaptics Scrolling Distance&quot;</dd> 
<dt><b>Option &quot;HorizScrollDelta&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Move distance of the finger for a scroll event. Property: &quot;Synaptics Scrolling Distance&quot;</dd> 
<dt><b>Option &quot;MinSpeed&quot; &quot;</b><i>float</i><b>&quot;</b></dt> 
<dd>Minimum speed factor. Property: &quot;Synaptics Move Speed&quot;</dd> 
<dt><b>Option &quot;MaxSpeed&quot; &quot;</b><i>float</i><b>&quot;</b></dt> 
<dd>Maximum speed factor. Property: &quot;Synaptics Move Speed&quot;</dd> 
<dt><b>Option &quot;AccelFactor&quot; &quot;</b><i>float</i><b>&quot;</b></dt> 
<dd>Acceleration factor for normal pointer movements. Property: &quot;Synaptics Move Speed&quot;</dd> 
<dt><b>Option &quot;PressureMotionMinZ&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Finger pressure at which minimum pressure motion factor is applied. Property: &quot;Synaptics Pressure Motion&quot;</dd> 
<dt><b>Option &quot;PressureMotionMaxZ&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Finger pressure at which maximum pressure motion factor is applied. Property: &quot;Synaptics Pressure Motion&quot;</dd> 
<dt><b>Option &quot;PressureMotionMinFactor&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Lowest setting for pressure motion factor. Property: &quot;Synaptics Pressure Motion Factor&quot;</dd> 
<dt><b>Option &quot;PressureMotionMaxFactor&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Greatest setting for pressure motion factor. Property: &quot;Synaptics Pressure Motion Factor&quot;</dd> 
<dt><b>Option &quot;HorizHysteresis&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>The minimum horizontal HW distance required to generate motion events. Can be specified as a percentage. Increase if noise motion is a problem for you. Zero is disabled. Default: 0.5 percent of the diagonal or (in case of evdev) the appropriate &quot;fuzz&quot; as advertised by the device.</dd> 
<dt><b>Option &quot;VertHysteresis&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>The minimum vertical HW distance required to generate motion events. See <b>HorizHysteresis</b>.</dd> 
<dt><b>Option &quot;UpDownScrolling&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>If on, the up/down buttons generate button 4/5 events. If off, the up button generates a double click and the down button generates a button 2 event. This option is only available for touchpads with physical scroll buttons. Property: &quot;Synaptics Button Scrolling&quot;</dd> 
<dt><b>Option &quot;LeftRightScrolling&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>If on, the left/right buttons generate button 6/7 events. If off, the left/right buttons both generate button 2 events. This option is only available for touchpads with physical scroll buttons. Property: &quot;Synaptics Button Scrolling&quot;</dd> 
<dt><b>Option &quot;UpDownScrollRepeat&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>If on, and the up/down buttons are used for scrolling (<b>UpDownScrolling</b>), these buttons will send auto-repeating 4/5 events, with the delay between repeats determined by <b>ScrollButtonRepeat</b>. This option is only available for touchpads with physical scroll buttons. Property: &quot;Synaptics Button Scrolling Repeat&quot;</dd> 
<dt><b>Option &quot;LeftRightScrollRepeat&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>If on, and the left/right buttons are used for scrolling (<b>LeftRightScrolling</b>), these buttons will send auto-repeating 6/7 events, with the delay between repeats determined by <b>ScrollButtonRepeat</b>. This option is only available for touchpads with physical scroll buttons. Property: &quot;Synaptics Button Scrolling Repeat&quot;</dd> 
<dt><b>Option &quot;ScrollButtonRepeat&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>The number of milliseconds between repeats of button events 4-7 from the up/down/left/right scroll buttons. This option is only available for touchpads with physical scroll buttons. Property: &quot;Synaptics Button Scrolling Time&quot;</dd> 
<dt><b>Option &quot;EmulateMidButtonTime&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Maximum time (in milliseconds) for middle button emulation. Property: &quot;Synaptics Middle Button Timeout&quot;</dd> 
<dt><b>Option &quot;EmulateTwoFingerMinZ&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>For touchpads not capable of detecting multiple fingers but are capable of detecting finger pressure and width, this sets the Z pressure threshold. When both Z pressure and W width thresholds are crossed, a two finger press will be emulated. This defaults to a value that disables emulation on touchpads with real two-finger detection and defaults to a value that enables emulation on remaining touchpads that support pressure and width support. Property: &quot;Synaptics Two-Finger Pressure&quot;</dd> 
<dt><b>Option &quot;EmulateTwoFingerMinW&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>For touchpads not capable of detecting multiple fingers but are capable of detecting finger width and pressure, this sets the W width threshold. When both W width and Z pressure thresholds are crossed, a two finger press will be emulated. This feature works best with (<b>PalmDetect</b>) off. Property: &quot;Synaptics Two-Finger Width&quot;</dd> 
<dt><b>Option &quot;TouchpadOff&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Switch off the touchpad. Valid values are: <table> <tr> <td>0</td> <td>Touchpad is enabled</td> </tr> <tr> <td>1</td> <td>Touchpad is switched off (physical clicks still work)</td> </tr> <tr> <td>2</td> <td>Only tapping and scrolling is switched off</td> </tr> </table> When the touchpad is switched off, button events caused by a physical button press are still interpreted. On a ClickPad, this includes software-emulated middle and right buttons as defined by the SoftButtonAreas setting.</dd> 
<dt>Property: &quot;Synaptics Off&quot;</dt> 
 
<dt><b>Option &quot;LockedDrags&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>If off, a tap-and-drag gesture ends when you release the finger. If on, the gesture is active until you tap a second time, or until LockedDragTimeout expires. Property: &quot;Synaptics Locked Drags&quot;</dd> 
<dt><b>Option &quot;LockedDragTimeout&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>This parameter specifies how long it takes (in milliseconds) for the LockedDrags mode to be automatically turned off after the finger is released from the touchpad. Property: &quot;Synaptics Locked Drags Timeout&quot;</dd> 
<dt><b>Option &quot;RTCornerButton&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Which mouse button is reported on a right top corner tap. Set to 0 to disable. Property: &quot;Synaptics Tap Action&quot;</dd> 
<dt><b>Option &quot;RBCornerButton&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Which mouse button is reported on a right bottom corner tap. Set to 0 to disable. Property: &quot;Synaptics Tap Action&quot;</dd> 
<dt><b>Option &quot;LTCornerButton&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Which mouse button is reported on a left top corner tap. Set to 0 to disable. Property: &quot;Synaptics Tap Action&quot;</dd> 
<dt><b>Option &quot;LBCornerButton&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Which mouse button is reported on a left bottom corner tap. Set to 0 to disable. Property: &quot;Synaptics Tap Action&quot;</dd> 
<dt><b>Option &quot;TapButton1&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Which mouse button is reported on a non-corner one-finger tap. Set to 0 to disable. Property: &quot;Synaptics Tap Action&quot;</dd> 
<dt><b>Option &quot;TapButton2&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Which mouse button is reported on a non-corner two-finger tap. Set to 0 to disable. Property: &quot;Synaptics Tap Action&quot;</dd> 
<dt><b>Option &quot;TapButton3&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Which mouse button is reported on a non-corner three-finger tap. Set to 0 to disable. Property: &quot;Synaptics Tap Action&quot;</dd> 
<dt><b>Option &quot;ClickFinger1&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Which mouse button is reported when left-clicking with one finger. Set to 0 to disable. Property: &quot;Synaptics Click Action&quot;</dd> 
<dt><b>Option &quot;ClickFinger2&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Which mouse button is reported when left-clicking with two fingers. Set to 0 to disable. Property: &quot;Synaptics Click Action&quot;</dd> 
<dt><b>Option &quot;ClickFinger3&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Which mouse button is reported when left-clicking with three fingers. Set to 0 to disable. Property: &quot;Synaptics Click Action&quot;</dd> 
<dt><b>Option &quot;CircularScrolling&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>If on, circular scrolling is used. Property: &quot;Synaptics Circular Scrolling&quot;</dd> 
<dt><b>Option &quot;CircScrollDelta&quot; &quot;</b><i>float</i><b>&quot;</b></dt> 
<dd>Move angle (radians) of finger to generate a scroll event. Property: &quot;Synaptics Circular Scrolling Distance&quot;</dd> 
<dt><b>Option &quot;CircScrollTrigger&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Trigger region on the touchpad to start circular scrolling <table> <tr> <td>0</td> <td>All Edges</td> </tr> <tr> <td>1</td> <td>Top Edge</td> </tr> <tr> <td>2</td> <td>Top Right Corner</td> </tr> <tr> <td>3</td> <td>Right Edge</td> </tr> <tr> <td>4</td> <td>Bottom Right Corner</td> </tr> <tr> <td>5</td> <td>Bottom Edge</td> </tr> <tr> <td>6</td> <td>Bottom Left Corner</td> </tr> <tr> <td>7</td> <td>Left Edge</td> </tr> <tr> <td>8</td> <td>Top Left Corner</td> </tr> </table> Property: &quot;Synaptics Circular Scrolling Trigger&quot;</dd> 
<dt><b>Option &quot;CircularPad&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Instead of being a rectangle, the edge is the ellipse enclosed by the Left/Right/Top/BottomEdge parameters. For circular touchpads. Property: &quot;Synaptics Circular Pad&quot;</dd> 
<dt><b>Option &quot;PalmDetect&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>If palm detection should be enabled. Note that this also requires hardware/firmware support from the touchpad. Property: &quot;Synaptics Palm Detection&quot;</dd> 
<dt><b>Option &quot;PalmMinWidth&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Minimum finger width at which touch is considered a palm. Property: &quot;Synaptics Palm Dimensions&quot;</dd> 
<dt><b>Option &quot;PalmMinZ&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Minimum finger pressure at which touch is considered a palm. Property: &quot;Synaptics Palm Dimensions&quot;</dd> 
<dt><b>Option &quot;CoastingSpeed&quot; &quot;</b><i>float</i><b>&quot;</b></dt> 
<dd>Your finger needs to produce this many scrolls per second in order to start coasting. The default is 20 which should prevent you from starting coasting unintentionally. 0 disables coasting. Property: &quot;Synaptics Coasting Speed&quot;</dd> 
<dt><b>Option &quot;CoastingFriction&quot; &quot;</b><i>float</i><b>&quot;</b></dt> 
<dd>Number of scrolls/second² to decrease the coasting speed. Default is 50. Property: &quot;Synaptics Coasting Speed&quot;</dd> 
<dt><b>Option &quot;SingleTapTimeout&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Timeout after a tap to recognize it as a single tap. Property: &quot;Synaptics Tap Durations&quot;</dd> 
<dt><b>Option &quot;GrabEventDevice&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>If GrabEventDevice is true, the driver will grab the event device for exclusive use when using the linux 2.6 event protocol. When using other protocols, this option has no effect. Grabbing the event device means that no other user space or kernel space program sees the touchpad events. This is desirable if the X config file includes /dev/input/mice as an input device, but is undesirable if you want to monitor the device from user space. When changing this parameter with the synclient program, the change will not take effect until the synaptics driver is disabled and re-enabled. This can be achieved by switching to a text console and then switching back to X.</dd> 
<dt><b>Option &quot;TapAndDragGesture&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Switch on/off the tap-and-drag gesture. This gesture is an alternative way of dragging. It is performed by tapping (touching and releasing the finger), then touching again and moving the finger on the touchpad. The gesture is enabled by default and can be disabled by setting the TapAndDragGesture option to false. Property: &quot;Synaptics Gestures&quot;</dd> 
<dt><b>Option ®esolutionDetect&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Allow or prevent the synaptics driver from reporting the size of the touchpad to the X server. The X server normally uses this information to scale movements so that touchpad movement corresponds visually to mouse cursor movements on the screen. However, in some rare cases where the touchpad height/width ratio is significantly different from the laptop, it can cause the mouse cursor to skip pixels in the X or Y axis. This option allows disabling this scaling behavior, which can provide smoother mouse movement in such cases. Property: &quot;Synaptics Resolution Detect&quot;</dd> 
<dt><b>Option &quot;VertResolution&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Resolution of X coordinates in units/millimeter. The value is used together with HorizResolution to compensate unequal vertical and horizontal sensitivity. Setting VertResolution and HorizResolution equal values means no compensation. Default value is read from the touchpad or set to 1 if value could not be read. Property: &quot;Synaptics Pad Resolution&quot;</dd> 
<dt><b>Option &quot;HorizResolution&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Resolution of Y coordinates in units/millimeter. The value is used together with VertResolution to compensate unequal vertical and horizontal sensitivity. Setting VertResolution and HorizResolution equal values means no compensation. Default value is read from the touchpad or set to 1 if value could not be read. Property: &quot;Synaptics Pad Resolution&quot;</dd> 
<dt><b>Option &quot;AreaLeftEdge&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Ignore movements, scrolling and tapping which start left of this edge. The option is disabled by default and can be enabled by setting the AreaLeftEdge option to any integer value other than zero. If supported by the server (version 1.9 and later), the edge may be specified in percent of the total width of the touchpad. Property: &quot;Synaptics Area&quot;</dd> 
<dt><b>Option &quot;AreaRightEdge&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Ignore movements, scrolling and tapping which start right of this edge. The option is disabled by default and can be enabled by setting the AreaRightEdge option to any integer value other than zero. If supported by the server (version 1.9 and later), the edge may be specified in percent of the total width of the touchpad. Property: &quot;Synaptics Area&quot;</dd> 
<dt><b>Option &quot;AreaTopEdge&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Ignore movements, scrolling and tapping which start above this edge. The option is disabled by default and can be enabled by setting the AreaTopEdge option to any integer value other than zero. If supported by the server (version 1.9 and later), the edge may be specified in percent of the total height of the touchpad. Property: &quot;Synaptics Area&quot;</dd> 
<dt><b>Option &quot;AreaBottomEdge&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Ignore movements, scrolling and tapping which start below this edge. The option is disabled by default and can be enabled by setting the AreaBottomEdge option to any integer value other than zero. If supported by the server (version 1.9 and later), the edge may be specified in percent of the total height of the touchpad. Property: &quot;Synaptics Area&quot;</dd> 
<dt><b>Option &quot;SoftButtonAreas&quot; &quot;</b><i>RBL RBR RBT RBB MBL MBR MBT MBB</i><b>&quot;</b></dt> 
<dd>This option is only available on ClickPad devices. Enable soft button click area support on ClickPad devices. The first four parameters are the left, right, top, bottom edge of the right button, respectively, the second four parameters are the left, right, top, bottom edge of the middle button, respectively. Any of the values may be given as percentage of the touchpad width or height, whichever applies. If any edge is set to 0 (not 0%), the button is assumed to extend to infinity in the given direction. Setting all values to 0 (not 0%) disables soft button areas. Button areas may not overlap, however it is permitted for two buttons to share an edge value. Property: &quot;Synaptics Soft Button Areas&quot;</dd> 
<dt><b>Option &quot;HasSecondarySoftButtons&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>This option is only available on ClickPad devices. Enable the secondary software button area support. The exact area must be set in option &quot;SecondarySoftButtonAreas&quot;. See <b>ClickPad support</b> for more details.</dd> 
<dt><b>Option &quot;SecondarySoftButtonAreas&quot; &quot;</b><i>RBL RBR RBT RBB MBL MBR MBT MBB</i><b>&quot;</b></dt> 
<dd>This option is only available on ClickPad devices and only if <b>Option &quot;HasSecondarySoftButtons&quot;</b> is enabled. Define the secondary soft button click areas on ClickPad devices (usually on top of the device). For the allowed values for this option, see <b>Option &quot;SoftButtonAreas&quot;.</b> Primary and secondary soft button areas must not overlap each other. If they do, the behavior of the driver is undefined. Property: &quot;Synaptics Secondary Soft Button Areas&quot;. This property is only initialized if <b>Option &quot;HasSecondarySoftButtons&quot;</b> is enabled and this option is set in the <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5).  </dd>
</dl> <h2>CONFIGURATION DETAILS</h2> <h3>Area handling</h3>
<p>The LeftEdge, RightEdge, TopEdge and BottomEdge parameters are used to define the edge and corner areas of the touchpad. The parameters split the touchpad area in 9 pieces, like this:</p>

<table> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">LeftEdge</td> <td colspan="2">RightEdge</td> </tr> <tr> <td></td> <td></td> <td></td> <td>Physical top edge</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;">1</td> <td style="text-align: center; border-right-style: solid;">2</td> <td style="text-align: center; border-right-style: solid;">3</td> </tr> <tr> <td></td> <td></td> <td></td> <td>TopEdge</td> </tr> <tr style="border-left-style: solid;"> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;">4</td> <td style="text-align: center; border-right-style: solid;">5</td> <td style="text-align: center; border-right-style: solid;">6</td> </tr> <tr style="border-left-style: solid;"> </tr> <tr> <td></td> <td></td> <td></td> <td>BottomEdge</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;">7</td> <td style="text-align: center; border-right-style: solid;">8</td> <td style="text-align: center; border-right-style: solid;">9</td> </tr> <tr> <td></td> <td></td> <td></td> <td>Physical bottom edge</td> </tr> <tr style="border-left-style: solid;"> <td colspan="2">Physical left edge</td> <td style="border-right-style: solid;"></td> <td>Physical right edge</td> </tr>
</table>
<p>Coordinates to the left of LeftEdge are part of the left edge (areas 1, 4 and 7), coordinates to the left of LeftEdge and above TopEdge (area 1) are part of the upper left corner, etc.</p>
<p>A good way to find appropriate edge parameters is to use <a href="/docs/linux/man/1-evtest/">evtest</a>(1) on the device to see the x/y coordinates corresponding to different positions on the touchpad.</p>
<p>The perceived physical edges may be adjusted with the AreaLeftEdge, AreaRightEdge, AreaTopEdge, and AreaBottomEdge options. If these values are set to something other than the physical edges, input that starts in the space between the area edge and the respective physical edge is ignored. Note that this reduces the available space on the touchpad to start motions in.</p> <h3>Tapping</h3>
<p>A tap event happens when the finger is touched and released in a time interval shorter than MaxTapTime, and the touch and release coordinates are less than MaxTapMove units apart. A &quot;touch&quot; event happens when the Z value goes above FingerHigh, and an &quot;untouch&quot; event happens when the Z value goes below FingerLow.</p>
<p>The MaxDoubleTapTime parameter has the same function as the MaxTapTime parameter, but for the second, third, etc tap in a tap sequence. If you can't perform double clicks fast enough (for example, xmms depends on fast double clicks), try reducing this parameter. If you can't get word selection to work in xterm (ie button down, button up, button down, move mouse), try increasing this parameter.</p>
<p>The ClickTime parameter controls the delay between the button down and button up X events generated in response to a tap event. A too long value can cause undesirable autorepeat in scroll bars and a too small value means that visual feedback from the gui application you are interacting with is harder to see.</p> <h3>Acceleration</h3>
<p>The MinSpeed, MaxSpeed and AccelFactor parameters control the pointer motion speed. The speed value defines the scaling between touchpad coordinates and screen coordinates. When moving the finger very slowly, the MinSpeed value is used, when moving very fast the MaxSpeed value is used. When moving the finger at moderate speed, you get a pointer motion speed somewhere between MinSpeed and MaxSpeed. If you don't want any acceleration, set MinSpeed and MaxSpeed to the same value.</p>
<p>The MinSpeed, MaxSpeed and AccelFactor parameters don't have any effect on scrolling speed. Scrolling speed is determined solely from the VertScrollDelta and HorizScrollDelta parameters. To invert the direction of vertical or horizontal scrolling, set VertScrollDelta or HorizScrollDelta to a negative value.</p>
<p>Acceleration is mostly handled outside the driver, thus the driver will translate MinSpeed into constant deceleration and adapt MaxSpeed at startup time. This ensures you can user the other acceleration profiles, albeit without pressure motion. However the numbers at runtime will likely be different from any options you may have set.</p>
 <h3>Pressure motion</h3>
<p>When pressure motion is activated, the cursor motion speed depends on the pressure exerted on the touchpad (the more pressure exerted on the touchpad, the faster the pointer). More precisely the speed is first calculated according to MinSpeed, MaxSpeed and AccelFactor, and then is multiplied by a sensitivity factor.</p>
<p>The sensitivity factor can be adjusted using the PressureMotion parameters. If the pressure is below PressureMotionMinZ, PressureMotionMinFactor is used, and if the pressure is greater than PressureMotionMaxZ, PressureMotionMaxFactor is used. For a pressure value between PressureMotionMinZ and PressureMotionMaxZ, the factor is increased linearly.</p> <h3>Middle button emulation</h3>
<p>Since most synaptics touchpad models don't have a button that corresponds to the middle button on a mouse, the driver can emulate middle mouse button events. If you press both the left and right mouse buttons at almost the same time (no more than EmulateMidButtonTime milliseconds apart) the driver generates a middle mouse button event.</p> <h3>Circular scrolling</h3>
<p>Circular scrolling acts like a scrolling wheel on the touchpad. Scrolling is engaged when a drag starts in the given CircScrollTrigger region, which can be all edges, a particular side, or a particular corner. Once scrolling is engaged, moving your finger in clockwise circles around the center of the touchpad will generate scroll down events and counter clockwise motion will generate scroll up events. Lifting your finger will disengage circular scrolling. Use tight circles near the center of the pad for fast scrolling and large circles for better control. When used together with vertical scrolling, hitting the upper or lower right corner will seamlessly switch over from vertical to circular scrolling.</p>
 <h3>Coasting</h3>
<p>Coasting is enabled by setting the CoastingSpeed parameter to a non-zero value. Coasting comes in two flavors: conventional (finger off) coasting, and corner (finger on) coasting.</p>
<p>Conventional coasting is enabled when coasting is enabled, and CornerCoasting is set to false. When conventional coasting is enabled, horizontal/vertical scrolling can continue after the finger is released from the lower/right edge of the touchpad. The driver computes the scrolling speed corresponding to the finger speed immediately before the finger leaves the touchpad. If this scrolling speed is larger than the CoastingSpeed parameter (measured in scroll events per second), the scrolling will continue with the same speed in the same direction until the finger touches the touchpad again.</p>
<p>Corner coasting is enabled when coasting is enabled, and CornerCoasting is set to true. When corner coasting is enabled, edge scrolling can continue as long as the finger stays in a corner. Coasting begins when the finger enters the corner, and continues until the finger leaves the corner. CornerCoasting takes precedence over the seamless switch from edge scrolling to circular scrolling. That is, if CornerCoasting is active, scrolling will stop, and circular scrolling will not start, when the finger leaves the corner.</p>
 <h3>Noise cancellation</h3>
<p>The synaptics has a built-in noise cancellation based on hysteresis. This means that incoming coordinates actually shift a box of predefined dimensions such that it covers the incoming coordinate, and only the boxes own center is used as input. Obviously, the smaller the box the better, but the likelihood of noise motion coming through also increases.</p>
 <h3>ClickPad support</h3>
<p>A click pad device has button(s) integrated into the touchpad surface. The user must press downward on the touchpad in order to generated a button press. ClickPad support is enabled if the option <b>ClickPad</b> is set or the property is set at runtime. On some platforms, this option will be set automatically if the kernel detects a matching device. On Linux, the device must have the INPUT_PROP_BUTTONPAD property set.</p>
<p>ClickPads do not support middle mouse button emulation. If enabling ClickPad support at runime, the user must also set the middle mouse button timeout to 0. If auto-detected, middle mouse button emulation is disabled by the driver.</p>
<p>ClickPads provide software emulated buttons through <b>Option &quot;SoftButtonAreas&quot;.</b> These buttons enable areas on the touchpad to perform as right or middle mouse button. When the user performs a click within a defined soft button area, a right or middle click is performed.</p>
<p>Some laptops, most notably the Lenovo T440, T540 and x240 series, provide a pointing stick without physical buttons. On those laptops, the top of the touchpad acts as software-emulated button area. This area can be enabled with <b>Option &quot;HasSecondarySoftButtons&quot;</b> and configured with <b>Option &quot;SecondarySoftButtonAreas&quot;.</b> On some platforms, this option will be set automatically if the kernel detects a matching device. On Linux, the device must have the INPUT_PROP_TOPBUTTONPAD property set.</p>
 <h2>DEVICE PROPERTIES</h2>
<p>Synaptics 1.0 and higher support input device properties if the driver is running on X server 1.6 or higher. The synclient tool shipped with synaptics version 1.1 uses input device properties by default. Properties supported:</p>
<dl> 
<dt><b>Synaptics Edges</b></dt> 
<dd>32 bit, 4 values, left, right, top, bottom.  </dd> 
<dt><b>Synaptics Finger</b></dt> 
<dd>32 bit, 3 values, low, high, press.  </dd> 
<dt><b>Synaptics Tap Time</b></dt> 
<dd>32 bit.  </dd> 
<dt><b>Synaptics Tap Move</b></dt> 
<dd>32 bit.  </dd> 
<dt><b>Synaptics Tap Durations</b></dt> 
<dd>32 bit, 3 values, single touch timeout, max tapping time for double taps, duration of a single click.  </dd> 
<dt><b>Synaptics ClickPad</b></dt> 
<dd>8 bit (Bool).  </dd> 
<dt><b>Synaptics Middle Button Timeout</b></dt> 
<dd>32 bit.  </dd> 
<dt><b>Synaptics Two-Finger Pressure</b></dt> 
<dd>32 bit.  </dd> 
<dt><b>Synaptics Two-Finger Width</b></dt> 
<dd>32 bit.  </dd> 
<dt><b>Synaptics Scrolling Distance</b></dt> 
<dd>32 bit, 2 values, vert, horiz.  </dd> 
<dt><b>Synaptics Edge Scrolling</b></dt> 
<dd>8 bit (BOOL), 3 values, vertical, horizontal, corner.  </dd> 
<dt><b>Synaptics Two-Finger Scrolling</b></dt> 
<dd>8 bit (BOOL), 2 values, vertical, horizontal.  </dd> 
<dt><b>Synaptics Move Speed</b></dt> 
<dd>FLOAT, 4 values, min, max, accel, &lt;deprecated&gt;  </dd> 
<dt><b>Synaptics Button Scrolling</b></dt> 
<dd>8 bit (BOOL), 2 values, updown, leftright.  </dd> 
<dt><b>Synaptics Button Scrolling Repeat</b></dt> 
<dd>8 bit (BOOL), 2 values, updown, leftright.  </dd> 
<dt><b>Synaptics Button Scrolling Time</b></dt> 
<dd>32 bit.  </dd> 
<dt><b>Synaptics Off</b></dt> 
<dd>8 bit, valid values (0, 1, 2).  </dd> 
<dt><b>Synaptics Locked Drags</b></dt> 
<dd>8 bit (BOOL).  </dd> 
<dt><b>Synaptics Locked Drags Timeout</b></dt> 
<dd>32 bit.  </dd> 
<dt><b>Synaptics Tap Action</b></dt> 
<dd>8 bit, up to MAX_TAP values (see synaptics.h), 0 disables an element. order: RT, RB, LT, LB, F1, F2, F3.  </dd> 
<dt><b>Synaptics Click Action</b></dt> 
<dd>8 bit, up to MAX_CLICK values (see synaptics.h), 0 disables an element. order: Finger 1, 2, 3.  </dd> 
<dt><b>Synaptics Circular Scrolling</b></dt> 
<dd>8 bit (BOOL).  </dd> 
<dt><b>Synaptics Circular Scrolling Distance</b></dt> 
<dd>FLOAT.  </dd> 
<dt><b>Synaptics Circular Scrolling Trigger</b></dt> 
<dd>8 bit, valid values 0..8 (inclusive) order: any edge, top, top + right, right, right + bottom, bottom, bottom + left, left, left + top.  </dd> 
<dt><b>Synaptics Circular Pad</b></dt> 
<dd>8 bit (BOOL).  </dd> 
<dt><b>Synaptics Palm Detection</b></dt> 
<dd>8 bit (BOOL).  </dd> 
<dt><b>Synaptics Palm Dimensions</b></dt> 
<dd>32 bit, 2 values, width, z.  </dd> 
<dt><b>Synaptics Coasting Speed</b></dt> 
<dd>FLOAT, 2 values, speed, friction.  </dd> 
<dt><b>Synaptics Pressure Motion</b></dt> 
<dd>32 bit, 2 values, min, max.  </dd> 
<dt><b>Synaptics Pressure Motion Factor</b></dt> 
<dd>FLOAT, 2 values, min, max.  </dd> 
<dt><b>Synaptics Resolution Detect</b></dt> 
<dd>8 bit (BOOL).  </dd> 
<dt><b>Synaptics Grab Event Device</b></dt> 
<dd>8 bit (BOOL).  </dd> 
<dt><b>Synaptics Gestures</b></dt> 
<dd>8 bit (BOOL), 1 value, tap-and-drag.  </dd> 
<dt><b>Synaptics Area</b></dt> 
<dd>The AreaLeftEdge, AreaRightEdge, AreaTopEdge and AreaBottomEdge parameters are used to define the edges of the active area of the touchpad. All movements, scrolling and tapping which take place outside of this area will be ignored. This property is disabled by default. <p>32 bit, 4 values, left, right, top, bottom. 0 disables an element.</p>  </dd> 
<dt><b>Synaptics Soft Button Areas</b></dt> 
<dd>This property is only available on ClickPad devices. The Right and middle soft button areas are used to support right and middle click actions on a ClickPad device. Providing 0 for all values of a given button disables the button area. <p>32 bit, 8 values, RBL, RBR, RBT, RBB, MBL, MBR, MBT, MBB.</p>  </dd> 
<dt><b>Synaptics Capabilities</b></dt> 
<dd>This read-only property expresses the physical capability of the touchpad, most notably whether the touchpad hardware supports multi-finger tapping and scrolling. <p>8 bit (BOOL), 7 values (read-only), has left button, has middle button, has right button, two-finger detection, three-finger detection, pressure detection, and finger/palm width detection.</p>  </dd> 
<dt><b>Synaptics Pad Resolution</b></dt> 
<dd>32 bit unsigned, 2 values (read-only), vertical, horizontal in units/millimeter.  </dd>
</dl> <h2>NOTES</h2>
<p>Configuration through <i>InputClass</i> sections is recommended in X servers 1.8 and later. See <a href="/docs/linux/man/5-xorg-conf-d/">xorg.conf.d</a>(5) for more details. An example xorg.conf.d snippet is provided in <i>${sourcecode}/conf/70-synaptics.conf</i></p>
<p>Configuration through hal fdi files is recommended in X servers 1.5, 1.6 and 1.7. An example hal policy file is provided in <i>${sourcecode}/conf/11-x11-synaptics.fdi</i></p>
<p>If either of <b>Protocol &quot;</b><i>auto-dev</i><b>&quot;</b> (default) or <b>Protocol &quot;</b><i>event</i><b>&quot;</b> is used, the driver initializes defaults based on the capabilities reported by the kernel driver. Acceleration, edges and resolution are based on the dimensions reported by the kernel. If the kernel reports multi-finger detection, two-finger vertical scrolling is enabled, horizontal two-finger scrolling is disabled and edge scrolling is disabled. If no multi-finger capabilities are reported, edge scrolling is enabled for both horizontal and vertical scrolling. Tapping is disabled by default for touchpads with one or more physical buttons. To enable it you need to map tap actions to buttons. See the &quot;TapButton1&quot;, &quot;TapButton2&quot; and &quot;TapButton3&quot; options.</p>
<p>Button mapping for physical buttons is handled in the server. If the device is switched to left-handed (an in-server mapping of physical buttons 1, 2, 3 to the logical buttons 3, 2, 1, respectively), both physical and TapButtons are affected. To counteract this, the TapButtons need to be set up in reverse order (TapButton1=3, TapButton2=1).</p>
 <h2>REMOVED OPTIONS</h2>
<p>The following options are no longer part of the driver configuration:</p>
<dl> 
<dt><b>Option &quot;Repeater&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;HistorySize&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;SpecialScrollAreaRight&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;GuestMouseOff&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;SHMConfig&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;FingerPress&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;TrackstickSpeed&quot; &quot;</b><i>float</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;EdgeMotionMinZ&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;EdgeMotionMaxZ&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;EdgeMotionMinSpeed&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;EdgeMotionMaxSpeed&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
 
<dt><b>Option &quot;EdgeMotionUseAlways&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 

</dl> <h2>AUTHORS</h2>
<p>Peter Osterlund &lt;petero2@telia.com&gt; and many others.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xorg/">Xorg</a>(1), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5), <a href="/docs/linux/man/1-xserver/">Xserver</a>(1), <a href="/docs/linux/man/7-x/">X</a>(7), <a href="/docs/linux/man/1-synclient/">synclient</a>(1), <a href="/docs/linux/man/1-syndaemon/">syndaemon</a>(1)</p>
