---
title: "digitemp_DS9097U(1)"
name: "digitemp_ds9097u"
section: "1"
letter: "d"
url: "/docs/linux/man/1-digitemp_ds9097u/"
description: "digitemp – program to read from 1-wire temperature sensors."
---

<p>digitemp – program to read from 1-wire temperature sensors.</p> <h2>SYNOPSIS</h2>
<pre><code>digitemp [options]</code></pre><h2>DESCRIPTION</h2>
<p>DigiTemp uses the Dallas 1-wire bus to read temperatures from digital sensors attached to a serial port adapter. It handles initializing the bus, searching for attached devices, reading devices and custom log strings. It supports the following temperature devices: DS1820, DS18S20, DS18B20, DS1822</p>
<p>It also handles the DS2406 1-wire hub switches, and DS2422 and DS2423 counters.</p>
<p>DigiTemp uses either the DS9097 passive serial port adapter, or the DS2480B based DS9097U adapter. 1-wire adapters from ibuttonlink.com, such as the Link45 are also supported.</p> <h2>OPTIONS</h2>
<p>At least 1 action must be given, along with some optional arguments. Actions are one (and only on) of the <b>-w -t -a -w</b> options</p>
<dl> 
<dt><b>-h, -?</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b></dt> 
<dd>Show verbose output.</dd> 
<dt><b>-i</b></dt> 
<dd>Initialize .digitemprc file, search the bus for all supported devices.</dd> 
<dt><b>-I</b></dt> 
<dd>Initialize .digitemprc file, search the bus for all supported devices, store devices in sorted serial # order.</dd> 
<dt><b>-w</b></dt> 
<dd>Walk the full device tree and display the serial number and type of all devices detected on the bus.</dd> 
<dt><b>-s /dev/ttyS0</b></dt> 
<dd>Set serial port to use. Make sure you have permission to access this port. For USB operation pass USB instead of /dev/ttySX</dd> 
<dt><b>-l /var/log/temperature</b></dt> 
<dd>Send output to logfile, the output format is defined by the <b>-o</b> command</dd> 
<dt><b>-c digitemp.conf</b></dt> 
<dd>Set digitemp configuration file. The default is .digitemprc in the current directory.</dd> 
<dt><b>-r 1000</b></dt> 
<dd>Read delay in ms. This sets the amount of time to wait between sending the temperature conversion command and reading the result. The DS18S20 takes about 750mS to do the temperature conversion. Default is 1000mS (1 sec).</dd> 
<dt><b>-t #</b></dt> 
<dd>Read sensor number #, the # depends on the order of the sensors in the .digitemprc file.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet output, no copyright banner.</dd> 
<dt><b>-a</b></dt> 
<dd>Read all sensors.</dd> 
<dt><b>-A</b></dt> 
<dd>Treat DS2438 as A/D converter, output raw voltages and currents.</dd> 
<dt><b>-d 5</b></dt> 
<dd>Delay between samples (in seconds).</dd> 
<dt><b>-n 50</b></dt> 
<dd>Number of times to repeat the command.</dd> 
<dt><b>-O&quot;counter format string&quot;</b></dt> 
<dd>See Counter Format below.</dd> 
<dt><b>-o [1..3] [&quot;output format string&quot;]</b></dt> 
<dd>See Temperature Format below.</dd> 
<dt><b>-H&quot;Humidity format string&quot;</b></dt> 
<dd>See Humidity Format below.</dd>
</dl> <h2>Temperature Format</h2>
<p>The temperature format can be either a numeric value, or a string. The numeric values select pre-configured output formats:</p>
<p> <br/> 1 = One line per sensor, time, C, F (default) <br/> 2 = One line per sample, elapsed time, temperature in C <br/> 3 = Same as #2, except temperature is in F</p>
<p>#2 and #3 have the data separated by tabs, suitable for import into a spreadsheet or other graphing software.</p>
<p>The format string uses strftime tokens plus 5 special ones for DigiTemp:</p>
<dl> 
<dt><b>%s</b></dt> 
<dd>for sensor #</dd> 
<dt><b>%C</b></dt> 
<dd>for centigrade</dd> 
<dt><b>%F</b></dt> 
<dd>for fahrenheit</dd> 
<dt><b>%R</b></dt> 
<dd>to output the hex serial number</dd> 
<dt><b>%N</b></dt> 
<dd>for seconds since Epoch.</dd>
</dl>
<p>The case of the token is important! The default format string is: &quot;%b %d %H:%M:%S Sensor %s C: %.2C F: %.2F&quot; which gives you an output of: May 24 21:25:43 Sensor 0 C: 23.66 F: 74.59</p>
<p>The DS2438 sensor can be used for a variety of things. It includes a temperature sensor and A/D converter. DigiTemp defaults to using it as a humidity sensor. The raw voltages and currents can be displayed by passing the -A argument</p>
<p>When the -o2 or -o3 log options are used the attached DS2438's temperatures will be output without the humidity.</p> <h2>Counter Format String</h2>
<p>The counter format string is similar, adding these tokens:</p>
<dl> 
<dt><b>%n</b></dt> 
<dd>is the counter #, which depends on its position in the .digitemprc file</dd> 
<dt><b>%C</b></dt> 
<dd>is the count in decimal.</dd>
</dl> <h2>Humidity Format String</h2>
<p>The Humidity format string is the same as the temperature format string with the addition of this format specifier:</p>
<dl> 
<dt><b>%h</b></dt> 
<dd>is the humidity in 0-100%</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Jesús Roncero &lt;jesus@roncero.org&gt;, for the Debian project (but may be used by others). Modifications by Brian C. Lane &lt;bcl@brianlane.com&gt;</p> <h2>UPDATES</h2>
<p>DigiTemp updates can be found on the http://www.digitemp.com website.</p>
