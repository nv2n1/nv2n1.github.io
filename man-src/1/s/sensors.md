---

title: "sensors(1)"
name: "sensors"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sensors/"
description: "sensors – print sensors information"
---

<p>sensors – print sensors information</p> <h2>SYNOPSIS</h2>
<pre><code>sensors [ options ] [ chips ]
  
  sensors -s [ chips ]
  
  sensors --bus-list</code></pre><h2>DESCRIPTION</h2>
<p><b>sensors</b> is used to show the current readings of all sensor chips. <br/> <b>sensors -s</b> is used to set all limits as specified in the configuration file. <br/> <b>sensors --bus-list</b> is used to generate bus statements suitable for the configuration file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c, --config-file config-file</dt> 
<dd>Specify a configuration file. If no file is specified, the libsensors default configuration file is used. Use `-c /dev/null' to temporarily disable this default configuration file.</dd> 
<dt>-h, --help</dt> 
<dd>Print a help text and exit.</dd> 
<dt>-s, --set</dt> 
<dd>Evaluate all `set' statements in the configuration file and exit. You must be `root' to do this. If this parameter is not specified, no `set' statement is evaluated.</dd> 
<dt>-A, --no-adapter</dt> 
<dd>Do not show the adapter for each chip.</dd> 
<dt>-u</dt> 
<dd>Raw output. This mode is suitable for debugging and for post-processing of the output by scripts. It is also useful when writing a configuration file because it shows the raw input names which must be referenced in the configuration file.</dd> 
<dt>-j</dt> 
<dd>Json output.</dd> 
<dt>-J</dt> 
<dd>New json output. This mode is suitable for post-processing of the output by scripts.</dd> 
<dt>-v, --version</dt> 
<dd>Print the program version and exit.</dd> 
<dt>-f, --fahrenheit</dt> 
<dd>Print the temperatures in degrees Fahrenheit instead of Celsius.</dd> 
<dt>--bus-list</dt> 
<dd>Generate bus statements suitable for using in sensors.conf. Such bus statements are only needed if you have several chips sharing the same address on different buses of the same type. As bus numbers are usually not guaranteed to be stable over reboots, these statements let you refer to each bus by its name rather than numbers.</dd> 
<dt>-n, --allow-no-sensors</dt> 
<dd>Do not fail if no sensors found. The error message will be printed in the log.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/sensors3.conf</i> <br/> <i>/etc/sensors.conf</i></p>
<p>The system wide configuration file. See <b><a href="/docs/linux/man/5-sensors-conf/">sensors.conf</a></b>(5) for further details.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sensors-conf/">sensors.conf</a></b>(5), <b><a href="/docs/linux/man/8-sensors-detect/">sensors-detect</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>Frodo Looijaard and the lm_sensors group https://hwmon.wiki.kernel.org/lm_sensors</p>
