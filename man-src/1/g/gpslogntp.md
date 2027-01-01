---
title: "gpslogntp(1)"
name: "gpslogntp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpslogntp/"
description: "gpslogntp – log gpsd data for ntpviz"
---

<p>gpslogntp – log gpsd data for ntpviz</p> <h2>SYNOPSIS</h2>
<pre><code>gpslogntp [-h] [-l LOGFILE] [-o] [-w WAIT] [-v] [-V]
-h, --help            show this help message and exit
-l LOGFILE, --logfile LOGFILE
                      append log data to LOGFILE instead of stdout
-o, --once            log one line, then exit
-w WAIT, --wait WAIT  wait WAIT seconds between log lines, default 5
-v, --verbose         be verbose
-V, --version         show program's version number and exit</code></pre><h2>DESCRIPTION</h2>
<p>gpslogntp connects to a local gpsd daemon and logs the number of satellites in use and the Time Dilution of Precision (TDOP). gpslogntp can run as any user, no special privileges are required. This log is intended to be used by <b>ntpviz</b>.</p>
<p>The default is to write the data to stdout about once every 5 seconds. The log file looks like:</p>
 <pre># Time       Device     TDOP     nSat
1483668619.0 /dev/ttyS0 0.820000 7
1483668624.0 /dev/ttyS0 0.820000 7
1483668629.0 /dev/ttyS0 0.820000 7</pre> <p>Time is the POSIX time of when the log line is written.</p>
<p>Device is the GPS device the data came from.</p>
<p>TDOP is the Time Dilution of Precision as reported by the GPS. Some GPS always output a static TDOP.</p>
<p>nSat is the number of satellites in use.</p>
<p>Formerly known as <b>ntploggps</b> and formerly part of NTPsec.</p>
<p>Note: Many GNSS receivers always report TDOP as &quot;1.0&quot;.</p> <h2>OPTIONS</h2>
<p>-h, --help</p>
<p>Displays usage information and exits.</p>
<p>-l LOGFILE, --logfile LOGFILE</p>
<p>Append log data to LOGFILE instead of stdout</p>
<p>-o, --once</p>
<p>Log one line, then exit.</p>
<p>-v, --verbose</p>
<p>Be verbose</p>
<p>-w WAIT, --wait WAIT</p>
<p>Wait WAIT seconds after each log line. The default is 5 seconds. This is just the minimum wait time. gpsd may be reporting data at a much slower interval.</p>
<p>-V, --version</p>
<p>show program’s version number and exit</p> <h2>USAGE</h2>
<p>gpslogntp</p>
<p>This the simplest use of this program. It can be used to check the status of the local gpsd daemon.</p>
<p>gpslogntp -l /var/log/ntpstats/gpsd -w 60 &amp;</p>
<p>This will continuously log the gpsd data in the background to the file /var/log/ntpstats/gpsd. Only log every 60 seconds.</p> <h2>AUTHORS</h2>
<p>Gary E. Miller</p> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<p>0 (EXIT_SUCCESS)</p>
<p>Successful program execution.</p>
<p>1 (EXIT_FAILURE)</p>
<p>The operation failed or the command syntax was not valid.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b>ntpviz</b>(1), <b><a href="/docs/linux/man/8-ntpd/">ntpd</a></b>(8).</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright by the GPSD project <br/> This file is Copyright by the NTPSec project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Gary E. Miller</p>
