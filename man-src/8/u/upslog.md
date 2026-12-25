---
title: "upslog(8)"
name: "upslog"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upslog/"
description: "upslog – UPS status logger"
---

<p>upslog – UPS status logger</p> <h2>SYNOPSIS</h2>
<p>upslog -h</p><p>upslog [OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>upslog</b> is a daemon that will poll a UPS at periodic intervals, fetch the variables that interest you, format them, and write them to a file.</p>
<p>The default format string includes variables that are supported by many common UPS models. See the description below to make your own.</p> <h2>OPTIONS</h2>
<p><b>-f</b> <i>format</i></p>
<p>Monitor the UPS using this format string. Be sure to enclose <i>format</i> in quotes so your shell doesn’t split it up. Valid escapes within this string are:</p><p>%%</p>
<p>Insert a single &quot;%&quot;</p>
<p>%t</p>
<p>Insert a single TAB character (like printf(&quot;\t&quot;))</p>
<p>%TIME format%</p>
<p>Insert the time with strftime formatting</p>
<p>%ETIME%</p>
<p>Insert the number of seconds since the start of &quot;Epoch&quot;, ala time_t. This is now a 10-digit number.</p>
<p>%HOST%</p>
<p>Insert the local hostname</p>
<p>%UPSHOST%</p>
<p>Insert the host of the UPS being monitored (the &lt;system&gt; part of your logging specification, e.g. ups[@host[:port]])</p>
<p>%PID%</p>
<p>Insert the PID of upslog itself</p>
<p>%VAR varname%</p>
<p>Insert the value of variable varname (see NUT developer documentation chapter &quot;Variables&quot; on-line or in the docs/nut-names.txt file in sources of the NUT version you have installed for more details)</p>
<p>The default format string is:</p>
 <pre>%TIME @Y@m@d @H@M@S% %VAR battery.charge% %VAR input.voltage%
%VAR ups.load% [%VAR ups.status%] %VAR ups.temperature%
%VAR input.frequency%</pre> <p><b>-N</b></p>
<p>Prefix %UPSHOST%%t before the format string (whether default or custom). Useful when logging many systems into same target.</p>
<p><br/>
<b>Note</b>
<br/>
This option DOES NOT currently check if you already have %UPSHOST% in the formatting string (e.g. specified explicitly).</p> <p><b>-i</b> <i>interval</i></p>
<p>Wait this many seconds between polls. This defaults to <i>30</i> seconds.</p><p>If you require tighter timing, consider writing your own logger using the <b><a href="/docs/linux/man/3-upsclient/">upsclient</a></b>(3) library.</p> <p><b>-d</b> <i>count</i></p>
<p>Exit after specified amount of updates. Default is <i>0</i> for infinite loop (until interrupted otherwise).</p>
<p><b>-l</b> <i>logfile</i></p>
<p>Store the results in this file.</p><p>You can use - for stdout, but upslog will remain in the foreground by default.</p>
<p>Requires that the -s &lt;system&gt; option is also used for the single-system logging.</p>
<p>Can be used with the -m &lt;tuple&gt;, will be added to the list.</p> <p><b>-D</b></p>
<p>Raise debugging verbosity level by one; upslog will remain in the foreground by default.</p>
<p><b>-F</b></p>
<p>upslog will run in the foreground, regardless of logging target.</p>
<p><b>-B</b></p>
<p>upslog will run in the background, regardless of logging target or debugging.</p>
<p><b>-s</b> <i>ups</i></p>
<p>Monitor this UPS. The format for this option is upsname[@hostname[:port]]. The default hostname is &quot;localhost&quot;.</p><p>The <i>upsname</i> may be an asterisk * to query UPSes currently served by <i>hostname</i>, and monitor each of them (into the same logging destination).</p>
<p>Requires that the -l &lt;logfile&gt; option is also used for the single-system logging.</p>
<p>Can be used with the -m &lt;tuple&gt;, will be added to the list.</p> <p><b>-m</b> <i>tuple</i></p>
<p>Monitor multiple UPSs (provided several instances of such option).</p><p>The format for this option is a tuple of UPS system and log file specification, separated by commas. An example would be:</p>
 <pre>upsname@hostname:9999,/var/log/nut/cps.log</pre> <p>The <i>upsname</i> may be an asterisk * to query UPSes currently served by <i>hostname</i>, and monitor each of them (into the same logging destination).</p>
<p>Tuples may specify - as the logfile, to emit messages on stdout (e.g. to be collected by the system journal for services).</p>
<p>Use of stdout via tuple-based logging specifications also implies that upslog will remain in the foreground by default.</p> <p><b>-u</b> <i>username</i></p>
<p>If started as <i>root</i>, upslog will <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2) to the user id associated with <i>username</i> for security.</p><p>If <i>username</i> is not defined, it will use the value that was compiled into the program. This defaults to <i>nobody</i> (if not otherwise configured), which is far from ideal.</p> <h2>COMMON OPTIONS</h2>
<p><b>-h</b></p>
<p>Show the command-line help message.</p>
<p><b>-V</b></p>
<p>Show NUT version banner. More details may be available if you also export NUT_DEBUG_LEVEL=1 or greater verbosity level.</p>
<p><b>-W</b> <i>secs</i></p>
<p>Set the timeout for initial network connections (by default they are indefinitely non-blocking, or until the system interrupts the attempt). Overrides the optional NUT_DEFAULT_CONNECT_TIMEOUT environment variable.</p> <h2>SERVICE DELAYS</h2>
<p>The interval value is merely the number given to <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3) after running through the format string. Therefore, a query will actually take slightly longer than the interval, depending on the speed of your system.</p> <h2>ON-DEMAND LOGGING</h2>
<p>Sending a SIGUSR1 to a running <b>upslog</b> process makes it wake from the current sleep and log immediately. This is useful when triggered from a <b>upssched</b> event trigger (e.g. AT ONBATT or AT ONLINE) to ensure that an entry always exists, even if the power goes away for a period of time shorter than that specified by the -i argument.</p> <h2>LOG CO-LOCATION</h2>
<p>It is possible and safe to specify the same log file (including - for stdout) in several tuples, and it would only be opened or closed once without conflict.</p>
<p>Consider adding %UPSHOST% to your custom formatting string (e.g. by using the <b>-N</b> command-line option), in order to easily differentiate lines corresponding to different systems, when logging them to the same target.</p> <h2>LOG ROTATION</h2>
<p><b>upslog</b> writes its PID to upslog.pid, and will reopen the log file if you send it a SIGHUP. This allows it to keep running when the log is rotated by an external program.</p> <h2>CAVEATS</h2>
<p>Historically this daemon supported logging of data for one UPS system per run (specified by the -s option) into one log file name or stdout (specified by the -l option).</p>
<p>Since NUT v2.8.1 it allowed to log several devices (each logged into its individual destination file or common stdout) as specified by multiple -m tuple options. But the two modes were effectively exclusive of each other (single-UPS options were ignored if tuples are also provided).</p>
<p>Since NUT v2.8.3, the single-UPS options are added to the list of tuples, so both legacy and new options can be reliably used to monitor multiple devices in the same run.</p> <h2>SEE ALSO</h2> <h3>Server:</h3>
<p><b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8)</p> <h3>Clients:</h3>
<p><b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8), <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8), <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8), <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8), <b><a href="/docs/linux/man/8-upssched/">upssched</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
