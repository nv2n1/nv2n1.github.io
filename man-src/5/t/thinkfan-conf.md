---
title: "thinkfan.conf(5)"
name: "thinkfan-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-thinkfan-conf/"
description: "thinkfan.conf – YAML-formatted config for thinkfan(1)"
---

<p>thinkfan.conf – YAML-formatted config for <b>thinkfan</b>(1)</p>

 <h2>DESCRIPTION</h2>
<p>YAML is a very powerful, yet concise notation for structured data. Its full specification is available at https://yaml.org/spec/1.2/spec.html. Thinkfan uses only a small subset of the full YAML syntax, so it may be helpful, but not strictly necessary for users to take a look at the spec.</p>
<p>The most important thing to note is that indentation is syntactically relevant. In particular, tabs should not be mixed with spaces. We recommend using two spaces for indentation, like it is shown below.</p>
<p>The thinkfan config has three main sections:</p>

<dl> 
<dt><b>sensors:</b></dt> 
<dd>Where temperatures should be read from. All <b>hwmon</b>-style drivers are supported, as well as <b>/proc/acpi/ibm/thermal</b>, and, depending on the compile-time options, <b>libatasmart</b> (to read temperatures directly from hard disks) and <b>NVML</b> (via the proprietary nvidia driver).  </dd> 
<dt><b>fans:</b></dt> 
<dd>Which fans should be used (currently only one allowed). Support for multiple fans is currently in development and planned for a future release. Both <b>hwmon</b>-style PWM controls and <b>/proc/acpi/ibm/fan</b> can be used.  </dd> 
<dt><b>levels:</b></dt> 
<dd>Maps temperatures to fan speeds. A “simple mapping” just specifies one temperature as the lower and upper bound (respectively) for a given fan speed. In a “detailed mapping”, the upper and lower bounds are specified for each driver/sensor configured under <b>sensors:</b>. This mode should be used when thinkfan is monitoring multiple devices that can tolerate different amounts of heat.  </dd>
</dl>
<p>Under each of these sections, there must be a list of key-value maps, each of which configures a sensor driver, fan driver or fan speed mapping.</p>

 <h2>SENSOR &amp; FAN DRIVERS</h2>
<p>For thinkfan to work, it first needs to know which temperature sensor drivers and which fan drivers it should use. The mapping between temperature readings and fan speeds is specified in a separate config section (see the <b>FAN SPEEDS</b> section below).</p>
 <h3>Sensor Syntax</h3>
<p>The entries under the <b>sensors:</b> section can specify sysfs/hwmon, lm_sensors, thinkpad_acpi, NVML or atasmart drivers. Support for lm_sensors, NVML and atasmart requires the appropriate libraries and must have been enabled at compile time. There can be any number (greater than zero) and combination of <b>hwmon</b>, <b>tpacpi</b>, <b>nvml</b> and <b>atasmart</b> entries. However there may be at most one instance of the <b>tpacpi</b> entry.</p>
<p>The syntax for identifying each type of sensors looks as follows:</p>

<pre>########
<b>sensors:</b>
<b></b><b>  - hwmon: </b><i>hwmon-path</i>          # A path to a sysfs/hwmon sensor
<b>    name: </b><i>hwmon-name</i>           # Optional entry
<b>    model: </b><i>hwmon-model</i>         # Optional entry for nvme
<b>    indices: </b><i>index-list</i>        # Optional entry
<b>  - chip: </b><i>chip-name</i>            # An lm_sensors/libsensors chip...
<b>    ids: </b><i>id-list</i>               # ... with some feature IDs
<b>  - tpacpi: /proc/acpi/ibm/thermal</b>  # Provided by the thinkpad_acpi kernel module
<b>    indices: </b><i>index-list</i>        # Optional entry
<b>  - nvml: </b><i>nvml-bus-id</i>          # Uses the proprietary nVidia driver
<b>  - atasmart: </b><i>disk-device-file</i> # Requires libatasmart support
<b>  - </b>...
</pre>
<p>Additionally, each sensor entry can have a number of settings that modify its behavior:</p>

<pre>########
<b>sensors:</b>
<b></b><b>  - </b>...<b>: </b>... # A sensor specification as shown above
<b>    correction: </b><i>correction-list</i>  # Optional entry
<b>    optional: </b><i>bool-ignore-errors</i> # Optional entry
<b>    max_errors: </b><i>num-max-errors</i>   # Optional entry
</pre>

 <h3>Fan Syntax</h3>
<p>Since version 2.0, thinkfan can control multiple fans. So any number of <b>hwmon</b> fan sections can be specified. Note however that the thinkpad_acpi kernel module only supports one fan, so there can be at most one <b>tpacpi</b> section:</p>

<pre># ...
<b>fans:</b>
<b></b><b>  - tpacpi: /proc/acpi/ibm/fan</b>
<b></b><b>  - hwmon: </b><i>hwmon-path</i>
<i></i><b>    name: </b><i>hwmon-name</i>
<i></i><b>    indices: </b><i>index-list</i>
<i></i><b>  - </b>...
</pre>
<p>The behavior of any fan can optionally be controlled with the <b>optional</b> and <b>max_errors</b> keywords, and by specifying a local fan speed config under the <b>levels:</b> keyword:</p>

<pre># ...
<b>fans:</b>
<b></b><b>  - </b>...<b>: </b> ... # A fan specification as shown above
<b>    optional: </b><i>bool-ignore-errors</i> # Optional entry
<b>    max_errors: </b><i>num-max-errors</i>   # Optional entry
<b>    levels: </b><i>levels-section</i>       # Optional entry
</pre> <h3>Values</h3>
<dl> 
<dt><i>hwmon-path</i></dt> 
<dd>There are three ways of specifying hwmon fans or sensors:  </dd>
</dl> <dl> 
<dt>1)</dt> 
<dd>A full path of a “temp*_input” or “pwm*” file, like “/sys/class/hwmon/hwmon0/pwm1” or “/sys/class/hwmon/hwmon0/temp1_input”. In this case, the “<b>indices:</b><i> index-list</i><b></b>” and “<b>name:</b><i> hwmon-name</i><b></b>” entries are unnecessary since the path uniquely identifies a specific fan or sensor.  </dd>
</dl>
<p>Note that this method may lead to problems when the load order of the drivers changes across bootups, because in the “hwmon<i>X</i>” folder name, the <i>X</i> actually corresponds to the load order. Use method 2) or 3) to avoid this problem.</p>

<dl> 
<dt>2)</dt> 
<dd>A directory that contains a specific hwmon driver, for example “/sys/devices/platform/nct6775.2592”. Note that this path does not contain the load-order dependent “hwmon<i>X</i>” folder. As long as it contains only a single hwmon driver/interface it is sufficient to specify the “<b>indices:</b><i> index-list</i><b></b>” entry to tell thinkfan which specific sensors to use from that interface. The “<b>name:</b><i> hwmon-name</i><b></b>” entry is unnecessary.  </dd> 
<dt>3)</dt> 
<dd>A directory that contains multiple or all of the hwmon drivers, for example “/sys/class/hwmon”. Here, both the “<b>name:</b><i> hwmon-name</i><b></b>” and “<b>indices:</b><i> index-list</i><b></b>” entries are required to tell thinkfan which interface to select below that path, and which sensors or which fan to use from that interface.  </dd>
</dl> <dl> 
<dt><i>hwmon-name</i></dt> 
<dd>The name of a hwmon interface, typically found in a file called “name”. This has to be specified if <i>hwmon-path</i> is a base path that contains multiple hwmons. This method of specifying sensors is particularly useful if the full path to a particular hwmon keeps changing between bootups, e.g. due to changing load order of the driver modules.  </dd> 
<dt><i>hwmon-model</i></dt> 
<dd>The model of a device in a hwmon interface usually found for NVME devices in a file under “device” called “model”. For example, you might have an NVME “/sys/class/hwmon/hwmon3/device/model” and you might have an external NVME over USB or Thunderbolt that you don't want to monitor or you might have two NVME's.  </dd> 
<dt><i>index-list</i></dt> 
<dd>A YAML list <b>[ </b><i>X1</i><b>, </b><i>X2</i><b>, </b><i>...<b> ]</b></i> <b>that specifies which sensors, resp. which fan to use from a given</b> <b>interface.</b> <b>Both</b> <b>/proc/acpi/ibm/thermal</b> and also many hwmon interfaces contain multiple sensors, and not all of them may be relevant for fan control.  </dd>
</dl> <ul> <li>For <b>hwmon</b> entries, this is required if <i>hwmon-path</i> does not refer directly to a single “temp<i>Xi</i>_input” file, but to a folder that contains one or more of them. In this case, <i>index-list</i> specifies the <i>Xi</i> for the “temp<i>Xi</i>_input” files that should be used. A hwmon interface may also contain multiple PWM controls for fans, so in that case, <i>index-list</i> must contain exactly one entry.  </li> <li>For <b>tpacpi</b> sensors, this entry is optional. If it is omitted, all temperatures found in <b>/proc/acpi/ibm/thermal</b> will be used.</li>
</ul> 
<dl> 
<dt><i>chip-name</i></dt> 
<dd>The unique name of an lm-sensors hwmon chip. lm-sensors or libsensors is the official client library to access the sysfs hwmon subsystem, and as such it is the preferred way of specifying sensors. Available chips can be listed by running the <b>sensors</b> command as root. The header above each block will be the chip name.  </dd> 
<dt><i>ids</i></dt> 
<dd>A list of lm-sensors feature IDs, for example “<b>[ SYSTIN, CPUTIN, &quot;Sensor 2&quot;</b> <b>]</b>”. In the <b>sensors</b> command output, the name before the colon on each line will be the feature ID.  </dd> 
<dt><i>nvml-bus-id</i></dt> 
<dd>NOTE: only available if thinkfan was compiled with USE_NVML enabled. <p>The PCI bus ID of an nVidia graphics card that is run with the proprietary nVidia driver. Can be obtained with e.g. “lspci | grep -i vga”. Usually, nVidia cards will use the open source <b>nouveau</b> driver, which should support hwmon sensors instead.</p>  </dd> 
<dt><i>disk-device-file</i></dt> 
<dd>NOTE: only available if thinkfan was compiled with USE_ATASMART enabled. <p>Full path to a device file for a hard disk that supports S.M.A.R.T. See also the <b>-d</b> option in <b>thinkfan</b>(1) that prevents thinkfan from waking up sleeping (mechanical) disks to read their temperature.</p>  </dd> 
<dt><i>correction-list</i> (optional, zeroes by default)</dt> 
<dd>A YAML list that specifies temperature offsets for each sensor in use by the given driver. Use this if you want to use the “simple” level syntax, but need to compensate for devices with a lower heat tolerance. Note however that the detailed level syntax is usually the better (i.e. more fine-grained) choice.  </dd> 
<dt><i>bool-ignore-errors</i> (optional, <b>false</b> by default)</dt> 
<dd>A truth value (<b>yes</b>/<b>no</b>/<b>true</b>/<b>false</b>) that specifies whether thinkfan should ignore all errors when using a given sensor or fan. Normally, thinkfan will exit with an error message if it fails reading temperatures from a sensor or writing to a fan. <p>An optional device will not delay startup. Instead, thinkfan will commence normal operation with the remaining devices and re-try initializing unavailable optional devices in every loop until all are found.</p> <p>Marking a sensor/fan as optional may be useful for removable hardware or devices that may get switched off entirely to save power.</p>  </dd> 
<dt><i>num-max-errors</i> (optional, <b>0</b> by default)</dt> 
<dd>A positive integer that specifies how often thinkfan is allowed to re-try if if fails to initialize, read from or write to a given sensor or fan. On startup, thinkfan will attempt to initialize the device <i>num-max-errors</i> times before commencing normal operation. If the device cannot be initialized after the given number of attempts, thinkfan will fail. <p>When a device with a positive <i>num-max-errors</i> fails during runtime, thinkfan will likewise attempt to re-initialize it the given number of times before failing.</p>  </dd> 
<dt><i>levels-section</i> (optional, use global levels section by default)</dt> 
<dd>As of thinkfan 2.0, multiple fans can be configured. To this end, each fan can now have its own <b>levels:</b> section (cf. FAN SPEEDS below). The syntax of the global vs. the fan-specific <b>levels:</b> section are identical, the only difference being that in a fan-specific one, the speed value(s) refer only the fans configured in that particular <b>fans:</b> entry. <p>NOTE: Global and fan-specific <b>levels:</b> are mutually exclusive, i.e. there cannot be both a global one and fan-specific sections.</p>   </dd>
</dl> <h2>FAN SPEEDS</h2>
<p>The <b>levels:</b> section specifies a list of fan speeds with associated lower and upper temperature bounds. If temperature(s) drop below the lower bound, thinkfan switches to the previous level, and if the upper bound is reached, thinkfan switches to the next level.</p>
<p>Since thinkfan 2.0, this section can appear either under an individual fan (cf. <b>levels:</b> keyword under <b>Fan Syntax</b>), or globally.</p>
 <h3>Simple Syntax</h3>
<p>In the simplified form, only one temperature is specified as an upper/lower limit for a given fan speed. In that case, the <i>lower-bound</i> and <i>upper-bound</i> are compared only to the highest temperature found among all configured sensors. All other temperatures are ignored. This mode is suitable for small systems (like laptops) where there is only one device (e.g. the CPU) whose temperature needs to be controlled, or where the required fan behaviour is similar enough for all heat-generating devices.</p>

<pre># ...
<b>levels:</b>
<b></b><b>  - [ </b><i>fan-speed</i><b>, </b><i>lower-bound</i><b>, </b><i>upper-bound</i><b> ]</b>
<b></b><b>  - </b>...
</pre>

 <h3>Detailed Syntax</h3>
<p>This mode is suitable for more complex systems, with devices that have different temperature ratings. For example, many modern CPUs and GPUs can deal with temperatures above 80°C on a daily basis, whereas a hard disk will die quickly if it reaches such temperatures. In detailed mode, upper and lower temperature limits are specified for each sensor individually:</p>

<pre># ...
<b>levels:</b>
<b></b><b>  - speed: [ </b><i>fan1-speed</i><b>, </b><i>fan2-speed</i><b>, </b>...<b> ]</b>
<b></b><b>    lower_limit: [ </b><i>l1</i><b>, </b><i>l2</i><b>, </b>...<b> ]</b>
<b></b><b>    upper_limit: [ </b><i>u1</i><b>, </b><i>u2</i><b>, </b>...<b> ]</b>
<b></b><b>  - </b>...<b></b>
<b></b></pre>

 <h3>Values</h3>
<dl> 
<dt><i>fan1-speed</i><b>, </b><i>fan2-speed</i><b>, </b><i>...</i></dt> 
 
<dt><i>fan-speed</i></dt> 
<dd>When multiple fans are specified under the <b>fans:</b> section, value of the <b>speed:</b> keyword must be a list of as many <i>fanX-speed</i> values. They are applied to the fans by their order of appearance, i.e. the first speed value applies to the fan that has been specified first, the second value to the second fan, and so on. If there is just one fan, instead of a list with just one element, the speed value can be given as a scalar. <p>The possible speed values for <b>fanX-speed</b> are different depending on which fan driver is used:</p>  </dd>
</dl> <ul> <li>For a <b>hwmon</b> fan, <i>fanX-speed</i> is a numeric value ranging from <b>0</b> to <b>255</b>, corresponding to the PWM values accepted by the various kernel drivers.  </li> <li>For a <b>tpacpi</b> fan on Lenovo/IBM ThinkPads and some other Lenovo laptops (see <b>SENSORS &amp; FAN</b> <b>DRIVERS</b> above), numeric values and strings can be used. The numeric values range from 0 to 7. The string values take the form <b>&quot;level </b><i>lvl-id</i><b>&quot;</b>, where <i>lvl-id</i> may be a value from <b>0</b> to <b>7</b>, <b>auto</b>, <b>full-speed</b> or <b>disengaged</b>. The numeric values <b>0</b> to <b>7</b> correspond to the regular fan speeds used by the firmware, although many firmwares don't even use level <b>7</b>. The value <b>&quot;level auto&quot;</b> gives control back to the firmware, which may be useful if the fan behavior only needs to be changed for certain specific temperature ranges (usually at the high and low end of the range). The values <b>&quot;level full-speed&quot;</b> and <b>&quot;level disengaged&quot;</b> take the fan speed control away from the firmware, causing the fan to slowly ramp up to an absolute maximum that can be achieved within electrical limits. Note that this will run the fan out of specification and cause increased wear, though it may be helpful to combat thermal throttling.</li>
</ul> 
<dl> 
<dt><i>l1</i><b>, </b><i>l2</i><b>, </b><i>...</i></dt> 
 
<dt><i>u1</i><b>, </b><i>u2</i><b>, </b><i>...</i></dt> 
<dd>The lower and upper temperature limits refer to the sensors in the same order in which they were found when processing the <b>sensors:</b> section (see <b>SENSOR &amp; FAN DRIVERS</b> above). For the first level entry, the <b>lower_limit</b> may be omitted, and for the last one, the <b>upper_limit</b> may be omitted. For all levels in between, the lower limits must overlap with the upper limits of the previous level, to make sure the entire temperature range is covered and that there is some hysteresis between speed levels. <p>Instead of a temperature, an underscore (<b>_</b>) can be given. An underscore means that the temperature of that sensor should be ignored at the given speed level.</p>   </dd>
</dl> <h2>SEE ALSO</h2>
<p>The thinkfan manpage: <b>thinkfan</b>(1)</p>

<pre>Example configs shipped with the source distribution, also available at:
<a href="https://github.com/vmatare/thinkfan/tree/master/examples">https://github.com/vmatare/thinkfan/tree/master/examples</a></pre>

<pre>The Linux hwmon user interface documentation:
<a href="https://www.kernel.org/doc/html/latest/hwmon/sysfs-interface.html">https://www.kernel.org/doc/html/latest/hwmon/sysfs-interface.html</a></pre>

<pre>The thinkpad_acpi interface documentation:
<a href="https://www.kernel.org/doc/html/latest/admin-guide/laptops/thinkpad-acpi.html">https://www.kernel.org/doc/html/latest/admin-guide/laptops/thinkpad-acpi.html</a></pre>
 <h2>BUGS</h2>
<pre>Report bugs on the github issue tracker:
<a href="https://github.com/vmatare/thinkfan/issues">https://github.com/vmatare/thinkfan/issues</a></pre>
