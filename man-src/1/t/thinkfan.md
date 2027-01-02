---
title: "thinkfan(1)"
name: "thinkfan"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thinkfan/"
description: "thinkfan – A simple fan control program"
---

<p>thinkfan – A simple fan control program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>thinkfan</code></td> <td>[<b>-hnqDd</b>] [<b>-b</b> <i>BIAS</i>] [<b>-c</b> <i>CONFIG</i>] [<b>-s</b> <i>SECONDS</i>] [<b>-p</b> <i>[<i>DELAY</i>]<i></i></i><i>]</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Thinkfan reads temperatures from a configured set of sensors and then sets fan speeds according to temperature limits set in the config file.</p>

<p><b>WARNING</b>: Thinkfan does only very basic sanity checking on the configuration. This means that a bad configuration can increase thermal wear on the hardware or even cause destruction from overheating!</p>

 <h3>Supported sensors</h3>
<dl> 
<dt>• /proc/acpi/ibm/thermal</dt> 
<dd>This is provided by the thinkpad_acpi kernel module on older Thinkpads.  </dd> 
<dt>• temp*_input files in sysfs (hwmon interface)</dt> 
<dd>May be provided by any hwmon drivers, including thinkpad_acpi on modern Thinkpads.  </dd> 
<dt>• Hard disks with S.M.A.R.T. support (libatasmart)</dt> 
<dd>Available if thinkfan was compiled with <b>-DUSE_ATASMART=ON.</b> Note that modern Linux kernels can also expose S.M.A.R.T. hard disk temperatures via the hwmon interface in sysfs (and therefore also via lm_sensors), which is generally preferrable because it is more efficient.  </dd> 
<dt>• From the proprietary nVidia driver</dt> 
<dd>When the proprietary nVidia driver is used, no hwmon for the card will be available. In this situation, thinkfan can use the proprietary NVML API to get temperatures.  </dd> 
<dt>• Via lm_sensors (libsensors interface)</dt> 
<dd>This is a modern and more reliable alternative to the sysfs hwmon interface mentioned above. It's basically a standardized abstraction for sysfs hwmon where sensors can always be identified uniquely, even when the load order of kernel modules changes.  </dd>
</dl> <h3>Supported fans</h3>
<p>Thinkfan can control any number of fans, which can be specified in two ways:</p>

<dl> 
<dt>• /proc/acpi/ibm/fan</dt> 
<dd>Provided by the thinkpad_acpi kernel module. Note that the kernel module needs to be loaded with the option &quot;fan_control=1&quot; to enable userspace fan control. On some models, &quot;experimental=1&quot; may also be required. See the <b>SEE ALSO</b> section at the bottom of this manpage for a link to the official thinkpad_acpi documentation.  </dd> 
<dt>• pwm*_enable and pwm? files in sysfs</dt> 
<dd>Provided by all modern hardware monitoring drivers, including thinkpad_acpi.   </dd>
</dl> <h3>Mapping temperatures to fan speeds</h3>
<p>There are two general modes of operation:</p>

<dl> 
<dt>• Detailed mode</dt> 
<dd>In detailed mode, temperature limits are defined for each sensor thinkfan knows about. Setting suitable limits for each sensor in your system will probably require a bit of experimentation and good knowledge about your hardware, but it's the safest way of keeping each component within its specified temperature range. See the example configs to learn about the syntax.  </dd> 
<dt>• Simple mode</dt> 
<dd>In simple mode, thinkfan uses only the highest temperature found in the system. That may be dangerous, e.g. for hard disks. That's why you should provide a correction value (i.e. add 10-15 °C) for the sensor that has the temperature of your hard disk (or battery...). See the example config files for details about that.     </dd>
</dl> <h2>CONFIGURATION</h2>
<p>All of the features described above are configured in the thinkfan config file. Its default location is <b>/etc/thinkfan.conf</b> or <b>/etc/thinkfan.yaml</b> (see also the <b>-c</b> option below). An example configuration is provided with the source package. It is intended purely for illustration of various scenarios and is not suitable as a basis for actually functional config. For a complete reference see the config man page <b>thinkfan.conf</b>(5).</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show a short help message  </dd> 
<dt><b>-s</b><i> SECONDS</i></dt> 
<dd>Maximum seconds between temperature updates (default: 5)  </dd> 
<dt><b>-b</b><i> BIAS</i></dt> 
<dd>Floating point number (-10 to 30) to smooth out or amplify quick temperature changes. If a sensor's temperature increases by more than 2 °C during one cycle, we calculate an offset value as follows: <p> <br/> <b>offset</b> = <b>delta_t</b> * <i>BIAS</i> / 10</p> <p>This offset is then added to the actual temperature:</p> <p> <br/> <b>biased_t</b> = <b>current_t</b> + <b>offset</b></p> <p>If <b>delta_t</b> stays below 2 °C in subsequent loops, <b>offset</b> will be reduced back to 0 in increments of sgn(<i>BIAS</i>) * (1 + abs(<i>BIAS</i>/5)).</p> <p>This means that a negative <i>BIAS</i> will even out short and sudden temperature spikes like those seen on some on-DIE sensors, while positive values will exaggerate increasing temperatures to compensate e.g. for sensors that respond slowly because they are attached to heavy heatsinks.</p> <p>Use DANGEROUS mode to remove the -10 to +30 limit. Note that you can't have a space between -b and a negative argument, because otherwise getopt will interpret things like -10 as an option and fail (i.e. write <b>-b-10</b> instead of <b>-b -10</b>).</p> <p>The default is 0.</p>  </dd> 
<dt><b>-c</b><i> FILE</i></dt> 
<dd>Load a different configuration file. By default, thinkfan first tries to load /etc/thinkfan.yaml, and /etc/thinkfan.conf after that. The former must be in YAML format, while the latter can be either YAML or the old legacy syntax. <p>If this option is specified, thinkfan attempts to load the config only from <i>FILE</i>. If its name ends in “.yaml”, it must be in YAML format. Otherwise, it can be either YAML or legacy syntax. See <b>thinkfan.conf</b>(5) and <b>thinkfan.conf.legacy</b>(5) for details.</p>  </dd> 
<dt><b>-n</b></dt> 
<dd>Do not become a daemon and log to terminal instead of syslog  </dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet, i.e. reduce logging level from the default. Can be specified multiple times until only errors are displayed/logged.  </dd> 
<dt><b>-v</b></dt> 
<dd>Be more verbose. Can be specified multiple times until every message is displayed/logged.  </dd> 
<dt><b>-p </b>[<i>SECONDS</i>]</dt> 
<dd>Use the pulsing-fan workaround (for older Thinkpads). Takes an optional floating-point argument (0-10s) as depulsing duration. Default 0.5s.  </dd> 
<dt><b>-d</b></dt> 
<dd>Do not read temperature from sleeping disks. Instead, 0 °C is used as that disk's temperature. This is needed if reading the temperature causes your disk to wake up unnecessarily. NOTE: This option is only available if thinkfan was built with -D USE_ATASMART.  </dd> 
<dt><b>-D</b></dt> 
<dd>DANGEROUS mode: Disable all sanity checks. May damage your hardware!!    </dd>
</dl> <h2>SIGNALS</h2>
<p>SIGINT and SIGTERM simply interrupt operation and should cause thinkfan to terminate cleanly.</p>
<p>SIGHUP makes thinkfan reload its config. If there's any problem with the new config, we keep the old one.</p>
<p>SIGUSR1 causes thinkfan to dump all currently known temperatures either to syslog, or to the console (if running with the -n option).</p>
<p>SIGPWR tells thinkfan that the system is about to go to sleep. Thinkfan will then allow sensor read errors for the next 4 loops because many sensors will take a few seconds before they are available again after waking up from a sleep state (suspend or hibernate). If the shipped systemd service file <b>thinkfan-sleep.service</b> is installed, it should take care of sending this singal when going to sleep. On non-systemd distributions, other mechanisms may have to be used.</p>
<p>SIGUSR2 tells thinkfan to re-initialize fan control. This is required by most fan drivers after waking up from suspend because they tend to reset fan control to automatic mode on wakeup. Similar to SIGPWR, the systemd service file <b>thinkfan-wakeup.service</b> should take care of sending this signal on wakeup on systemd systems. On non-systemd distributions, other mechanisms may have to be used.</p>

 <h2>RETURN VALUE</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Normal exit  </dd> 
<dt><b>1</b></dt> 
<dd>Runtime error  </dd> 
<dt><b>2</b></dt> 
<dd>Unexpected runtime error  </dd> 
<dt><b>3</b></dt> 
<dd>Invalid commandline option    </dd>
</dl> <h2>SEE ALSO</h2>
<pre>The thinkfan config manpage:
<b>thinkfan.conf</b>(5)
Example configs shipped with the source distribution, also available at:
https://github.com/vmatare/thinkfan/tree/master/examples
The Linux hwmon user interface documentation:
https://www.kernel.org/doc/html/latest/hwmon/sysfs-interface.html
The thinkpad_acpi interface documentation:
https://www.kernel.org/doc/html/latest/admin-guide/laptops/thinkpad-acpi.html
</pre> <h2>BUGS</h2>
<p>If thinkfan tells you to, or if you feel like it, report issues at the Github issue tracker:</p>
<p>https://github.com/vmatare/thinkfan/issues</p>
