---
title: "xchangekeyboardcontrol(3)"
name: "xchangekeyboardcontrol"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xchangekeyboardcontrol/"
description: "XChangeKeyboardControl, XGetKeyboardControl, XAutoRepeatOn, XAutoRepeatOff, XBell, XQueryKeymap, XKeyboardControl – manipulate keyboard settings and keyboard control structure"
---

<p>XChangeKeyboardControl, XGetKeyboardControl, XAutoRepeatOn, XAutoRepeatOff, XBell, XQueryKeymap, XKeyboardControl – manipulate keyboard settings and keyboard control structure</p> <h2>SYNTAX</h2>
<p>int XChangeKeyboardControl(Display *<i>display</i>, unsigned long <i>value_mask</i>, XKeyboardControl *<i>values</i>);</p>
<p>int XGetKeyboardControl(Display *<i>display</i>, XKeyboardState *<i>values_return</i>);</p>
<p>int XAutoRepeatOn(Display *<i>display</i>);</p>
<p>int XAutoRepeatOff(Display *<i>display</i>);</p>
<p>int XBell(Display *<i>display</i>, int <i>percent</i>);</p>
<p>int XQueryKeymap(Display *<i>display</i>, char <i>keys_return</i>[32]);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>keys_return</i></dt> 
<dd>Returns an array of bytes that identifies which keys are pressed down. Each bit represents one key of the keyboard.</dd> 
<dt><i>percent</i></dt> 
<dd>Specifies the volume for the bell, which can range from -100 to 100 inclusive.</dd> 
<dt><i>value_mask</i></dt> 
<dd>Specifies which controls to change. This mask is the bitwise inclusive OR of the valid control mask bits.</dd> 
<dt><i>values</i></dt> 
<dd>Specifies one value for each bit set to 1 in the mask.</dd> 
<dt><i>values_return</i></dt> 
<dd>Returns the current keyboard controls in the specified <b>XKeyboardState</b> structure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XChangeKeyboardControl</b> function controls the keyboard characteristics defined by the <b>XKeyboardControl</b> structure. The value_mask argument specifies which values are to be changed.</p>
<p><b>XChangeKeyboardControl</b> can generate <b>BadMatch</b> and <b>BadValue</b> errors.</p>
<p>The <b>XGetKeyboardControl</b> function returns the current control values for the keyboard to the <b>XKeyboardState</b> structure.</p>
<p>The <b>XAutoRepeatOn</b> function turns on auto-repeat for the keyboard on the specified display.</p>
<p>The <b>XAutoRepeatOff</b> function turns off auto-repeat for the keyboard on the specified display.</p>
<p>The <b>XBell</b> function rings the bell on the keyboard on the specified display, if possible. The specified volume is relative to the base volume for the keyboard. If the value for the percent argument is not in the range -100 to 100 inclusive, a <b>BadValue</b> error results. The volume at which the bell rings when the percent argument is nonnegative is:</p>
<dl> 
 
<dd>base - [(base * percent) / 100] + percent</dd>
</dl>
<p>The volume at which the bell rings when the percent argument is negative is:</p>
<dl> 
 
<dd>base + [(base * percent) / 100]</dd>
</dl>
<p>To change the base volume of the bell, use <b>XChangeKeyboardControl</b>.</p>
<p><b>XBell</b> can generate a <b>BadValue</b> error.</p>
<p>The <b>XQueryKeymap</b> function returns a bit vector for the logical state of the keyboard, where each bit set to 1 indicates that the corresponding key is currently pressed down. The vector is represented as 32 bytes. Byte N (from 0) contains the bits for keys 8N to 8N + 7 with the least significant bit in the byte representing key 8N.</p>
<p>Note that the logical state of a device (as seen by client applications) may lag the physical state if device event processing is frozen.</p> <h2>STRUCTURES</h2>
<p>The <b>XKeyboardControl</b> structure contains:</p>
<p>/* Mask bits for ChangeKeyboardControl */</p>
<table> <tr> <td>#define</td> <td>KBKeyClickPercent</td> <td>(1L&lt;&lt;0)</td> </tr> <tr> <td>#define</td> <td>KBBellPercent</td> <td>(1L&lt;&lt;1)</td> </tr> <tr> <td>#define</td> <td>KBBellPitch</td> <td>(1L&lt;&lt;2)</td> </tr> <tr> <td>#define</td> <td>KBBellDuration</td> <td>(1L&lt;&lt;3)</td> </tr> <tr> <td>#define</td> <td>KBLed</td> <td>(1L&lt;&lt;4)</td> </tr> <tr> <td>#define</td> <td>KBLedMode</td> <td>(1L&lt;&lt;5)</td> </tr> <tr> <td>#define</td> <td>KBKey</td> <td>(1L&lt;&lt;6)</td> </tr> <tr> <td>#define</td> <td>KBAutoRepeatMode</td> <td>(1L&lt;&lt;7)</td> </tr>
</table>
<pre>/* Values */
typedef struct {
        int key_click_percent;
        int bell_percent;
        int bell_pitch;
        int bell_duration;
        int led;
        int led_mode;   /* LedModeOn, LedModeOff */
        int key;
        int auto_repeat_mode;   /* AutoRepeatModeOff, AutoRepeatModeOn,
                                AutoRepeatModeDefault */
} XKeyboardControl;
</pre>
<p>The key_click_percent member sets the volume for key clicks between 0 (off) and 100 (loud) inclusive, if possible. A setting of -1 restores the default. Other negative values generate a <b>BadValue</b> error.</p>
<p>The bell_percent sets the base volume for the bell between 0 (off) and 100 (loud) inclusive, if possible. A setting of -1 restores the default. Other negative values generate a <b>BadValue</b> error. The bell_pitch member sets the pitch (specified in Hz) of the bell, if possible. A setting of -1 restores the default. Other negative values generate a <b>BadValue</b> error. The bell_duration member sets the duration of the bell specified in milliseconds, if possible. A setting of -1 restores the default. Other negative values generate a <b>BadValue</b> error.</p>
<p>If both the led_mode and led members are specified, the state of that LED is changed, if possible. The led_mode member can be set to <b>LedModeOn</b> or <b>LedModeOff</b>. If only led_mode is specified, the state of all LEDs are changed, if possible. At most 32 LEDs numbered from one are supported. No standard interpretation of LEDs is defined. If led is specified without led_mode, a <b>BadMatch</b> error results.</p>
<p>If both the auto_repeat_mode and key members are specified, the auto_repeat_mode of that key is changed (according to <b>AutoRepeatModeOn</b>, <b>AutoRepeatModeOff</b>, or <b>AutoRepeatModeDefault</b>), if possible. If only auto_repeat_mode is specified, the global auto_repeat_mode for the entire keyboard is changed, if possible, and does not affect the per-key settings. If a key is specified without an auto_repeat_mode, a <b>BadMatch</b> error results. Each key has an individual mode of whether or not it should auto-repeat and a default setting for the mode. In addition, there is a global mode of whether auto-repeat should be enabled or not and a default setting for that mode. When global mode is <b>AutoRepeatModeOn</b>, keys should obey their individual auto-repeat modes. When global mode is <b>AutoRepeatModeOff</b>, no keys should auto-repeat. An auto-repeating key generates alternating <b>KeyPress</b> and <b>KeyRelease</b> events. When a key is used as a modifier, it is desirable for the key not to auto-repeat, regardless of its auto-repeat setting.</p>
<p>The <b>XKeyboardState</b> structure contains:</p>

<pre>typedef struct {
        int key_click_percent;
        int bell_percent;
        unsigned int bell_pitch, bell_duration;
        unsigned long led_mask;
        int global_auto_repeat;
        char auto_repeats[32];
} XKeyboardState;
</pre>
<p>For the LEDs, the least significant bit of led_mask corresponds to LED one, and each bit set to 1 in led_mask indicates an LED that is lit. The global_auto_repeat member can be set to <b>AutoRepeatModeOn</b> or <b>AutoRepeatModeOff</b>. The auto_repeats member is a bit vector. Each bit set to 1 indicates that auto-repeat is enabled for the corresponding key. The vector is represented as 32 bytes. Byte N (from 0) contains the bits for keys 8N to 8N + 7 with the least significant bit in the byte representing key 8N.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xchangekeyboardmapping/">XChangeKeyboardMapping</a></b>(3), <b><a href="/docs/linux/man/3-xkbchangeenabledcontrols/">XkbChangeEnabledControls</a></b>(3), <b><a href="/docs/linux/man/3-xkbbell/">XkbBell</a></b>(3), <b><a href="/docs/linux/man/3-xkbdevicebell/">XkbDeviceBell</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetmap/">XkbGetMap</a></b>(3), <b><a href="/docs/linux/man/3-xsetpointermapping/">XSetPointerMapping</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
