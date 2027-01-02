---
title: "ntplogtemp(8)"
name: "ntplogtemp"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntplogtemp/"
description: "ntplogtemp – log temperature data"
---

<p>ntplogtemp – log temperature data</p> <h2>SYNOPSIS</h2>
<pre><code>ntplogtemp [-h] [-l LOGFILE] [-o] [-w WAIT] [-v] [-V]
-h, --help            show this help message and exit
-l LOGFILE, --logfile LOGFILE
                      append log data to LOGFILE instead of stdout
-q, --quiet                                be quiet
-o, --once            log one line, then exit
-w WAIT, --wait WAIT  wait WAIT seconds after each log line, default 60
-v, --verbose         be verbose
-V, --version         show program's version number and exit</code></pre><h2>DESCRIPTION</h2>
<p>ntplogtemp gathers temperature readings across a system. The standard user is ntpuser and should have permissions to execute lm_sensors and smartctl.</p>
<p>The default is to write the data to stdout once every 60 seconds. The log file looks like:</p>
 <pre># time, sensor, value
1485816568 ZONE0 39.0
1485816568 ZONE1 20.0
1485816568 ZONE2 42.0
1485816568 ZONE3 0.0</pre> <p>Time is the POSIX time of when the log line is written.</p>
<p>Sensor is the sensor the temperature reading was obtained from.</p>
<p>Value is the temperature reading in celsius.</p> <h2>OPTIONS</h2>
<p>-h, --help</p>
<p>Displays usage information and exits.</p>
<p>-l LOGFILE, --logfile LOGFILE</p>
<p>Append log data to LOGFILE instead of stdout</p>
<p>-q, --quiet</p>
<p>Quiet output, will not display errors</p>
<p>-o, --once</p>
<p>Log the data once, then exit</p>
<p>-v, --verbose</p>
<p>Be verbose</p>
<p>-w WAIT, --wait WAIT</p>
<p>Wait WAIT seconds after each log line. The default is 60 seconds. The minimum wait time is 5 seconds.</p>
<p>-V, --version</p>
<p>show program’s version number and exit</p> <h2>USAGE</h2>
<p>ntplogtemp</p>
<p>This the simplest use of this program. It can be used to check the temperature readings of Zones, CPU, and disk drives every minute.</p>
<p>ntplogtemp -l /var/log/ntpstats/temperature -w 60 &amp;</p>
<p>This will continuously log the temperature data in the background to the file /var/log/ntpstats/temperature. Only log every 60 seconds.</p> <h2>AUTHORS</h2>
<p>Gary E. Miller</p>
<p>Keane S. Wolter</p> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<p>0 (EXIT_SUCCESS)</p>
<p>Successful program execution.</p>
<p>1 (EXIT_FAILURE)</p>
<p>The operation failed or the command syntax was not valid.</p>
