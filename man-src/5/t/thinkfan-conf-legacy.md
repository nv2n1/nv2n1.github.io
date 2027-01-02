---
title: "thinkfan.conf.legacy(5)"
name: "thinkfan-conf-legacy"
section: "5"
letter: "t"
url: "/docs/linux/man/5-thinkfan-conf-legacy/"
description: "thinkfan.conf.legacy – the old, backwards-compatible config syntax for thinkfan thinkfan(1)"
---

<p>thinkfan.conf.legacy – the old, backwards-compatible config syntax for thinkfan <b>thinkfan</b>(1)</p>
 <h2>DESCRIPTION</h2>
<p>The thinkfan config file specifies one or more temperature input(s), exactly one fan to control and the fan levels. A fan level associates a certain fan speed to a lower and an upper temperature bound. If the temperature reaches the upper bound, we switch to the next fan level, and if it drops below the lower bound, we switch to the previous fan level. Temperature bounds can either be a single temperature (<i>simple mode</i>) or consist of multiple temperatures (<i>complex mode</i>). In simple mode, only the highest of all known temperature is compared to the upper &amp; lower bound. If you have devices with very different temperature ratings (e.g. CPU vs. mechanical hard drives), you should specify correction values to equalize their temperature ranges, or better: use complex mode. In complex mode, the upper and lower bounds of each fan level are specified for each sensor individually. Thinkfan then switches to the next fan level if one of the upper bounds is reached, and to the previous fan level if all temperatures have dropped below their respective lower bounds.</p>
 <h2>THERMAL SENSORS</h2>
<p>Multiple sensor keywords can be combined in one config file, but note that the ordering is significant with respect to the upper and lower fan level bounds if you use <i>complex mode</i>. I.e. if <b>/proc/acpi/ibm/thermal</b> contains 16 temperatures and you specify an <b>hwmon</b> sensor after the <b>tp_thermal</b> statement, the <b>hwmon</b> sensor will be the 17th temperature. After each sensor path, an optional <i>correction-value</i> can be specified. This value (can be negative) is always added to the temperature reading from that sensor. Correction values should be specified if you use <b>Simple Mode</b> with components that have a different temperature rating, like hard disks and CPUs. Note though that <b>Complex Mode</b> is generally the better solution since it gives you full control over fan levels and temperature ranges for each sensor, instead of just adding a fixed value to equalize temperature ranges.</p>

<dl> 
<dt><b>tp_thermal /proc/acpi/ibm/thermal</b><i> [<b> (</b><i>correction-value </i>...<b>) </b>]<b></b></i></dt> 
<dd>Use the thermal sensors provided by the <b>thinkpad_acpi</b> kernel module on older thinkpads. These normally reside in <b>/proc/acpi/ibm/thermal,</b> so this keyword will hardly be used with other paths. This file usually contains 8-16 temperatures, some of which may be reserved for removable hardware or completely unused. Unused temperature slots always contain the value -128. Since this file contains all temperatures the <b>thinkpad_acpi</b> module knows about, there cannot be more than one <b>tp_thermal</b> statement in a config file.  </dd> 
<dt><b>hwmon</b><i> sysfs-path [ <b>(</b><i>correction-value</i><b>) </b>]<b></b></i></dt> 
<dd>Use a standard hwmon temperature input that may be provided by all kinds of kernel drivers. <i>sysfs-path</i> is usually a file named ‘temp*_input’, somewhere under /sys, so you can search for them e.g. with ‘find /sys -type f -name &quot;temp*_input&quot;’. Each of these files contains one temperature, so you need to add a <b>hwmon</b> statement for each device whose temperature you wish to control.  </dd> 
<dt><b>atasmart</b><i> device-path [ <b>(</b><i>correction-value</i><b>) </b>]<b></b></i></dt> 
<dd>NOTE: only available if thinkfan was compiled with USE_ATASMART enabled.</dd>
<dd>Read the temperature directly from a hard disk using S.M.A.R.T. See also the <b>-d</b> option in <b>thinkfan</b>(1) that prevents thinkfan from waking up sleeping (mechanical) disks to read their temperature.  </dd></dl>
<dl> 
<dt><b>nv_thermal</b><i> pci-bus-id [ <b>(</b><i>correction-value</i><b>) </b>]<b></b></i></dt> 
<dd>NOTE: only available if thinkfan was compiled with USE_NVML enabled.</dd>
<dd>Read the temperature of an nVidia graphics card from the proprietary nVidia driver. This does not work with the open-source Nouveau driver, it depends specifially on libnvidia-ml.so that is usually installed with the binary nVidia driver. The correct <i>pci-bus-id</i> can be retrieved using e.g. lspci with: ‘lspci | grep -i vga’. Most open-source graphics drivers (radeon, nouveau, possibly others too) can instead be used with the <b>hwmon</b> keyword described above.  </dd></dl> <h2>FANS</h2>
<p>Currently, thinkfan can control only one fan at a time. In theory, you can run multiple instances of the program simultaneously (with multiple config files) to control multiple fans, but that requires enabling DANGEROUS mode and will likely break most init scripts. It is an error to have more than one fan statement per config file.</p>

<dl> 
<dt><b>tp_fan /proc/acpi/ibm/fan</b></dt> 
<dd>Use the fan control provided by the <b>thinkpad_acpi</b> kernel module, which needs to be loaded with the option <b>fan_control=1</b>. The path is defined by the <b>thinkpad_acpi</b> kernel module and will hardly change. Besides the fan levels ranging from 0 to 7, it also supports the <b>disengaged</b> and <b>auto</b> modes.</dd>
<dd>The <b>auto</b> mode should delegate fan control to the firmware, so it can be regarded as a ‘default’ mode that does not change the fan behavior. This is useful for example if you only want to change the fan behavior at high and/or low temperatures.</dd> 
 
<dd>The <b>disengaged</b> or <b>full-speed</b> mode effectively disables the fan RPM limiter. Fan speed will slowly ramp up until the fan uses the maximum electrical power available from the embedded controller. Use this only to prevent potentially destructive overheating, since it runs the fan outside of specifications and wears its bearings down quickly.  </dd></dl>
<dl> 
<dt><b>pwm_fan</b><i> sysfs-path</i></dt> 
<dd>Control a sysfs PWM fan. Many hwmon drivers that provide a ‘temp*_input’ file also allow fan control, although there may also be drivers that are specific to either temperature reading or fan control. You can search for a PWM control file e.g. with ‘find /sys -type f -name &quot;pwm?&quot;’. Note that with PWM, fan levels usually range from 0 to 255, although besides a file like <b>pwm1</b> there may also be <b>pwm1_min</b> and <b>pwm1_max</b> that specify different (soft or recommended?) limits for a particular fan.   </dd>
</dl> <h2>FAN LEVELS</h2>
<p>Defining the fan levels is the meat of the config file. Here you make use of your previously defined temperature inputs to set the lower and upper bounds for the fan speeds. You cannot mix simple fan levels with complex fan levels. The general syntax of a simple fan level is:</p> <p><b>( </b><i>fan-level </i>[<b>,</b>] <i>lower-bound </i>[<b>,</b>] <i>upper-bound</i><b> )</b></p> <p>The <i>fan-level</i> is either a numeric value (0-7 or 0-255, depending on whether a <b>tp_fan</b> or a <b>pwm_fan</b> is used) or a string enclosed in double quotes. When a <b>tp_fan</b> is used, specifying <b>0</b> has the same effect as specifying <b>&quot;level 0</b>&quot;. In addition to the numeric fan levels, <b>tp_fan</b> also supports <b>&quot;level auto&quot;</b> and <b>&quot;level disengaged&quot;</b> or <b>&quot;level</b> <b>full-speed&quot;</b>. See above for an explanation of what these mean. The format of <i>lower-bound</i> and <i>upper-bound</i> depends on whether you want to use <b>Simple Mode</b> or <b>Complex Mode.</b></p>

 <h3>Simple Mode</h3>
<p>In simple mode, the <i>lower-bound</i> and <i>upper-bound</i> of a fan level are each specified as a single temperature value. Both are compared only to the highest temperature found in all of the configured thermal sensors. Using this mode of operation makes sense e.g. if all temperature readings come from the on-DIE thermal sensors of a multicore processor. The fan speed will affect all of these temperatures in the same way because they share a single thermal connection to the heatsink, so it makes sense to ignore all but the highest of these temperatures. As a rule of thumb, if your thermal sensors cover multiple devices you should use Complex Mode, or at least specify correction values to account for different temperature ratings.</p>
 <h3>Complex Mode</h3>
<p>In complex mode, both the <i>lower-bound</i> and <i>upper-bound</i> are lists of temperatures, the length of which must match the number of temperature readings thinkfan knows about. Each bound must be enclosed in braces, with individual values separated by commas or spaces, so the specific syntax of a complex mode fan level is:</p> 
<pre><b>{ <i>fan-level</i></b>
<b>    ( <i>lower-1 </i>[<i>lower-2</i> ...] <b>)</b></b>
<b>    ( <i>upper-1 </i>[<i>upper-2</i> ...] <b>)</b></b>
<b>}</b></pre> <p>The optional commas have been omitted here for readability, and the curly braces are interchangeable with round braces. Note that it is not possible to mix simple fan levels with complex fan levels.</p>
<p>Complex mode is generally the preferred mode of operation since it allows you to specify precisely what the fan should to to keep each component within its specified temperature range.</p>

 <h2>SEE ALSO</h2>
<p><b>thinkfan</b>(1)</p>
<p>Example configs shipped with the source distribution, also available at <i>https://github.com/vmatare/thinkfan/tree/master/examples</i>.</p>
