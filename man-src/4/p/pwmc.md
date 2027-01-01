---
title: "pwmc(4)"
name: "pwmc"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pwmc/"
description: "pwmc – PWM (Pulse Width Modulation) control device driver"
---

<p><code>pwmc</code> – PWM (Pulse Width Modulation) control device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pwmbus device pwmc</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>pwmc_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pwmc</code> driver provides device-control access to a channel of PWM hardware. Each instance of a <code>pwmc</code> device is associated with a single PWM output channel.</p>
<p>Some PWM hardware is organized with multiple channels sharing a common clock or other resources. In such cases, a separate <code>pwmc</code> instance will exist for each channel, but changing the period or duty cycle of any one channel may affect other channels within the hardware which share the same resources. Consult the documentation for the underlying PWM hardware device driver for details on channels that share resources.</p>
<p>An instance of <code>pwmc</code> creates a character device named /dev/pwm/pwmcX.Y where <var>X</var> is a sequential number assigned to each PWM hardware controller as it is discovered by the system, and <var>Y</var> is the channel number within that hardware controller. The driver can be configured to create aliases that point to the pwmcX.Y entries, in effect creating named channels.</p>
<p>The <code>pwmc</code> driver provides control of a PWM channel with the following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls and data structures, defined in <code>&lt;dev/pwm/pwmc.h&gt;</code>:</p>
<dl> 
<dt><code>PWMGETSTATE</code> (<var>struct pwm_state</var>)</dt> 
<dd>Retrieve the current state of the channel.</dd> 
<dt><code>PWMSETSTATE</code> (<var>struct pwm_state</var>)</dt> 
<dd>Set the current state of the channel. All parameters are updated on every call. To change just one of the values, use <code>PWMGETSTATE</code> to get the current state and then submit the same data back with just the appropriate value changed.</dd>
</dl>
<p>The <var>pwm_state</var> structure is defined as follows:</p> <pre>struct pwm_state {
	u_int		period;
	u_int		duty;
	uint32_t	flags;
	bool		enable;
};</pre> <dl> 
<dt><var>period</var></dt> 
<dd>The duration, in nanoseconds, of one complete on-off cycle.</dd> 
<dt><var>duty</var></dt> 
<dd>The duration, in nanoseconds, of the on portion of one cycle.</dd> 
<dt><var>flags</var></dt> 
<dd>Flags that affect the output signal can be bitwise-ORed together. The following flags are currently defined:  <dl> 
<dt><code>PWM_POLARITY_INVERTED</code></dt> 
<dd>Invert the signal polarity.</dd> </dl> </dd> 
<dt><var>enable</var></dt> 
<dd>False to disable the output signal or true to enable it.</dd>
</dl> <h2>HINTS CONFIGURATION</h2>
<p>On a device.hints(5) based system, such as <code>MIPS</code>, these values are configurable for <code>pwmc</code>:</p>
<dl> 
<dt><var>hint.pwmc.%d.at</var></dt> 
<dd>The pwmbus instance the <code>pwmc</code> instance is attached to.</dd> 
<dt><var>hint.pwmc.%d.channel</var></dt> 
<dd>The hardware channel number the instance is attached to. Channel numbers count up from zero.</dd> 
<dt><var>hint.pwmc.%d.label</var></dt> 
<dd>If this optional hint is set, the driver creates an alias in /dev/pwm with the given name, which points to the instance.</dd>
</dl> <h2>FDT CONFIGURATION</h2>
<p>On an fdt(4) based system, a <code>pwmc</code> device is described with a child node of the pwm hardware controller node. When the hardware supports multiple channels within the controller, it is not necessary to include a <code>pwmc</code> child node for every channel the hardware supports. Define only the channels you need to control.</p>
<p>The following properties are required for a <code>pwmc</code> device node:</p>
<dl> 
<dt><var>compatible</var></dt> 
<dd>Must be the string &quot;freebsd,pwmc&quot;.</dd> 
<dt><var>reg</var></dt> 
<dd>The hardware channel number.</dd>
</dl>
<p>The following properties are optional for the <code>pwmc</code> device node:</p>
<dl> 
<dt><var>label</var></dt> 
<dd>A string containing only characters legal in a file name. The driver creates an alias with the given name in /dev/pwm which points to the instance's /dev/pwm/pwmcX.Y device entry.</dd>
</dl>
<p>Example of a PWM hardware node containing one <code>pwmc</code> child node:</p> <pre>&amp;ehrpwm0 {
    status = &quot;okay&quot;;
    pinctrl-names = &quot;default&quot;;
    pinctrl-0 = &lt;&amp;ehrpwm0_AB_pins&gt;;

    pwmcontrol@0 {
        compatible = &quot;freebsd,pwmc&quot;;
        reg = &lt;0&gt;;
        label = &quot;backlight&quot;;
    };
};</pre> <h2>FILES</h2>
<dl> 
<dt>/dev/pwm/pwmc*</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>fdt(4), device.hints(5), pwm(8), pwm(9)</p> <h2>HISTORY</h2>
<p>The <code>pwmc</code> driver appeared in FreeBSD 13.0.</p>
